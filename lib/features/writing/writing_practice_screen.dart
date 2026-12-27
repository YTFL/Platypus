import 'dart:async';

import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../../core/theme/platypus_theme.dart';
import '../../core/widgets/tactile_widgets.dart';
import '../../models/writing_stroke.dart';
import '../../providers/app_providers.dart';
import '../../services/native_tts_service.dart';
import 'stroke_canvas.dart';

/// Language-agnostic interactive writing practice studio for single characters or drill lists.
class WritingPracticeScreen extends ConsumerStatefulWidget {
  const WritingPracticeScreen({
    super.key,
    required this.characters,
    required this.locale,
    this.viewBox = 109.0,
    this.speechRate = 0.92,
    this.pitch = 1.0,
    this.initialIndex = 0,
    this.title = 'Writing Practice',
    this.startInRecall = false,
    this.twoStageExercise = true,
  });

  final List<WritingCharacter> characters;
  final String locale;
  final double viewBox;
  final double speechRate;
  final double pitch;
  final int initialIndex;
  final String title;
  final bool startInRecall;
  final bool twoStageExercise;

  @override
  ConsumerState<WritingPracticeScreen> createState() =>
      _WritingPracticeScreenState();
}

class _WritingPracticeScreenState extends ConsumerState<WritingPracticeScreen>
    with SingleTickerProviderStateMixin {
  late int _index;
  late final AnimationController _replayController;

  bool _recallMode = false;
  bool _temporaryHint = false;
  bool _peekGlyph = false;
  Timer? _hintTimer;

  int _completedStrokes = 0;
  int _mistakeCount = 0;
  double _accuracySum = 0.0;
  String? _feedbackText;
  bool _isErrorFeedback = false;
  bool _savedCurrentChar = false;

  WritingCharacter get _current => widget.characters[_index];
  bool get _isCharComplete => _completedStrokes >= _current.strokeCount;

  @override
  void initState() {
    super.initState();
    _index = widget.initialIndex.clamp(0, widget.characters.length - 1);
    _recallMode = widget.startInRecall;
    _replayController = AnimationController(vsync: this)
      ..addStatusListener((status) {
        if (status == AnimationStatus.completed && mounted) {
          setState(() {});
        }
      });
    WidgetsBinding.instance.addPostFrameCallback((_) => _speakCurrent());
  }

  @override
  void dispose() {
    _hintTimer?.cancel();
    _replayController.dispose();
    NativeTtsService.instance.stop();
    super.dispose();
  }

  Future<void> _speakCurrent({bool slow = false}) async {
    final profile = ref.read(platypusProvider).profile;
    final rate =
        widget.speechRate * profile.ttsSpeedMultiplier * (slow ? 0.65 : 1.0);
    await NativeTtsService.instance.speak(
      _current.kana.isNotEmpty ? _current.kana : _current.char,
      locale: widget.locale,
      speechRate: rate,
      pitch: widget.pitch,
    );
  }

  void _startReplay() {
    final count = _current.strokeCount;
    if (count == 0) return;
    _replayController.duration = Duration(milliseconds: count * 680);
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

  void _resetCurrentCharState() {
    _hintTimer?.cancel();
    _replayController.stop();
    _replayController.reset();
    setState(() {
      _completedStrokes = 0;
      _mistakeCount = 0;
      _accuracySum = 0.0;
      _temporaryHint = false;
      _peekGlyph = false;
      _feedbackText = null;
      _isErrorFeedback = false;
      _savedCurrentChar = false;
    });
  }

  Future<void> _handleStrokeAccepted(int strokeIndex, double accuracy) async {
    setState(() {
      _completedStrokes = strokeIndex + 1;
      _accuracySum += accuracy;
      _temporaryHint = false;
      _feedbackText = null;
      _isErrorFeedback = false;
    });

    if (_isCharComplete && !_savedCurrentChar) {
      _savedCurrentChar = true;
      final strokeCount = _current.strokeCount.clamp(1, 99);
      final rawAvg = _accuracySum / strokeCount;
      final penalty = (_mistakeCount * 0.05).clamp(0.0, 0.35);
      final finalAcc = (rawAvg - penalty).clamp(0.4, 1.0);

      setState(() {
        _feedbackText =
            'Cleanly written! ${(finalAcc * 100).round()}% accuracy';
        _isErrorFeedback = false;
      });

      await ref.read(platypusProvider.notifier).recordWritingPractice(
            char: _current.char,
            isRecallMode: _recallMode,
            accuracy: finalAcc,
            xpEarned: _recallMode ? 8 : 5,
          );
    }
  }

  void _handleStrokeRejected(String reason) {
    setState(() {
      _mistakeCount++;
      _feedbackText = reason;
      _isErrorFeedback = true;
    });
  }

  void _advanceNext() {
    if (widget.twoStageExercise && !_recallMode) {
      setState(() => _recallMode = true);
      _resetCurrentCharState();
      return;
    }
    if (_index + 1 < widget.characters.length) {
      setState(() {
        _index++;
        _recallMode = widget.startInRecall;
      });
      _resetCurrentCharState();
      _speakCurrent();
    } else {
      Navigator.of(context).pop();
    }
  }

  @override
  Widget build(BuildContext context) {
    final profile = ref.watch(platypusProvider).profile;
    final total = widget.characters.length;
    final charProgress = _current.strokeCount > 0
        ? _completedStrokes / _current.strokeCount
        : 0.0;
    final overallProgress =
        total > 0 ? (_index + charProgress) / total : charProgress;

    final isReplaying = _replayController.isAnimating;
    final replayVal = isReplaying
        ? _replayController.value * _current.strokeCount
        : null;

    return Scaffold(
      body: SafeArea(
        child: Column(
          children: [
            // Top bar with progress + Trace/Recall toggle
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
                          value: overallProgress.clamp(0.03, 1.0),
                          backgroundColor: Colors.transparent,
                          color: PlatypusTheme.brandTeal,
                        ),
                      ),
                    ),
                  ),
                  const SizedBox(width: 10),
                  _ModeTogglePill(
                    recallMode: _recallMode,
                    onChanged: (val) {
                      setState(() => _recallMode = val);
                      _resetCurrentCharState();
                    },
                  ),
                ],
              ),
            ),

            Expanded(
              child: SingleChildScrollView(
                padding: const EdgeInsets.fromLTRB(20, 8, 20, 16),
                child: Column(
                  children: [
                    // Prompt Card
                    TactileCard(
                      padding: const EdgeInsets.all(14),
                      child: Row(
                        children: [
                          GestureDetector(
                            onTap: _recallMode
                                ? () => setState(() => _peekGlyph = !_peekGlyph)
                                : null,
                            child: Container(
                              width: 58,
                              height: 58,
                              alignment: Alignment.center,
                              decoration: BoxDecoration(
                                color: PlatypusTheme.surfaceElevated,
                                borderRadius: BorderRadius.circular(14),
                                border:
                                    Border.all(color: PlatypusTheme.borderCrisp),
                              ),
                              child: Text(
                                (!_recallMode || _peekGlyph || _isCharComplete)
                                    ? _current.char
                                    : '?',
                                style: TextStyle(
                                  fontSize: 30,
                                  fontWeight: FontWeight.w800,
                                  color: (!_recallMode ||
                                          _peekGlyph ||
                                          _isCharComplete)
                                      ? PlatypusTheme.textPrimary
                                      : PlatypusTheme.brandTeal,
                                ),
                              ),
                            ),
                          ),
                          const SizedBox(width: 14),
                          Expanded(
                            child: Column(
                              crossAxisAlignment: CrossAxisAlignment.start,
                              children: [
                                Text(
                                  profile.showSubtext
                                      ? '${_current.romaji} • Stroke ${_completedStrokes.clamp(0, _current.strokeCount)}/${_current.strokeCount}'
                                      : 'Stroke ${_completedStrokes.clamp(0, _current.strokeCount)}/${_current.strokeCount}',
                                  style: const TextStyle(
                                    fontSize: 16,
                                    fontWeight: FontWeight.w800,
                                    color: PlatypusTheme.textPrimary,
                                  ),
                                ),
                                const SizedBox(height: 3),
                                Text(
                                  _current.meaning.isNotEmpty
                                      ? _current.meaning
                                      : _current.kana,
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
                            tooltip: 'Speak',
                            icon: const Icon(
                              Icons.volume_up_rounded,
                              color: PlatypusTheme.brandTeal,
                            ),
                            onPressed: () => _speakCurrent(slow: false),
                          ),
                          IconButton(
                            tooltip: 'Slow speech',
                            icon: const Icon(
                              Icons.slow_motion_video_rounded,
                              color: PlatypusTheme.textSecondary,
                            ),
                            onPressed: () => _speakCurrent(slow: true),
                          ),
                        ],
                      ),
                    ),

                    const SizedBox(height: 18),

                    ConstrainedBox(
                      constraints: const BoxConstraints(maxWidth: 320),
                      child: StrokeCanvas(
                        character: _current,
                        viewBox: widget.viewBox,
                        completedStrokes: _completedStrokes,
                        showGuide: !_recallMode || _temporaryHint,
                        strictRecall: _recallMode,
                        replayProgress: replayVal,
                        onStrokeAccepted: _handleStrokeAccepted,
                        onStrokeRejected: _handleStrokeRejected,
                      ),
                    ),

                    const SizedBox(height: 14),

                    if (_feedbackText != null)
                      Container(
                        width: double.infinity,
                        padding: const EdgeInsets.symmetric(
                          horizontal: 14,
                          vertical: 10,
                        ),
                        decoration: BoxDecoration(
                          color: _isErrorFeedback
                              ? PlatypusTheme.errorBg
                              : PlatypusTheme.successBg,
                          borderRadius: BorderRadius.circular(12),
                          border: Border.all(
                            color: _isErrorFeedback
                                ? PlatypusTheme.errorBrick
                                : PlatypusTheme.brandTeal,
                          ),
                        ),
                        child: Text(
                          _feedbackText!,
                          textAlign: TextAlign.center,
                          style: TextStyle(
                            fontSize: 13,
                            fontWeight: FontWeight.w700,
                            color: _isErrorFeedback
                                ? PlatypusTheme.errorBrick
                                : PlatypusTheme.textPrimary,
                          ),
                        ),
                      )
                    else
                      Text(
                        _recallMode
                            ? 'Write "${_current.romaji}" from memory (${_index + 1}/$total)'
                            : 'Trace stroke ${_completedStrokes + 1} from the numbered dot (${_index + 1}/$total)',
                        style: const TextStyle(
                          fontSize: 12,
                          color: PlatypusTheme.textSecondary,
                        ),
                      ),

                    const SizedBox(height: 14),

                    // Canvas controls
                    Wrap(
                      spacing: 10,
                      runSpacing: 8,
                      alignment: WrapAlignment.center,
                      children: [
                        _CanvasActionChip(
                          icon: Icons.play_circle_outline_rounded,
                          label: isReplaying ? 'Playing...' : 'Animate',
                          onTap: isReplaying ? null : _startReplay,
                        ),
                        if (_recallMode && !_isCharComplete)
                          _CanvasActionChip(
                            icon: Icons.lightbulb_outline_rounded,
                            label: 'Hint',
                            onTap: _triggerTempHint,
                          ),
                        _CanvasActionChip(
                          icon: Icons.undo_rounded,
                          label: 'Undo',
                          onTap: _completedStrokes > 0 && !_isCharComplete
                              ? () => setState(() {
                                    _completedStrokes--;
                                    _feedbackText = null;
                                  })
                              : null,
                        ),
                        _CanvasActionChip(
                          icon: Icons.refresh_rounded,
                          label: 'Clear',
                          onTap: _resetCurrentCharState,
                        ),
                      ],
                    ),
                  ],
                ),
              ),
            ),

            Padding(
              padding: const EdgeInsets.fromLTRB(20, 8, 20, 18),
              child: TactileButton(
                label: _isCharComplete
                    ? (widget.twoStageExercise && !_recallMode
                        ? 'Continue to Recall'
                        : (_index + 1 < total ? 'Next Character' : 'Finish'))
                    : (_index + 1 < total ? 'Skip Character' : 'Done'),
                backgroundColor: _isCharComplete
                    ? PlatypusTheme.brandTeal
                    : PlatypusTheme.surfaceElevated,
                bevelColor: _isCharComplete
                    ? PlatypusTheme.brandTealBevel
                    : PlatypusTheme.bevelDark,
                borderColor: _isCharComplete
                    ? PlatypusTheme.borderHighlight
                    : PlatypusTheme.borderCrisp,
                onPressed: _advanceNext,
              ),
            ),
          ],
        ),
      ),
    );
  }
}

class _ModeTogglePill extends StatelessWidget {
  const _ModeTogglePill({
    required this.recallMode,
    required this.onChanged,
  });

  final bool recallMode;
  final ValueChanged<bool> onChanged;

  @override
  Widget build(BuildContext context) {
    return Container(
      padding: const EdgeInsets.all(3),
      decoration: BoxDecoration(
        color: PlatypusTheme.surfaceCard,
        borderRadius: BorderRadius.circular(10),
        border: Border.all(color: PlatypusTheme.borderCrisp),
      ),
      child: Row(
        mainAxisSize: MainAxisSize.min,
        children: [
          _pillItem('Trace', !recallMode, () => onChanged(false)),
          _pillItem('Recall', recallMode, () => onChanged(true)),
        ],
      ),
    );
  }

  Widget _pillItem(String label, bool active, VoidCallback onTap) {
    return GestureDetector(
      onTap: onTap,
      child: Container(
        padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 5),
        decoration: BoxDecoration(
          color: active ? PlatypusTheme.brandTealSoft : Colors.transparent,
          borderRadius: BorderRadius.circular(7),
          border: Border.all(
            color: active ? PlatypusTheme.brandTeal : Colors.transparent,
          ),
        ),
        child: Text(
          label,
          style: TextStyle(
            fontFamily: 'monospace',
            fontSize: 11,
            fontWeight: FontWeight.w700,
            color:
                active ? PlatypusTheme.textPrimary : PlatypusTheme.textSecondary,
          ),
        ),
      ),
    );
  }
}

class _CanvasActionChip extends StatelessWidget {
  const _CanvasActionChip({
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
        padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 8),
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
            const SizedBox(width: 6),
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
