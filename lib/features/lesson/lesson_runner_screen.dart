import 'dart:math' as math;

import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../../core/theme/platypus_theme.dart';
import '../../core/widgets/tactile_widgets.dart';
import '../../models/course_node.dart';
import '../../providers/app_providers.dart';
import '../../services/fsrs_service.dart';
import '../../services/native_tts_service.dart';
import 'lesson_evaluator.dart';
import 'widgets/lesson_screen_router.dart';

/// Interactive 7-modality lesson player with 3-strike mistake loop & Android Native TTS.
class LessonRunnerScreen extends ConsumerStatefulWidget {
  const LessonRunnerScreen({
    super.key,
    required this.node,
    required this.lesson,
    this.isFsrsReview = false,
  });

  final CourseNode node;
  final CourseLesson lesson;
  final bool isFsrsReview;

  @override
  ConsumerState<LessonRunnerScreen> createState() => _LessonRunnerScreenState();
}

class _LessonRunnerScreenState extends ConsumerState<LessonRunnerScreen> {
  late final LessonSessionEngine _engine;
  late final Stopwatch _stopwatch;

  String? _selectedOption;
  List<WordBankToken> _selectedTokens = const [];
  ExerciseEvaluation? _pendingEvaluation;
  LessonCompletionOutcome? _completionOutcome;
  bool _isSaving = false;

  @override
  void initState() {
    super.initState();
    _engine = LessonSessionEngine(
      screens: widget.lesson.screens,
      mistakeConfig: widget.node.mistakeLoopConfig,
    );
    _stopwatch = Stopwatch()..start();
    WidgetsBinding.instance.addPostFrameCallback((_) => _maybeAutoSpeak());
  }

  @override
  void dispose() {
    NativeTtsService.instance.stop();
    super.dispose();
  }

  void _maybeAutoSpeak() {
    if (!mounted) return;
    final state = ref.read(platypusProvider);
    final adapter = state.activeAdapter;
    final screen = _engine.currentScreen;
    if (adapter == null || screen == null || !state.profile.autoPlayTts) return;

    if (screen.screenType == 'VOCAB_INTRO' ||
        screen.screenType == 'EXERCISE_CONVERSATIONAL_TURN') {
      final text = adapter.ttsSpeechText(screen);
      if (text.isNotEmpty) {
        _speak(text, slow: false);
      }
    }
  }

  Future<void> _speak(String text, {bool slow = false}) async {
    final state = ref.read(platypusProvider);
    final ttsConfig = widget.node.ttsEngineConfig;
    final rate = ttsConfig.speechRate *
        state.profile.ttsSpeedMultiplier *
        (slow ? 0.65 : 1.0);
    final status = await NativeTtsService.instance.speak(
      text,
      locale: ttsConfig.locale,
      speechRate: rate,
      pitch: ttsConfig.pitch,
    );

    if (mounted &&
        (status == TtsVoiceStatus.missingData ||
            status == TtsVoiceStatus.unsupported)) {
      ScaffoldMessenger.of(context)
        ..clearSnackBars()
        ..showSnackBar(
          SnackBar(
            content: Text(
              'Android TTS voice for ${ttsConfig.locale} is missing on this device.',
            ),
            action: SnackBarAction(
              label: 'Install Voice',
              onPressed: () => NativeTtsService.instance.openInstallTtsData(),
            ),
          ),
        );
    }
  }

  bool get _isPassiveScreen {
    final type = _engine.currentScreen?.screenType;
    return type == 'VOCAB_INTRO' ||
        type == 'SYNTAX_FORMULA' ||
        type == 'SYNTAX_CARD';
  }

  bool get _canSubmitCurrent {
    final screen = _engine.currentScreen;
    if (screen == null) return false;
    if (_isPassiveScreen) return true;
    if (screen.screenType == 'EXERCISE_WORD_BANK') {
      return _selectedTokens.isNotEmpty;
    }
    if (screen.screenType == 'EXERCISE_MATCH_PAIRS') {
      return false;
    }
    return _selectedOption != null;
  }

  void _handleCheckOrContinue() {
    final screen = _engine.currentScreen;
    if (screen == null) return;

    if (_pendingEvaluation != null) {
      final eval = _pendingEvaluation!;
      setState(() {
        _engine.continueAfterEvaluation(eval);
        _pendingEvaluation = null;
        _selectedOption = null;
        _selectedTokens = const [];
      });
      if (_engine.isFinished) {
        _finishLesson();
      } else {
        _maybeAutoSpeak();
      }
      return;
    }

    if (_isPassiveScreen) {
      setState(() {
        _engine.advancePassive();
        _selectedOption = null;
        _selectedTokens = const [];
      });
      if (_engine.isFinished) {
        _finishLesson();
      } else {
        _maybeAutoSpeak();
      }
      return;
    }

    late final ExerciseEvaluation evaluation;
    if (screen.screenType == 'EXERCISE_WORD_BANK') {
      evaluation = _engine.submitWordBank(screen, _selectedTokens);
    } else {
      evaluation = _engine.submitOption(screen, _selectedOption ?? '');
    }

    setState(() => _pendingEvaluation = evaluation);
    if (evaluation.isCorrect) {
      final adapter = ref.read(platypusProvider).activeAdapter;
      final speech = adapter?.ttsSpeechText(screen) ?? '';
      if (speech.isNotEmpty && ref.read(platypusProvider).profile.autoPlayTts) {
        _speak(speech, slow: false);
      }
    }
  }

  Future<void> _finishLesson() async {
    if (_isSaving) return;
    _stopwatch.stop();
    setState(() => _isSaving = true);

    final controller = ref.read(platypusProvider.notifier);
    if (widget.isFsrsReview) {
      await controller.completeReviewForNode(
        node: widget.node,
        accuracyRate: _engine.accuracyRate,
      );
      if (mounted) {
        setState(() => _isSaving = false);
      }
      return;
    }

    final outcome = await controller.completeLesson(
      node: widget.node,
      lesson: widget.lesson,
      accuracyRate: _engine.accuracyRate,
      durationSeconds: math.max(1, _stopwatch.elapsed.inSeconds),
    );
    if (mounted) {
      setState(() {
        _isSaving = false;
        _completionOutcome = outcome;
      });
    }
  }

  @override
  Widget build(BuildContext context) {
    final state = ref.watch(platypusProvider);
    final adapter = state.activeAdapter;
    if (adapter == null) {
      return const Scaffold(body: Center(child: CircularProgressIndicator()));
    }

    if (_engine.isFinished) {
      return _LessonCompletedView(
        node: widget.node,
        lesson: widget.lesson,
        isReview: widget.isFsrsReview,
        isSaving: _isSaving,
        accuracyRate: _engine.accuracyRate,
        durationSeconds: _stopwatch.elapsed.inSeconds,
        outcome: _completionOutcome,
        onDone: () => Navigator.of(context).pop(),
      );
    }

    final screen = _engine.currentScreen!;
    final progress = _engine.totalCards > 0
        ? _engine.currentIndex / _engine.totalCards
        : 0.0;
    final strikes = _engine.strikesFor(screen.screenId);
    final maxStrikes = screen.mistakePolicy?.maxStrikesBeforeSolution ??
        widget.node.mistakeLoopConfig.solutionRevealStrikeThreshold;

    return Scaffold(
      body: SafeArea(
        child: Column(
          children: [
            // Tactile Top Progress Bar
            Padding(
              padding: const EdgeInsets.fromLTRB(16, 12, 16, 6),
              child: Row(
                children: [
                  IconButton(
                    icon: const Icon(Icons.close_rounded),
                    onPressed: () => Navigator.of(context).pop(),
                  ),
                  const SizedBox(width: 6),
                  Expanded(
                    child: Container(
                      height: 14,
                      padding: const EdgeInsets.all(2),
                      decoration: BoxDecoration(
                        color: PlatypusTheme.surfaceCard,
                        borderRadius: BorderRadius.circular(999),
                        border: Border.all(color: PlatypusTheme.borderCrisp),
                      ),
                      child: ClipRRect(
                        borderRadius: BorderRadius.circular(999),
                        child: LinearProgressIndicator(
                          value: progress.clamp(0.03, 1.0),
                          backgroundColor: Colors.transparent,
                          color: PlatypusTheme.successSage,
                        ),
                      ),
                    ),
                  ),
                  const SizedBox(width: 10),
                  if (widget.node.latinSubtextConfig.supportsRomajiRubyOverlay)
                    InkWell(
                      onTap: () {
                        ref
                            .read(platypusProvider.notifier)
                            .updatePreferences(
                              showSubtext: !state.profile.showSubtext,
                            );
                      },
                      borderRadius: BorderRadius.circular(8),
                      child: Container(
                        padding: const EdgeInsets.symmetric(
                          horizontal: 8,
                          vertical: 5,
                        ),
                        decoration: BoxDecoration(
                          color: state.profile.showSubtext
                              ? PlatypusTheme.brandTealSoft
                              : PlatypusTheme.surfaceCard,
                          borderRadius: BorderRadius.circular(8),
                          border: Border.all(
                            color: state.profile.showSubtext
                                ? PlatypusTheme.brandTeal
                                : PlatypusTheme.borderCrisp,
                          ),
                        ),
                        child: Text(
                          adapter.subtextToggleLabel,
                          style: const TextStyle(
                            fontFamily: 'monospace',
                            fontSize: 10,
                            fontWeight: FontWeight.w700,
                            color: PlatypusTheme.textPrimary,
                          ),
                        ),
                      ),
                    ),
                ],
              ),
            ),

            if (strikes > 0)
              Padding(
                padding: const EdgeInsets.symmetric(horizontal: 20),
                child: Align(
                  alignment: Alignment.centerRight,
                  child: Text(
                    'Strikes: $strikes/$maxStrikes',
                    style: const TextStyle(
                      fontFamily: 'monospace',
                      fontSize: 11,
                      fontWeight: FontWeight.w700,
                      color: PlatypusTheme.errorBrick,
                    ),
                  ),
                ),
              ),

            Expanded(
              child: LessonScreenRouter(
                node: widget.node,
                screen: screen,
                adapter: adapter,
                showSubtext: state.profile.showSubtext,
                locked: _pendingEvaluation != null,
                selectedOption: _selectedOption,
                selectedTokens: _selectedTokens,
                onOptionSelected: (opt) =>
                    setState(() => _selectedOption = opt),
                onTokensChanged: (tokens) =>
                    setState(() => _selectedTokens = tokens),
                onMatchPairsCompleted: (wrongCount) {
                  final eval = _engine.submitMatchPairsCompleted(
                    screen,
                    wrongPairAttempts: wrongCount,
                  );
                  setState(() => _pendingEvaluation = eval);
                },
                onSpeakText: _speak,
              ),
            ),

            // Feedback Banner + Bottom Action Tray
            _BottomLessonFooter(
              evaluation: _pendingEvaluation,
              isPassive: _isPassiveScreen,
              canSubmit: _canSubmitCurrent,
              onPressed: _handleCheckOrContinue,
            ),
          ],
        ),
      ),
    );
  }
}

class _BottomLessonFooter extends StatelessWidget {
  const _BottomLessonFooter({
    required this.evaluation,
    required this.isPassive,
    required this.canSubmit,
    required this.onPressed,
  });

  final ExerciseEvaluation? evaluation;
  final bool isPassive;
  final bool canSubmit;
  final VoidCallback onPressed;

  @override
  Widget build(BuildContext context) {
    final hasEval = evaluation != null;
    final isCorrect = evaluation?.isCorrect ?? false;

    return Container(
      margin: const EdgeInsets.fromLTRB(16, 4, 16, 16),
      child: TactileCard(
        padding: const EdgeInsets.all(16),
        color: !hasEval
            ? PlatypusTheme.surfaceCard
            : isCorrect
                ? PlatypusTheme.successBg
                : PlatypusTheme.errorBg,
        borderColor: !hasEval
            ? PlatypusTheme.borderCrisp
            : isCorrect
                ? PlatypusTheme.successSage
                : PlatypusTheme.errorBrick,
        child: Column(
          mainAxisSize: MainAxisSize.min,
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            if (hasEval) ...[
              Row(
                children: [
                  Icon(
                    isCorrect
                        ? Icons.check_circle_rounded
                        : Icons.error_outline_rounded,
                    color: isCorrect
                        ? PlatypusTheme.successSage
                        : PlatypusTheme.errorBrick,
                    size: 20,
                  ),
                  const SizedBox(width: 8),
                  Expanded(
                    child: Text(
                      evaluation!.feedbackTitle,
                      style: TextStyle(
                        fontSize: 15,
                        fontWeight: FontWeight.w800,
                        color: isCorrect
                            ? PlatypusTheme.successSage
                            : PlatypusTheme.errorBrick,
                      ),
                    ),
                  ),
                ],
              ),
              const SizedBox(height: 6),
              Text(
                evaluation!.feedbackBody,
                style: const TextStyle(
                  fontSize: 13,
                  height: 1.4,
                  color: PlatypusTheme.textPrimary,
                ),
              ),
              if (evaluation!.hintText != null &&
                  evaluation!.hintText!.isNotEmpty) ...[
                const SizedBox(height: 6),
                Text(
                  'Hint: ${evaluation!.hintText}',
                  style: const TextStyle(
                    fontSize: 12,
                    color: PlatypusTheme.textSecondary,
                  ),
                ),
              ],
              if (evaluation!.revealedSolution != null &&
                  evaluation!.revealedSolution!.isNotEmpty) ...[
                const SizedBox(height: 8),
                Container(
                  width: double.infinity,
                  padding: const EdgeInsets.all(10),
                  decoration: BoxDecoration(
                    color: PlatypusTheme.surfaceInset,
                    borderRadius: BorderRadius.circular(10),
                    border: Border.all(color: PlatypusTheme.borderCrisp),
                  ),
                  child: Text(
                    'Solution: ${evaluation!.revealedSolution}',
                    style: const TextStyle(
                      fontSize: 14,
                      fontWeight: FontWeight.w700,
                      color: PlatypusTheme.textPrimary,
                    ),
                  ),
                ),
              ],
              const SizedBox(height: 14),
            ],
            TactileButton(
              label: hasEval
                  ? 'Continue'
                  : isPassive
                      ? 'Continue'
                      : 'Check Answer',
              backgroundColor: !hasEval
                  ? PlatypusTheme.brandTeal
                  : isCorrect
                      ? PlatypusTheme.successSage
                      : PlatypusTheme.errorBrick,
              bevelColor: !hasEval
                  ? PlatypusTheme.brandTealBevel
                  : isCorrect
                      ? PlatypusTheme.successBevel
                      : PlatypusTheme.errorBevel,
              onPressed: (hasEval || canSubmit) ? onPressed : null,
            ),
          ],
        ),
      ),
    );
  }
}

class _LessonCompletedView extends StatelessWidget {
  const _LessonCompletedView({
    required this.node,
    required this.lesson,
    required this.isReview,
    required this.isSaving,
    required this.accuracyRate,
    required this.durationSeconds,
    required this.outcome,
    required this.onDone,
  });

  final CourseNode node;
  final CourseLesson lesson;
  final bool isReview;
  final bool isSaving;
  final double accuracyRate;
  final int durationSeconds;
  final LessonCompletionOutcome? outcome;
  final VoidCallback onDone;

  @override
  Widget build(BuildContext context) {
    final pct = (accuracyRate * 100).round();
    final xp = isReview ? 0 : lesson.xpReward;

    return Scaffold(
      body: SafeArea(
        child: Stack(
          children: [
            Positioned.fill(
              child: CustomPaint(painter: _ConfettiDotsPainter()),
            ),
            Padding(
              padding: const EdgeInsets.all(24),
              child: Column(
                mainAxisAlignment: MainAxisAlignment.center,
                children: [
                  FloatingBuoyant(
                    child: Container(
                      width: 84,
                      height: 84,
                      decoration: BoxDecoration(
                        color: PlatypusTheme.successBg,
                        borderRadius: BorderRadius.circular(24),
                        border: Border.all(
                          color: PlatypusTheme.successSage,
                          width: 1.5,
                        ),
                      ),
                      child: const Icon(
                        Icons.verified_rounded,
                        size: 44,
                        color: PlatypusTheme.successSage,
                      ),
                    ),
                  ),
                  const SizedBox(height: 20),
                  Text(
                    isReview ? 'Review Complete' : 'Lesson Complete',
                    style: const TextStyle(
                      fontSize: 24,
                      fontWeight: FontWeight.w800,
                      color: PlatypusTheme.textPrimary,
                    ),
                  ),
                  const SizedBox(height: 6),
                  Text(
                    '${node.nodeId} • ${lesson.title}',
                    textAlign: TextAlign.center,
                    style: const TextStyle(
                      fontSize: 13,
                      color: PlatypusTheme.textSecondary,
                    ),
                  ),
                  const SizedBox(height: 24),
                  Row(
                    children: [
                      Expanded(
                        child: _StatResultBox(
                          label: 'XP EARNED',
                          value: '+$xp',
                          color: PlatypusTheme.xpMustard,
                        ),
                      ),
                      const SizedBox(width: 12),
                      Expanded(
                        child: _StatResultBox(
                          label: 'ACCURACY',
                          value: '$pct%',
                          color: PlatypusTheme.successSage,
                        ),
                      ),
                      const SizedBox(width: 12),
                      Expanded(
                        child: _StatResultBox(
                          label: 'TIME',
                          value: '${durationSeconds}s',
                          color: PlatypusTheme.brandTeal,
                        ),
                      ),
                    ],
                  ),
                  if (outcome != null && outcome!.earnedActiveDayToday) ...[
                    const SizedBox(height: 14),
                    TactileCard(
                      padding: const EdgeInsets.all(14),
                      color: PlatypusTheme.activeDaysBg,
                      borderColor: PlatypusTheme.activeDaysBorder,
                      child: Row(
                        children: [
                          const Icon(
                            Icons.calendar_today_rounded,
                            size: 18,
                            color: PlatypusTheme.activeDaysSage,
                          ),
                          const SizedBox(width: 10),
                          Expanded(
                            child: Text(
                              '+1 Active Learning Day! Total: ${outcome!.updatedCourse.activeLearningDays} days',
                              style: const TextStyle(
                                fontSize: 13,
                                fontWeight: FontWeight.w700,
                                color: PlatypusTheme.textPrimary,
                              ),
                            ),
                          ),
                        ],
                      ),
                    ),
                  ],
                  if (outcome != null && outcome!.earnedNewCourseCrown) ...[
                    const SizedBox(height: 12),
                    TactileCard(
                      padding: const EdgeInsets.all(14),
                      color: PlatypusTheme.crownBg,
                      borderColor: PlatypusTheme.crownBorder,
                      child: Row(
                        children: [
                          const Icon(
                            Icons.workspace_premium_rounded,
                            size: 20,
                            color: PlatypusTheme.crownAmber,
                          ),
                          const SizedBox(width: 10),
                          Expanded(
                            child: Text(
                              'Course Crown Unlocked! Total Course Crowns: ${outcome!.courseCrownSummary.courseCrowns}',
                              style: const TextStyle(
                                fontSize: 13,
                                fontWeight: FontWeight.w700,
                                color: PlatypusTheme.textPrimary,
                              ),
                            ),
                          ),
                        ],
                      ),
                    ),
                  ],
                  const SizedBox(height: 28),
                  TactileButton(
                    label: isSaving ? 'Saving Progress...' : 'Back to Path',
                    onPressed: isSaving ? null : onDone,
                  ),
                ],
              ),
            ),
          ],
        ),
      ),
    );
  }
}

class _StatResultBox extends StatelessWidget {
  const _StatResultBox({
    required this.label,
    required this.value,
    required this.color,
  });

  final String label;
  final String value;
  final Color color;

  @override
  Widget build(BuildContext context) {
    return TactileCard(
      padding: const EdgeInsets.symmetric(vertical: 14, horizontal: 10),
      child: Column(
        children: [
          Text(
            label,
            style: const TextStyle(
              fontFamily: 'monospace',
              fontSize: 10,
              fontWeight: FontWeight.w700,
              color: PlatypusTheme.textSecondary,
            ),
          ),
          const SizedBox(height: 6),
          Text(
            value,
            style: TextStyle(
              fontSize: 20,
              fontWeight: FontWeight.w800,
              color: color,
            ),
          ),
        ],
      ),
    );
  }
}

/// Subtle static geometric celebration accents with muted tones (no neon).
class _ConfettiDotsPainter extends CustomPainter {
  @override
  void paint(Canvas canvas, Size size) {
    final colors = [
      PlatypusTheme.brandTeal.withValues(alpha: 0.25),
      PlatypusTheme.xpMustard.withValues(alpha: 0.25),
      PlatypusTheme.activeDaysSage.withValues(alpha: 0.25),
    ];
    final rng = math.Random(42);
    for (var i = 0; i < 24; i++) {
      final paint = Paint()..color = colors[i % colors.length];
      final x = rng.nextDouble() * size.width;
      final y = rng.nextDouble() * size.height * 0.45;
      final r = 3.0 + rng.nextDouble() * 4.0;
      canvas.drawCircle(Offset(x, y), r, paint);
    }
  }

  @override
  bool shouldRepaint(covariant CustomPainter oldDelegate) => false;
}
