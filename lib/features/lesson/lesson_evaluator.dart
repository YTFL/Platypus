import '../../models/course_node.dart';

/// Result returned when checking an exercise response.
class ExerciseEvaluation {
  const ExerciseEvaluation({
    required this.isCorrect,
    required this.feedbackTitle,
    required this.feedbackBody,
    this.hintText,
    this.revealedSolution,
    this.shouldRequeue = false,
  });

  final bool isCorrect;
  final String feedbackTitle;
  final String feedbackBody;
  final String? hintText;
  final String? revealedSolution;
  final bool shouldRequeue;
}

/// Evaluates user responses and manages the 3-strike mistake loop queue.
class LessonSessionEngine {
  LessonSessionEngine({
    required List<ScreenItem> screens,
    required this.mistakeConfig,
  }) : _queue = List<ScreenItem>.from(screens);

  final MistakeLoopConfig mistakeConfig;
  final List<ScreenItem> _queue;
  final Map<String, int> _strikes = {};

  int _currentIndex = 0;
  int _totalGradedAttempts = 0;
  int _correctAttempts = 0;
  int _solutionRevealedCount = 0;

  int get totalCards => _queue.length;
  int get currentIndex => _currentIndex;
  bool get isFinished => _currentIndex >= _queue.length;
  ScreenItem? get currentScreen => isFinished ? null : _queue[_currentIndex];

  int strikesFor(String screenId) => _strikes[screenId] ?? 0;

  double get accuracyRate {
    if (_totalGradedAttempts == 0) return 1.0;
    final denominator = _totalGradedAttempts +
        (mistakeConfig.incrementWordAccuracyIfRevealed
            ? 0
            : _solutionRevealedCount);
    if (denominator == 0) return 1.0;
    return (_correctAttempts / denominator).clamp(0.0, 1.0);
  }

  /// Advances past passive study cards (`VOCAB_INTRO`, `SYNTAX_FORMULA`).
  void advancePassive() {
    if (!isFinished) {
      _currentIndex++;
    }
  }

  /// Evaluates choice-based screens (`MULTIPLE_CHOICE`, `CLOZE`, `CONVERSATIONAL_TURN`).
  ExerciseEvaluation submitOption(ScreenItem screen, String selectedOption) {
    final normalizedSelected = _normalize(selectedOption);
    final normalizedCorrect = _normalize(screen.correctAnswer ?? '');
    final isCorrect =
        normalizedCorrect.isNotEmpty && normalizedSelected == normalizedCorrect;

    return _recordOutcome(
      screen: screen,
      isCorrect: isCorrect,
      specificDiagnostic: screen.distractorNotes[selectedOption],
      solutionText: screen.correctAnswer ?? screen.targetSentenceJa ?? '',
    );
  }

  /// Evaluates word-bank assembly against token sequences and acceptable strings.
  ExerciseEvaluation submitWordBank(
    ScreenItem screen,
    List<WordBankToken> selectedTokens,
  ) {
    final selectedIds = selectedTokens.map((t) => t.id).toList(growable: false);
    final matchedSequence = screen.acceptableTokenSequences.any((seq) {
      if (seq.length != selectedIds.length) return false;
      for (var i = 0; i < seq.length; i++) {
        if (seq[i] != selectedIds[i]) return false;
      }
      return true;
    });

    final joinedNoSpaces = _normalize(
      selectedTokens.map((t) => t.text).join(),
    );
    final joinedWithSpaces = _normalize(
      selectedTokens.map((t) => t.text).join(' '),
    );
    final matchedAnswer = screen.acceptableAnswers.any((ans) {
      final norm = _normalize(ans);
      return norm == joinedNoSpaces || norm == joinedWithSpaces;
    });

    final solution = screen.targetSentenceJa ??
        (screen.acceptableAnswers.isNotEmpty
            ? screen.acceptableAnswers.first
            : '');

    return _recordOutcome(
      screen: screen,
      isCorrect: matchedSequence || matchedAnswer,
      specificDiagnostic: null,
      solutionText: solution,
    );
  }

  /// Records completion of an `EXERCISE_MATCH_PAIRS` screen after all pairs match.
  ExerciseEvaluation submitMatchPairsCompleted(
    ScreenItem screen, {
    required int wrongPairAttempts,
  }) {
    _totalGradedAttempts++;
    if (wrongPairAttempts == 0) {
      _correctAttempts++;
    }
    return ExerciseEvaluation(
      isCorrect: true,
      feedbackTitle: 'All Pairs Matched',
      feedbackBody: screen.grammarExplanation ?? 'Clean matching!',
    );
  }

  /// Advances the pointer after the user dismisses the feedback banner.
  void continueAfterEvaluation(ExerciseEvaluation evaluation) {
    final screen = currentScreen;
    if (screen != null && evaluation.shouldRequeue && mistakeConfig.requeueOnError) {
      _queue.add(screen);
    }
    _currentIndex++;
  }

  ExerciseEvaluation _recordOutcome({
    required ScreenItem screen,
    required bool isCorrect,
    required String? specificDiagnostic,
    required String solutionText,
  }) {
    _totalGradedAttempts++;
    if (isCorrect) {
      _correctAttempts++;
      final explanation = screen.grammarExplanation ??
          screen.targetSentenceEn ??
          'Correct!';
      return ExerciseEvaluation(
        isCorrect: true,
        feedbackTitle: 'Correct',
        feedbackBody: explanation,
      );
    }

    final nextStrikes = (_strikes[screen.screenId] ?? 0) + 1;
    _strikes[screen.screenId] = nextStrikes;

    final maxStrikes = screen.mistakePolicy?.maxStrikesBeforeSolution ??
        mistakeConfig.solutionRevealStrikeThreshold;
    final revealSolution = nextStrikes >= maxStrikes;

    if (revealSolution) {
      _solutionRevealedCount++;
    }

    final diag = specificDiagnostic ??
        screen.defaultDiagnostic ??
        screen.grammarExplanation ??
        'Review the sentence pattern and try again.';

    final shouldRequeue = revealSolution
        ? mistakeConfig.requeueAfterSolutionReveal
        : mistakeConfig.requeueOnError;

    return ExerciseEvaluation(
      isCorrect: false,
      feedbackTitle: revealSolution
          ? 'Solution Revealed (Strike $nextStrikes/$maxStrikes)'
          : 'Check Again (Strike $nextStrikes/$maxStrikes)',
      feedbackBody: diag,
      hintText:
          (!revealSolution && mistakeConfig.showHintOnStrikes1And2)
              ? screen.hint
              : null,
      revealedSolution: revealSolution ? solutionText : null,
      shouldRequeue: shouldRequeue,
    );
  }

  static String _normalize(String input) {
    return input
        .trim()
        .replaceAll(RegExp(r'\s+'), ' ')
        .replaceAll('。', '')
        .replaceAll('.', '');
  }
}
