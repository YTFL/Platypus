import 'dart:async';
import 'dart:math' as math;

import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../../core/theme/platypus_theme.dart';
import '../../core/widgets/tactile_widgets.dart';
import '../../models/writing_stroke.dart';
import '../../providers/app_providers.dart';
import '../../services/native_tts_service.dart';
import 'stroke_canvas.dart';
import 'writing_exercise_generator.dart';

/// Multi-modal 15-exercise character mastery studio.
///
/// Teaches each character via:
/// - Introduction with English pronunciation cue, example words & stroke preview
/// - Varied recognition quizzes (audio ear checks, reading, sound cues, confusables,
///   word spotting, context reading, and match pairs)
/// - Guided trace & memory recall writing (**completion only** — writing neatness
///   never reduces character recognition accuracy)
class WritingPracticeScreen extends ConsumerStatefulWidget {
  const WritingPracticeScreen({
    super.key,
    required this.characters,
    required this.locale,
    this.allCharacters = const [],
    this.viewBox = 109.0,
    this.speechRate = 0.92,
    this.pitch = 1.0,
    this.initialIndex = 0,
    this.title = 'Character Practice',
    this.isReviewMode = false,
  });

  final List<WritingCharacter> characters;

  /// Distractor pool across the course writing pack (defaults to [characters]).
  final List<WritingCharacter> allCharacters;
  final String locale;
  final double viewBox;
  final double speechRate;
  final double pitch;
  final int initialIndex;
  final String title;
  final bool isReviewMode;

  @override
  ConsumerState<WritingPracticeScreen> createState() =>
      _WritingPracticeScreenState();
}

class _WritingPracticeScreenState extends ConsumerState<WritingPracticeScreen>
    with SingleTickerProviderStateMixin {
  late final List<WritingExerciseItem> _queue;
  late final int _initialExerciseCount;
  late final AnimationController _replayController;

  int _currentIndex = 0;

  // Choice / match feedback state
  String? _selectedOption;
  bool _answerSubmitted = false;
  bool _lastWasCorrect = false;
  String? _feedbackText;
  bool _matchPairsDone = false;

  // Stroke canvas state (completion-only; neatness never affects accuracy)
  int _completedStrokes = 0;
  bool _temporaryHint = false;
  bool _peekGlyph = false;
  Timer? _hintTimer;
  String? _strokeFeedback;
  bool _strokeError = false;

  // Pure recognition accuracy per character (never includes stroke neatness!)
  final Map<String, int> _recogCorrect = {};
  final Map<String, int> _recogTotal = {};
  final Map<String, int> _exercisesDone = {};
  final Map<String, bool> _traceDone = {};
  final Map<String, bool> _recallDone = {};
  final Set<String> _countedExerciseIds = {};
  final Set<String> _seenWrongIds = {};

  bool _savedResults = false;
  bool _isSaving = false;

  bool get _isFinished => _currentIndex >= _queue.length;
  WritingExerciseItem? get _current =>
      _isFinished ? null : _queue[_currentIndex];

  @override
  void initState() {
    super.initState();
    final pool = widget.allCharacters.isNotEmpty
        ? widget.allCharacters
        : widget.characters;

    if (widget.isReviewMode || widget.characters.length > 1) {
      _queue = WritingExerciseGenerator.buildReviewDeck(
        targets: widget.characters,
        pool: pool,
      );
    } else {
      final safeIdx = widget.initialIndex.clamp(0, widget.characters.length - 1);
      _queue = WritingExerciseGenerator.buildCharacterLesson(
        target: widget.characters[safeIdx],
        pool: pool,
      );
    }
    _initialExerciseCount = _queue.length;

    _replayController = AnimationController(vsync: this)
      ..addStatusListener((status) {
        if (status == AnimationStatus.completed && mounted) {
          setState(() {});
        }
      });

    WidgetsBinding.instance.addPostFrameCallback((_) => _maybeAutoSpeak());
  }

  @override
  void dispose() {
    _hintTimer?.cancel();
    _replayController.dispose();
    NativeTtsService.instance.stop();
    super.dispose();
  }

  void _maybeAutoSpeak() {
    final item = _current;
    if (!mounted || item == null || !item.autoPlayAudio) return;
    final text = item.speakText ?? item.character.kana;
    if (text.isNotEmpty) {
      _speak(text, slow: false);
    }
  }

  Future<void> _speak(String text, {bool slow = false}) async {
    if (!NativeTtsService.shouldSpeakForLocale(text, widget.locale)) return;
    final profile = ref.read(platypusProvider).profile;
    final rate =
        widget.speechRate * profile.ttsSpeedMultiplier * (slow ? 0.65 : 1.0);
    await NativeTtsService.instance.speak(
      text,
      locale: widget.locale,
      speechRate: rate,
      pitch: widget.pitch,
    );
  }

  void _startReplay(WritingCharacter char) {
    if (char.strokeCount == 0) return;
    _replayController.duration = Duration(milliseconds: char.strokeCount * 680);
    _replayController.forward(from: 0.0);
    setState(() {});
  }

  void _triggerTempHint() {
    _hintTimer?.cancel();
    setState(() => _temporaryHint = true);
    _hintTimer = Timer(const Duration(seconds: 2), () {
      if (mounted) setState(() => _temporaryHint = false);
    });
  }

  void _resetStepState() {
    _hintTimer?.cancel();
    _replayController.stop();
    _replayController.reset();
    _selectedOption = null;
    _answerSubmitted = false;
    _lastWasCorrect = false;
    _feedbackText = null;
    _matchPairsDone = false;
    _completedStrokes = 0;
    _temporaryHint = false;
    _peekGlyph = false;
    _strokeFeedback = null;
    _strokeError = false;
  }

  void _recordRecognitionOutcome(
    WritingExerciseItem item, {
    required bool isCorrect,
  }) {
    if (!item.countsTowardRecognition) return;
    // Only score the FIRST attempt per exercise ID so accuracy stays honest!
    if (!_seenWrongIds.contains(item.id) &&
        !_countedExerciseIds.contains(item.id)) {
      final ch = item.character.char;
      _recogTotal[ch] = (_recogTotal[ch] ?? 0) + 1;
      if (isCorrect) {
        _recogCorrect[ch] = (_recogCorrect[ch] ?? 0) + 1;
      } else {
        _seenWrongIds.add(item.id);
      }
    }
  }

  void _submitChoice() {
    final item = _current;
    if (item == null || _selectedOption == null || _answerSubmitted) return;
    final correct = _selectedOption == item.correctAnswer;
    _recordRecognitionOutcome(item, isCorrect: correct);

    setState(() {
      _answerSubmitted = true;
      _lastWasCorrect = correct;
      _feedbackText = correct
          ? 'Correct! ${item.character.char} is "${item.character.romaji}"'
          : 'Not quite — ${item.character.char} is "${item.character.romaji}". We\'ll ask again soon.';
    });
  }

  void _handleMatchPairsCompleted(int wrongAttempts) {
    final item = _current;
    if (item == null) return;
    final clean = wrongAttempts == 0;
    _recordRecognitionOutcome(item, isCorrect: clean);
    setState(() {
      _matchPairsDone = true;
      _answerSubmitted = true;
      _lastWasCorrect = true;
      _feedbackText = clean
          ? 'All pairs matched on the first try!'
          : 'All pairs matched! ($wrongAttempts miss${wrongAttempts == 1 ? '' : 'es'})';
    });
  }

  void _handleStrokeAccepted(int strokeIndex, double _) {
    final item = _current;
    if (item == null) return;
    final nextDone = strokeIndex + 1;
    final isComplete = nextDone >= item.character.strokeCount;
    setState(() {
      _completedStrokes = nextDone;
      _temporaryHint = false;
      _strokeError = false;
      _strokeFeedback = isComplete
          ? 'Stroke complete! (Neatness is not graded — only recognition counts.)'
          : null;
      if (isComplete) {
        if (item.kind == WritingExerciseKind.traceWrite) {
          _traceDone[item.character.char] = true;
        } else if (item.kind == WritingExerciseKind.recallWrite) {
          _recallDone[item.character.char] = true;
        }
      }
    });
  }

  void _handleStrokeRejected(String reason) {
    setState(() {
      _strokeError = true;
      _strokeFeedback = reason;
    });
  }

  bool get _canPressBottomButton {
    final item = _current;
    if (item == null) return false;
    switch (item.kind) {
      case WritingExerciseKind.intro:
        return true;
      case WritingExerciseKind.multipleChoice:
        return _answerSubmitted || _selectedOption != null;
      case WritingExerciseKind.matchPairs:
        return _matchPairsDone;
      case WritingExerciseKind.traceWrite:
      case WritingExerciseKind.recallWrite:
        return _completedStrokes >= item.character.strokeCount;
    }
  }

  String get _bottomButtonLabel {
    final item = _current;
    if (item == null) return 'Finish';
    if (item.kind == WritingExerciseKind.multipleChoice && !_answerSubmitted) {
      return 'Check Answer';
    }
    return _currentIndex + 1 >= _queue.length ? 'Finish' : 'Continue';
  }

  Future<void> _onBottomPressed() async {
    final item = _current;
    if (item == null) return;

    if (item.kind == WritingExerciseKind.multipleChoice && !_answerSubmitted) {
      _submitChoice();
      return;
    }

    // Track completed unique exercises (requeue if wrong choice)
    final shouldRequeue =
        item.kind == WritingExerciseKind.multipleChoice && !_lastWasCorrect;

    if (!shouldRequeue && _countedExerciseIds.add(item.id)) {
      final ch = item.character.char;
      _exercisesDone[ch] = (_exercisesDone[ch] ?? 0) + 1;
    }

    setState(() {
      if (shouldRequeue) {
        _queue.add(item);
      }
      _currentIndex++;
      _resetStepState();
    });

    if (_isFinished) {
      await _persistResults();
    } else {
      _maybeAutoSpeak();
    }
  }

  Future<void> _persistResults() async {
    if (_savedResults || _isSaving) return;
    _savedResults = true;
    setState(() => _isSaving = true);

    final controller = ref.read(platypusProvider.notifier);
    final uniqueChars = _queue.map((e) => e.character.char).toSet();
    for (final ch in uniqueChars) {
      final totalRec = _recogTotal[ch] ?? 0;
      final correctRec = _recogCorrect[ch] ?? 0;
      final done = widget.isReviewMode
          ? WritingExerciseGenerator.exercisesPerCharacter
          : (_exercisesDone[ch] ?? 0);
      await controller.recordWritingSession(
        char: ch,
        exercisesCompleted: done,
        totalExercises: WritingExerciseGenerator.exercisesPerCharacter,
        recognitionCorrect: correctRec,
        recognitionTotal: totalRec,
        traceCompleted: _traceDone[ch] ?? false,
        recallCompleted: _recallDone[ch] ?? false,
        xpEarned: widget.isReviewMode ? 10 : 25,
      );
    }
    if (mounted) {
      setState(() => _isSaving = false);
    }
  }

  @override
  Widget build(BuildContext context) {
    if (_isFinished) {
      return _buildSummaryView();
    }

    final item = _current!;
    final progress = _queue.isEmpty
        ? 0.0
        : (_currentIndex / _queue.length).clamp(0.02, 1.0);
    final displayStep = math.min(_currentIndex + 1, _initialExerciseCount);

    return Scaffold(
      body: SafeArea(
        child: Column(
          children: [
            // Top progress bar
            Padding(
              padding: const EdgeInsets.fromLTRB(12, 10, 16, 6),
              child: Row(
                children: [
                  IconButton(
                    icon: const Icon(Icons.close_rounded),
                    onPressed: () => Navigator.of(context).pop(),
                  ),
                  Expanded(
                    child: Container(
                      height: 12,
                      padding: const EdgeInsets.all(2),
                      decoration: BoxDecoration(
                        color: PlatypusTheme.surfaceCard,
                        borderRadius: BorderRadius.circular(999),
                        border: Border.all(color: PlatypusTheme.borderCrisp),
                      ),
                      child: ClipRRect(
                        borderRadius: BorderRadius.circular(999),
                        child: LinearProgressIndicator(
                          value: progress,
                          backgroundColor: Colors.transparent,
                          color: PlatypusTheme.brandTeal,
                        ),
                      ),
                    ),
                  ),
                  const SizedBox(width: 10),
                  Text(
                    '$displayStep/$_initialExerciseCount',
                    style: const TextStyle(
                      fontFamily: 'monospace',
                      fontSize: 12,
                      fontWeight: FontWeight.w700,
                      color: PlatypusTheme.textSecondary,
                    ),
                  ),
                ],
              ),
            ),

            Expanded(
              child: SingleChildScrollView(
                padding: const EdgeInsets.fromLTRB(20, 8, 20, 16),
                child: _buildExerciseBody(item),
              ),
            ),

            if (_feedbackText != null)
              Padding(
                padding: const EdgeInsets.fromLTRB(20, 0, 20, 8),
                child: Container(
                  width: double.infinity,
                  padding: const EdgeInsets.symmetric(
                    horizontal: 14,
                    vertical: 10,
                  ),
                  decoration: BoxDecoration(
                    color: _lastWasCorrect
                        ? PlatypusTheme.successBg
                        : PlatypusTheme.errorBg,
                    borderRadius: BorderRadius.circular(12),
                    border: Border.all(
                      color: _lastWasCorrect
                          ? PlatypusTheme.brandTeal
                          : PlatypusTheme.errorBrick,
                    ),
                  ),
                  child: Text(
                    _feedbackText!,
                    textAlign: TextAlign.center,
                    style: TextStyle(
                      fontSize: 13,
                      fontWeight: FontWeight.w700,
                      color: _lastWasCorrect
                          ? PlatypusTheme.textPrimary
                          : PlatypusTheme.errorBrick,
                    ),
                  ),
                ),
              ),

            Padding(
              padding: const EdgeInsets.fromLTRB(20, 4, 20, 18),
              child: TactileButton(
                label: _bottomButtonLabel,
                backgroundColor: _canPressBottomButton
                    ? (_answerSubmitted && !_lastWasCorrect
                        ? PlatypusTheme.errorBrick
                        : PlatypusTheme.brandTeal)
                    : PlatypusTheme.surfaceElevated,
                bevelColor: _canPressBottomButton
                    ? (_answerSubmitted && !_lastWasCorrect
                        ? PlatypusTheme.errorBrick.withValues(alpha: 0.7)
                        : PlatypusTheme.brandTealBevel)
                    : PlatypusTheme.bevelDark,
                borderColor: _canPressBottomButton
                    ? PlatypusTheme.borderHighlight
                    : PlatypusTheme.borderCrisp,
                onPressed: _canPressBottomButton ? _onBottomPressed : null,
              ),
            ),
          ],
        ),
      ),
    );
  }

  Widget _buildExerciseBody(WritingExerciseItem item) {
    switch (item.kind) {
      case WritingExerciseKind.intro:
        return _buildIntroView(item);
      case WritingExerciseKind.multipleChoice:
        return _buildMultipleChoiceView(item);
      case WritingExerciseKind.matchPairs:
        return _WritingMatchPairsView(
          key: ValueKey('wmp_${item.id}_$_currentIndex'),
          item: item,
          onSpeak: (t) => _speak(t, slow: false),
          onCompleted: _handleMatchPairsCompleted,
        );
      case WritingExerciseKind.traceWrite:
      case WritingExerciseKind.recallWrite:
        return _buildStrokeView(item);
    }
  }

  Widget _buildIntroView(WritingExerciseItem item) {
    final c = item.character;
    final isReplaying = _replayController.isAnimating;
    final replayVal = isReplaying ? _replayController.value * c.strokeCount : null;

    return Column(
      crossAxisAlignment: CrossAxisAlignment.stretch,
      children: [
        _HeaderChip(label: item.title),
        const SizedBox(height: 10),
        TactileCard(
          padding: const EdgeInsets.all(20),
          child: Column(
            children: [
              Text(
                c.char,
                style: const TextStyle(
                  fontSize: 78,
                  fontWeight: FontWeight.w800,
                  color: PlatypusTheme.textPrimary,
                  height: 1.05,
                ),
              ),
              const SizedBox(height: 6),
              Text(
                c.meaning.isNotEmpty
                    ? '${c.romaji}  •  ${c.meaning}'
                    : c.romaji,
                style: const TextStyle(
                  fontFamily: 'monospace',
                  fontSize: 20,
                  fontWeight: FontWeight.w800,
                  color: PlatypusTheme.brandTeal,
                ),
              ),
              const SizedBox(height: 12),
              Row(
                mainAxisAlignment: MainAxisAlignment.center,
                children: [
                  _MiniActionPill(
                    icon: Icons.volume_up_rounded,
                    label: 'Listen',
                    onTap: () => _speak(item.speakText ?? c.kana, slow: false),
                  ),
                  const SizedBox(width: 8),
                  _MiniActionPill(
                    icon: Icons.speed_rounded,
                    label: '0.6x',
                    onTap: () => _speak(item.speakText ?? c.kana, slow: true),
                  ),
                  const SizedBox(width: 8),
                  _MiniActionPill(
                    icon: Icons.play_circle_outline_rounded,
                    label: isReplaying ? 'Playing...' : 'Strokes',
                    onTap: isReplaying ? null : () => _startReplay(c),
                  ),
                ],
              ),
              if (c.pronunciationHint.isNotEmpty) ...[
                const SizedBox(height: 14),
                Container(
                  width: double.infinity,
                  padding: const EdgeInsets.all(12),
                  decoration: BoxDecoration(
                    color: PlatypusTheme.surfaceElevated,
                    borderRadius: BorderRadius.circular(12),
                    border: Border.all(color: PlatypusTheme.borderCrisp),
                  ),
                  child: Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      const Text(
                        'HOW IT SOUNDS',
                        style: TextStyle(
                          fontFamily: 'monospace',
                          fontSize: 10,
                          fontWeight: FontWeight.w800,
                          letterSpacing: 0.8,
                          color: PlatypusTheme.brandTeal,
                        ),
                      ),
                      const SizedBox(height: 4),
                      Text(
                        c.pronunciationHint,
                        style: const TextStyle(
                          fontSize: 14,
                          fontWeight: FontWeight.w700,
                          color: PlatypusTheme.textPrimary,
                          height: 1.35,
                        ),
                      ),
                    ],
                  ),
                ),
              ],
            ],
          ),
        ),
        if (isReplaying) ...[
          const SizedBox(height: 14),
          Center(
            child: ConstrainedBox(
              constraints: const BoxConstraints(maxWidth: 210),
              child: StrokeCanvas(
                character: c,
                viewBox: widget.viewBox,
                completedStrokes: 0,
                showGuide: true,
                strictRecall: false,
                replayProgress: replayVal,
                onStrokeAccepted: (_, _) {},
                onStrokeRejected: (_) {},
              ),
            ),
          ),
        ],
        if (c.exampleWords.isNotEmpty) ...[
          const SizedBox(height: 14),
          TactileCard(
            padding: const EdgeInsets.all(14),
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                const Text(
                  'EXAMPLE WORDS',
                  style: TextStyle(
                    fontFamily: 'monospace',
                    fontSize: 10,
                    fontWeight: FontWeight.w800,
                    letterSpacing: 0.8,
                    color: PlatypusTheme.textSecondary,
                  ),
                ),
                const SizedBox(height: 8),
                for (final ex in c.exampleWords)
                  InkWell(
                    onTap: () => _speak(ex.word, slow: false),
                    borderRadius: BorderRadius.circular(10),
                    child: Padding(
                      padding: const EdgeInsets.symmetric(
                        vertical: 8,
                        horizontal: 6,
                      ),
                      child: Row(
                        children: [
                          Text(
                            ex.word,
                            style: const TextStyle(
                              fontSize: 20,
                              fontWeight: FontWeight.w800,
                              color: PlatypusTheme.textPrimary,
                            ),
                          ),
                          const SizedBox(width: 10),
                          Expanded(
                            child: Column(
                              crossAxisAlignment: CrossAxisAlignment.start,
                              children: [
                                Text(
                                  ex.romaji,
                                  style: const TextStyle(
                                    fontFamily: 'monospace',
                                    fontSize: 12,
                                    fontWeight: FontWeight.w700,
                                    color: PlatypusTheme.brandTeal,
                                  ),
                                ),
                                Text(
                                  ex.english,
                                  style: const TextStyle(
                                    fontSize: 12,
                                    color: PlatypusTheme.textSecondary,
                                  ),
                                ),
                              ],
                            ),
                          ),
                          const Icon(
                            Icons.volume_up_rounded,
                            size: 18,
                            color: PlatypusTheme.textMuted,
                          ),
                        ],
                      ),
                    ),
                  ),
              ],
            ),
          ),
        ],
      ],
    );
  }

  Widget _buildMultipleChoiceView(WritingExerciseItem item) {
    return Column(
      crossAxisAlignment: CrossAxisAlignment.stretch,
      children: [
        _HeaderChip(label: item.title),
        const SizedBox(height: 10),
        Text(
          item.prompt,
          style: const TextStyle(
            fontSize: 18,
            fontWeight: FontWeight.w800,
            color: PlatypusTheme.textPrimary,
            height: 1.3,
          ),
        ),
        const SizedBox(height: 14),
        if (item.displayHero != null || item.speakText != null)
          TactileCard(
            padding: const EdgeInsets.symmetric(vertical: 20, horizontal: 16),
            child: Column(
              children: [
                if (item.displayHero != null && !item.hideGlyph)
                  Text(
                    item.displayHero!,
                    textAlign: TextAlign.center,
                    style: TextStyle(
                      fontSize: item.displayHero!.length <= 4 ? 54 : 18,
                      fontWeight: FontWeight.w800,
                      color: PlatypusTheme.textPrimary,
                    ),
                  ),
                if (item.subLabel != null) ...[
                  const SizedBox(height: 6),
                  Text(
                    item.subLabel!,
                    textAlign: TextAlign.center,
                    style: const TextStyle(
                      fontSize: 13,
                      color: PlatypusTheme.textSecondary,
                    ),
                  ),
                ],
                if (item.speakText != null &&
                    NativeTtsService.shouldSpeakForLocale(
                      item.speakText!,
                      widget.locale,
                    )) ...[
                  const SizedBox(height: 12),
                  Row(
                    mainAxisAlignment: MainAxisAlignment.center,
                    children: [
                      _MiniActionPill(
                        icon: Icons.volume_up_rounded,
                        label: 'Listen',
                        onTap: () => _speak(item.speakText!, slow: false),
                      ),
                      const SizedBox(width: 8),
                      _MiniActionPill(
                        icon: Icons.speed_rounded,
                        label: '0.6x',
                        onTap: () => _speak(item.speakText!, slow: true),
                      ),
                    ],
                  ),
                ],
              ],
            ),
          ),
        const SizedBox(height: 16),
        for (final opt in item.options) ...[
          _OptionTile(
            label: opt,
            selected: _selectedOption == opt,
            submitted: _answerSubmitted,
            isCorrectAnswer: opt == item.correctAnswer,
            onTap: _answerSubmitted
                ? null
                : () {
                    setState(() => _selectedOption = opt);
                    if (NativeTtsService.shouldSpeakForLocale(
                      opt,
                      widget.locale,
                    )) {
                      _speak(opt, slow: false);
                    }
                  },
          ),
          const SizedBox(height: 10),
        ],
      ],
    );
  }

  Widget _buildStrokeView(WritingExerciseItem item) {
    final c = item.character;
    final isRecall = item.kind == WritingExerciseKind.recallWrite;
    final isComplete = _completedStrokes >= c.strokeCount;
    final isReplaying = _replayController.isAnimating;
    final replayVal = isReplaying ? _replayController.value * c.strokeCount : null;

    return Column(
      children: [
        Align(
          alignment: Alignment.centerLeft,
          child: _HeaderChip(label: item.title),
        ),
        const SizedBox(height: 10),
        TactileCard(
          padding: const EdgeInsets.all(14),
          child: Row(
            children: [
              GestureDetector(
                onTap: isRecall
                    ? () => setState(() => _peekGlyph = !_peekGlyph)
                    : null,
                child: Container(
                  width: 58,
                  height: 58,
                  alignment: Alignment.center,
                  decoration: BoxDecoration(
                    color: PlatypusTheme.surfaceElevated,
                    borderRadius: BorderRadius.circular(14),
                    border: Border.all(color: PlatypusTheme.borderCrisp),
                  ),
                  child: Text(
                    (!isRecall || _peekGlyph || isComplete) ? c.char : '?',
                    style: TextStyle(
                      fontSize: 30,
                      fontWeight: FontWeight.w800,
                      color: (!isRecall || _peekGlyph || isComplete)
                          ? PlatypusTheme.textPrimary
                          : PlatypusTheme.brandTeal,
                    ),
                  ),
                ),
              ),
              const SizedBox(width: 12),
              Expanded(
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    Text(
                      '${c.romaji}  •  Stroke ${_completedStrokes.clamp(0, c.strokeCount)}/${c.strokeCount}',
                      style: const TextStyle(
                        fontSize: 15,
                        fontWeight: FontWeight.w800,
                        color: PlatypusTheme.textPrimary,
                      ),
                    ),
                    const SizedBox(height: 3),
                    Text(
                      c.pronunciationHint.isNotEmpty
                          ? c.pronunciationHint
                          : (c.meaning.isNotEmpty ? c.meaning : item.prompt),
                      maxLines: 2,
                      overflow: TextOverflow.ellipsis,
                      style: const TextStyle(
                        fontSize: 12,
                        color: PlatypusTheme.textSecondary,
                      ),
                    ),
                  ],
                ),
              ),
              IconButton(
                tooltip: 'Listen',
                icon: const Icon(
                  Icons.volume_up_rounded,
                  color: PlatypusTheme.brandTeal,
                ),
                onPressed: () => _speak(item.speakText ?? c.kana, slow: false),
              ),
            ],
          ),
        ),
        const SizedBox(height: 16),
        ConstrainedBox(
          constraints: const BoxConstraints(maxWidth: 310),
          child: StrokeCanvas(
            key: ValueKey('canvas_${item.id}_$_currentIndex'),
            character: c,
            viewBox: widget.viewBox,
            completedStrokes: _completedStrokes,
            showGuide: !isRecall || _temporaryHint,
            strictRecall: isRecall,
            replayProgress: replayVal,
            onStrokeAccepted: _handleStrokeAccepted,
            onStrokeRejected: _handleStrokeRejected,
          ),
        ),
        const SizedBox(height: 12),
        if (_strokeFeedback != null)
          Container(
            width: double.infinity,
            padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 10),
            decoration: BoxDecoration(
              color: _strokeError
                  ? PlatypusTheme.errorBg
                  : PlatypusTheme.successBg,
              borderRadius: BorderRadius.circular(12),
              border: Border.all(
                color: _strokeError
                    ? PlatypusTheme.errorBrick
                    : PlatypusTheme.brandTeal,
              ),
            ),
            child: Text(
              _strokeFeedback!,
              textAlign: TextAlign.center,
              style: TextStyle(
                fontSize: 12,
                fontWeight: FontWeight.w700,
                color: _strokeError
                    ? PlatypusTheme.errorBrick
                    : PlatypusTheme.textPrimary,
              ),
            ),
          )
        else
          Text(
            item.prompt,
            textAlign: TextAlign.center,
            style: const TextStyle(
              fontSize: 12,
              color: PlatypusTheme.textSecondary,
            ),
          ),
        const SizedBox(height: 12),
        Wrap(
          spacing: 8,
          runSpacing: 8,
          alignment: WrapAlignment.center,
          children: [
            _MiniActionPill(
              icon: Icons.play_circle_outline_rounded,
              label: isReplaying ? 'Playing...' : 'Animate',
              onTap: isReplaying ? null : () => _startReplay(c),
            ),
            if (isRecall && !isComplete)
              _MiniActionPill(
                icon: Icons.lightbulb_outline_rounded,
                label: 'Hint',
                onTap: _triggerTempHint,
              ),
            _MiniActionPill(
              icon: Icons.undo_rounded,
              label: 'Undo',
              onTap: _completedStrokes > 0 && !isComplete
                  ? () => setState(() {
                        _completedStrokes--;
                        _strokeFeedback = null;
                      })
                  : null,
            ),
            _MiniActionPill(
              icon: Icons.refresh_rounded,
              label: 'Clear',
              onTap: _resetStepState,
            ),
          ],
        ),
      ],
    );
  }

  Widget _buildSummaryView() {
    var totalCorrect = 0;
    var totalItems = 0;
    for (final v in _recogCorrect.values) {
      totalCorrect += v;
    }
    for (final v in _recogTotal.values) {
      totalItems += v;
    }
    final pct = totalItems > 0 ? ((totalCorrect / totalItems) * 100).round() : 100;
    final passed = pct >= 70;

    return Scaffold(
      body: SafeArea(
        child: Padding(
          padding: const EdgeInsets.all(24),
          child: Column(
            mainAxisAlignment: MainAxisAlignment.center,
            children: [
              Container(
                width: 84,
                height: 84,
                decoration: BoxDecoration(
                  color: passed
                      ? PlatypusTheme.brandTealSoft
                      : PlatypusTheme.xpBg,
                  shape: BoxShape.circle,
                  border: Border.all(
                    color: passed
                        ? PlatypusTheme.brandTeal
                        : PlatypusTheme.xpBorder,
                    width: 2,
                  ),
                ),
                child: Icon(
                  passed ? Icons.verified_rounded : Icons.refresh_rounded,
                  size: 42,
                  color: passed
                      ? PlatypusTheme.brandTeal
                      : PlatypusTheme.xpMustard,
                ),
              ),
              const SizedBox(height: 18),
              Text(
                passed ? 'Character Progress Updated!' : 'Keep Practicing!',
                textAlign: TextAlign.center,
                style: const TextStyle(
                  fontSize: 22,
                  fontWeight: FontWeight.w800,
                  color: PlatypusTheme.textPrimary,
                ),
              ),
              const SizedBox(height: 8),
              Text(
                'Recognition accuracy: $pct% ($totalCorrect/$totalItems)\nWriting neatness is not counted toward accuracy.',
                textAlign: TextAlign.center,
                style: const TextStyle(
                  fontSize: 14,
                  color: PlatypusTheme.textSecondary,
                  height: 1.45,
                ),
              ),
              const SizedBox(height: 28),
              TactileButton(
                label: _isSaving ? 'Saving...' : 'Back to Studio',
                onPressed: _isSaving ? null : () => Navigator.of(context).pop(),
              ),
            ],
          ),
        ),
      ),
    );
  }
}

class _HeaderChip extends StatelessWidget {
  const _HeaderChip({required this.label});

  final String label;

  @override
  Widget build(BuildContext context) {
    return Container(
      padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 4),
      decoration: BoxDecoration(
        color: PlatypusTheme.brandTealSoft,
        borderRadius: BorderRadius.circular(8),
        border: Border.all(color: PlatypusTheme.brandTeal.withValues(alpha: 0.7)),
      ),
      child: Text(
        label.toUpperCase(),
        style: const TextStyle(
          fontFamily: 'monospace',
          fontSize: 10,
          fontWeight: FontWeight.w800,
          letterSpacing: 0.8,
          color: PlatypusTheme.brandTeal,
        ),
      ),
    );
  }
}

class _MiniActionPill extends StatelessWidget {
  const _MiniActionPill({
    required this.icon,
    required this.label,
    required this.onTap,
  });

  final IconData icon;
  final String label;
  final VoidCallback? onTap;

  @override
  Widget build(BuildContext context) {
    final disabled = onTap == null;
    return InkWell(
      onTap: onTap,
      borderRadius: BorderRadius.circular(10),
      child: Container(
        padding: const EdgeInsets.symmetric(horizontal: 11, vertical: 7),
        decoration: BoxDecoration(
          color: PlatypusTheme.surfaceCard,
          borderRadius: BorderRadius.circular(10),
          border: Border.all(color: PlatypusTheme.borderCrisp),
        ),
        child: Row(
          mainAxisSize: MainAxisSize.min,
          children: [
            Icon(
              icon,
              size: 16,
              color: disabled
                  ? PlatypusTheme.textMuted
                  : PlatypusTheme.brandTeal,
            ),
            const SizedBox(width: 5),
            Text(
              label,
              style: TextStyle(
                fontSize: 12,
                fontWeight: FontWeight.w700,
                color: disabled
                    ? PlatypusTheme.textMuted
                    : PlatypusTheme.textPrimary,
              ),
            ),
          ],
        ),
      ),
    );
  }
}

class _OptionTile extends StatelessWidget {
  const _OptionTile({
    required this.label,
    required this.selected,
    required this.submitted,
    required this.isCorrectAnswer,
    required this.onTap,
  });

  final String label;
  final bool selected;
  final bool submitted;
  final bool isCorrectAnswer;
  final VoidCallback? onTap;

  @override
  Widget build(BuildContext context) {
    Color bg = PlatypusTheme.surfaceCard;
    Color border = PlatypusTheme.borderCrisp;
    if (submitted) {
      if (isCorrectAnswer) {
        bg = PlatypusTheme.successBg;
        border = PlatypusTheme.brandTeal;
      } else if (selected) {
        bg = PlatypusTheme.errorBg;
        border = PlatypusTheme.errorBrick;
      }
    } else if (selected) {
      bg = PlatypusTheme.brandTealSoft;
      border = PlatypusTheme.brandTeal;
    }

    return InkWell(
      onTap: onTap,
      borderRadius: BorderRadius.circular(14),
      child: Container(
        width: double.infinity,
        padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 14),
        decoration: BoxDecoration(
          color: bg,
          borderRadius: BorderRadius.circular(14),
          border: Border.all(color: border, width: selected ? 1.8 : 1.2),
        ),
        child: Text(
          label,
          textAlign: TextAlign.center,
          style: TextStyle(
            fontSize: label.length <= 3 ? 26 : 15,
            fontWeight: FontWeight.w800,
            color: PlatypusTheme.textPrimary,
          ),
        ),
      ),
    );
  }
}

class _WritingMatchPairsView extends StatefulWidget {
  const _WritingMatchPairsView({
    super.key,
    required this.item,
    required this.onSpeak,
    required this.onCompleted,
  });

  final WritingExerciseItem item;
  final ValueChanged<String> onSpeak;
  final ValueChanged<int> onCompleted;

  @override
  State<_WritingMatchPairsView> createState() => _WritingMatchPairsViewState();
}

class _WritingMatchPairsViewState extends State<_WritingMatchPairsView> {
  late final List<WritingMatchPair> _leftItems;
  late final List<WritingMatchPair> _rightItems;
  String? _selectedLeft;
  String? _selectedRight;
  final Set<String> _matchedIds = {};
  int _wrongAttempts = 0;

  @override
  void initState() {
    super.initState();
    final rng = math.Random();
    _leftItems = List<WritingMatchPair>.from(widget.item.pairs)..shuffle(rng);
    // Sattolo derangement so no right tile starts opposite its own match
    final rights = List<WritingMatchPair>.from(_leftItems);
    if (rights.length > 1) {
      for (var i = rights.length - 1; i > 0; i--) {
        final j = rng.nextInt(i);
        final tmp = rights[i];
        rights[i] = rights[j];
        rights[j] = tmp;
      }
    }
    _rightItems = rights;
  }

  void _checkPair() {
    if (_selectedLeft == null || _selectedRight == null) return;
    if (_selectedLeft == _selectedRight) {
      final id = _selectedLeft!;
      setState(() {
        _matchedIds.add(id);
        _selectedLeft = null;
        _selectedRight = null;
      });
      if (_matchedIds.length == widget.item.pairs.length) {
        widget.onCompleted(_wrongAttempts);
      }
    } else {
      setState(() {
        _wrongAttempts++;
        _selectedLeft = null;
        _selectedRight = null;
      });
    }
  }

  @override
  Widget build(BuildContext context) {
    return Column(
      crossAxisAlignment: CrossAxisAlignment.stretch,
      children: [
        _HeaderChip(label: widget.item.title),
        const SizedBox(height: 10),
        Text(
          widget.item.prompt,
          style: const TextStyle(
            fontSize: 18,
            fontWeight: FontWeight.w800,
            color: PlatypusTheme.textPrimary,
          ),
        ),
        const SizedBox(height: 16),
        Row(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Expanded(
              child: Column(
                children: [
                  for (final p in _leftItems) ...[
                    _pairCard(
                      text: p.left,
                      matched: _matchedIds.contains(p.id),
                      selected: _selectedLeft == p.id,
                      onTap: _matchedIds.contains(p.id)
                          ? null
                          : () {
                              if (p.speakText != null) {
                                widget.onSpeak(p.speakText!);
                              }
                              setState(() => _selectedLeft = p.id);
                              _checkPair();
                            },
                    ),
                    const SizedBox(height: 10),
                  ],
                ],
              ),
            ),
            const SizedBox(width: 12),
            Expanded(
              child: Column(
                children: [
                  for (final p in _rightItems) ...[
                    _pairCard(
                      text: p.right,
                      matched: _matchedIds.contains(p.id),
                      selected: _selectedRight == p.id,
                      onTap: _matchedIds.contains(p.id)
                          ? null
                          : () {
                              setState(() => _selectedRight = p.id);
                              _checkPair();
                            },
                    ),
                    const SizedBox(height: 10),
                  ],
                ],
              ),
            ),
          ],
        ),
      ],
    );
  }

  Widget _pairCard({
    required String text,
    required bool matched,
    required bool selected,
    required VoidCallback? onTap,
  }) {
    return InkWell(
      onTap: onTap,
      borderRadius: BorderRadius.circular(12),
      child: Container(
        width: double.infinity,
        constraints: const BoxConstraints(minHeight: 54),
        alignment: Alignment.center,
        padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 10),
        decoration: BoxDecoration(
          color: matched
              ? PlatypusTheme.surfaceInset
              : selected
                  ? PlatypusTheme.brandTealSoft
                  : PlatypusTheme.surfaceCard,
          borderRadius: BorderRadius.circular(12),
          border: Border.all(
            color: matched
                ? PlatypusTheme.borderCrisp.withValues(alpha: 0.4)
                : selected
                    ? PlatypusTheme.brandTeal
                    : PlatypusTheme.borderCrisp,
            width: selected ? 1.8 : 1.2,
          ),
        ),
        child: Text(
          text,
          textAlign: TextAlign.center,
          style: TextStyle(
            fontSize: text.length <= 2 ? 22 : 13,
            fontWeight: FontWeight.w800,
            color: matched
                ? PlatypusTheme.textMuted
                : PlatypusTheme.textPrimary,
          ),
        ),
      ),
    );
  }
}
