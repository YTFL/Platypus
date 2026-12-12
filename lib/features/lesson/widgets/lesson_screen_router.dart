import 'dart:math' as math;

import 'package:flutter/material.dart';

import '../../../core/languages/language_adapter.dart';
import '../../../core/theme/platypus_theme.dart';
import '../../../core/widgets/tactile_widgets.dart';
import '../../../models/course_node.dart';

/// Dispatches rendering across all 7 Platypus curriculum screen types.
class LessonScreenRouter extends StatelessWidget {
  const LessonScreenRouter({
    super.key,
    required this.node,
    required this.screen,
    required this.adapter,
    required this.showSubtext,
    required this.locked,
    required this.selectedOption,
    required this.selectedTokens,
    required this.onOptionSelected,
    required this.onTokensChanged,
    required this.onMatchPairsCompleted,
    required this.onSpeakText,
  });

  final CourseNode node;
  final ScreenItem screen;
  final LanguageAdapter adapter;
  final bool showSubtext;
  final bool locked;
  final String? selectedOption;
  final List<WordBankToken> selectedTokens;
  final ValueChanged<String> onOptionSelected;
  final ValueChanged<List<WordBankToken>> onTokensChanged;
  final ValueChanged<int> onMatchPairsCompleted;
  final void Function(String text, {bool slow}) onSpeakText;

  @override
  Widget build(BuildContext context) {
    switch (screen.screenType) {
      case 'VOCAB_INTRO':
        return _VocabIntroView(
          node: node,
          screen: screen,
          adapter: adapter,
          showSubtext: showSubtext,
          onSpeakText: onSpeakText,
        );
      case 'SYNTAX_FORMULA':
      case 'SYNTAX_CARD':
        return _SyntaxFormulaView(
          screen: screen,
          adapter: adapter,
          showSubtext: showSubtext,
          onSpeakText: onSpeakText,
        );
      case 'EXERCISE_MULTIPLE_CHOICE':
        return _ChoiceExerciseView(
          screen: screen,
          adapter: adapter,
          locked: locked,
          selectedOption: selectedOption,
          onOptionSelected: onOptionSelected,
        );
      case 'EXERCISE_CLOZE':
        return _ClozeExerciseView(
          screen: screen,
          adapter: adapter,
          showSubtext: showSubtext,
          locked: locked,
          selectedOption: selectedOption,
          onOptionSelected: onOptionSelected,
        );
      case 'EXERCISE_WORD_BANK':
        return _WordBankExerciseView(
          key: ValueKey(screen.screenId),
          screen: screen,
          adapter: adapter,
          locked: locked,
          selectedTokens: selectedTokens,
          onTokensChanged: onTokensChanged,
          onSpeakToken: (text) => onSpeakText(text, slow: false),
        );
      case 'EXERCISE_MATCH_PAIRS':
        return _MatchPairsView(
          key: ValueKey(screen.screenId),
          screen: screen,
          adapter: adapter,
          showSubtext: showSubtext,
          locked: locked,
          onSpeakText: (text) => onSpeakText(text, slow: false),
          onAllMatched: onMatchPairsCompleted,
        );
      case 'EXERCISE_CONVERSATIONAL_TURN':
        return _ConversationalTurnView(
          screen: screen,
          adapter: adapter,
          locked: locked,
          selectedOption: selectedOption,
          onOptionSelected: onOptionSelected,
          onSpeakPartner: onSpeakText,
        );
      default:
        return Center(
          child: Text(
            'Unsupported screen type: ${screen.screenType}',
            style: const TextStyle(color: PlatypusTheme.textSecondary),
          ),
        );
    }
  }
}

class _AudioButtonsRow extends StatelessWidget {
  const _AudioButtonsRow({
    required this.onNormal,
    required this.onSlow,
  });

  final VoidCallback onNormal;
  final VoidCallback onSlow;

  @override
  Widget build(BuildContext context) {
    return Row(
      mainAxisSize: MainAxisSize.min,
      children: [
        _SmallAudioPill(
          icon: Icons.volume_up_rounded,
          label: 'Listen',
          onTap: onNormal,
        ),
        const SizedBox(width: 8),
        _SmallAudioPill(
          icon: Icons.speed_rounded,
          label: '0.6x',
          onTap: onSlow,
        ),
      ],
    );
  }
}

class _SmallAudioPill extends StatelessWidget {
  const _SmallAudioPill({
    required this.icon,
    required this.label,
    required this.onTap,
  });

  final IconData icon;
  final String label;
  final VoidCallback onTap;

  @override
  Widget build(BuildContext context) {
    return InkWell(
      onTap: onTap,
      borderRadius: BorderRadius.circular(12),
      child: Container(
        padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 8),
        decoration: BoxDecoration(
          color: PlatypusTheme.brandTealSoft,
          borderRadius: BorderRadius.circular(12),
          border: Border.all(
            color: PlatypusTheme.brandTeal.withValues(alpha: 0.65),
          ),
        ),
        child: Row(
          mainAxisSize: MainAxisSize.min,
          children: [
            Icon(icon, size: 17, color: PlatypusTheme.textPrimary),
            const SizedBox(width: 6),
            Text(
              label,
              style: const TextStyle(
                fontFamily: 'monospace',
                fontSize: 12,
                fontWeight: FontWeight.w700,
                color: PlatypusTheme.textPrimary,
              ),
            ),
          ],
        ),
      ),
    );
  }
}

class _VocabIntroView extends StatelessWidget {
  const _VocabIntroView({
    required this.node,
    required this.screen,
    required this.adapter,
    required this.showSubtext,
    required this.onSpeakText,
  });

  final CourseNode node;
  final ScreenItem screen;
  final LanguageAdapter adapter;
  final bool showSubtext;
  final void Function(String text, {bool slow}) onSpeakText;

  @override
  Widget build(BuildContext context) {
    CoreVocabItem? vocab;
    for (final v in node.coreVocabulary) {
      if (v.vocabId == screen.vocabRef) {
        vocab = v;
        break;
      }
    }

    final speech = adapter.ttsSpeechText(screen);
    final subtext = adapter.secondarySubtext(screen, showSubtext: showSubtext);

    return ListView(
      padding: const EdgeInsets.all(20),
      children: [
        const Text(
          'NEW VOCABULARY',
          style: TextStyle(
            fontFamily: 'monospace',
            fontSize: 11,
            fontWeight: FontWeight.w700,
            letterSpacing: 0.9,
            color: PlatypusTheme.brandTeal,
          ),
        ),
        const SizedBox(height: 12),
        TactileCard(
          padding: const EdgeInsets.all(22),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              Row(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Expanded(
                    child: Column(
                      crossAxisAlignment: CrossAxisAlignment.start,
                      children: [
                        Text(
                          screen.targetSentenceJa ?? vocab?.surfaceText ?? '',
                          textDirection: adapter.textDirection,
                          style: const TextStyle(
                            fontSize: 34,
                            fontWeight: FontWeight.w800,
                            color: PlatypusTheme.textPrimary,
                          ),
                        ),
                        if (screen.targetSentenceKana != null &&
                            screen.targetSentenceKana !=
                                screen.targetSentenceJa) ...[
                          const SizedBox(height: 4),
                          Text(
                            screen.targetSentenceKana!,
                            style: const TextStyle(
                              fontSize: 18,
                              fontWeight: FontWeight.w600,
                              color: PlatypusTheme.brandTeal,
                            ),
                          ),
                        ],
                        if (subtext != null) ...[
                          const SizedBox(height: 4),
                          Text(
                            subtext,
                            style: const TextStyle(
                              fontFamily: 'monospace',
                              fontSize: 14,
                              color: PlatypusTheme.textSecondary,
                            ),
                          ),
                        ],
                      ],
                    ),
                  ),
                  if (vocab != null && vocab.partOfSpeech.isNotEmpty)
                    Container(
                      padding: const EdgeInsets.symmetric(
                        horizontal: 8,
                        vertical: 4,
                      ),
                      decoration: BoxDecoration(
                        color: PlatypusTheme.surfaceInset,
                        borderRadius: BorderRadius.circular(8),
                        border: Border.all(color: PlatypusTheme.borderCrisp),
                      ),
                      child: Text(
                        vocab.partOfSpeech.toUpperCase(),
                        style: const TextStyle(
                          fontFamily: 'monospace',
                          fontSize: 10,
                          fontWeight: FontWeight.w700,
                          color: PlatypusTheme.textSecondary,
                        ),
                      ),
                    ),
                ],
              ),
              const SizedBox(height: 16),
              const Divider(),
              const SizedBox(height: 16),
              Text(
                screen.targetSentenceEn ?? vocab?.english ?? '',
                style: const TextStyle(
                  fontSize: 20,
                  fontWeight: FontWeight.w800,
                  color: PlatypusTheme.textPrimary,
                ),
              ),
              if (vocab != null && vocab.pitchAccent.isNotEmpty) ...[
                const SizedBox(height: 8),
                Text(
                  'Pitch accent: ${vocab.pitchAccent}',
                  style: const TextStyle(
                    fontFamily: 'monospace',
                    fontSize: 11,
                    color: PlatypusTheme.textSecondary,
                  ),
                ),
              ],
              if (screen.explanation != null) ...[
                const SizedBox(height: 12),
                Text(
                  screen.explanation!,
                  style: const TextStyle(
                    fontSize: 13,
                    height: 1.5,
                    color: PlatypusTheme.textSecondary,
                  ),
                ),
              ],
              const SizedBox(height: 18),
              _AudioButtonsRow(
                onNormal: () => onSpeakText(speech, slow: false),
                onSlow: () => onSpeakText(speech, slow: true),
              ),
            ],
          ),
        ),
      ],
    );
  }
}

class _SyntaxFormulaView extends StatelessWidget {
  const _SyntaxFormulaView({
    required this.screen,
    required this.adapter,
    required this.showSubtext,
    required this.onSpeakText,
  });

  final ScreenItem screen;
  final LanguageAdapter adapter;
  final bool showSubtext;
  final void Function(String text, {bool slow}) onSpeakText;

  @override
  Widget build(BuildContext context) {
    final speech = adapter.ttsSpeechText(screen);
    final subtext = adapter.secondarySubtext(screen, showSubtext: showSubtext);

    return ListView(
      padding: const EdgeInsets.all(20),
      children: [
        const Text(
          'GRAMMAR PATTERN',
          style: TextStyle(
            fontFamily: 'monospace',
            fontSize: 11,
            fontWeight: FontWeight.w700,
            letterSpacing: 0.9,
            color: PlatypusTheme.brandTeal,
          ),
        ),
        const SizedBox(height: 12),
        TactileCard(
          padding: const EdgeInsets.all(20),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              Text(
                screen.headline ?? '',
                style: const TextStyle(
                  fontSize: 18,
                  fontWeight: FontWeight.w800,
                  color: PlatypusTheme.textPrimary,
                ),
              ),
              const SizedBox(height: 10),
              Text(
                screen.explanation ?? screen.grammarExplanation ?? '',
                style: const TextStyle(
                  fontSize: 14,
                  height: 1.5,
                  color: PlatypusTheme.textSecondary,
                ),
              ),
              if (screen.targetSentenceJa != null) ...[
                const SizedBox(height: 18),
                Container(
                  width: double.infinity,
                  padding: const EdgeInsets.all(16),
                  decoration: BoxDecoration(
                    color: PlatypusTheme.surfaceInset,
                    borderRadius: BorderRadius.circular(14),
                    border: Border.all(color: PlatypusTheme.borderCrisp),
                  ),
                  child: Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      Text(
                        screen.targetSentenceJa!,
                        textDirection: adapter.textDirection,
                        style: const TextStyle(
                          fontSize: 20,
                          fontWeight: FontWeight.w800,
                          color: PlatypusTheme.textPrimary,
                        ),
                      ),
                      if (screen.targetSentenceKana != null &&
                          screen.targetSentenceKana !=
                              screen.targetSentenceJa) ...[
                        const SizedBox(height: 4),
                        Text(
                          screen.targetSentenceKana!,
                          style: const TextStyle(
                            fontSize: 14,
                            color: PlatypusTheme.brandTeal,
                          ),
                        ),
                      ],
                      if (subtext != null) ...[
                        const SizedBox(height: 4),
                        Text(
                          subtext,
                          style: const TextStyle(
                            fontFamily: 'monospace',
                            fontSize: 12,
                            color: PlatypusTheme.textSecondary,
                          ),
                        ),
                      ],
                      if (screen.targetSentenceEn != null) ...[
                        const SizedBox(height: 8),
                        Text(
                          screen.targetSentenceEn!,
                          style: const TextStyle(
                            fontSize: 14,
                            fontWeight: FontWeight.w600,
                            color: PlatypusTheme.textPrimary,
                          ),
                        ),
                      ],
                      const SizedBox(height: 12),
                      _AudioButtonsRow(
                        onNormal: () => onSpeakText(speech, slow: false),
                        onSlow: () => onSpeakText(speech, slow: true),
                      ),
                    ],
                  ),
                ),
              ],
            ],
          ),
        ),
      ],
    );
  }
}

class _ChoiceExerciseView extends StatelessWidget {
  const _ChoiceExerciseView({
    required this.screen,
    required this.adapter,
    required this.locked,
    required this.selectedOption,
    required this.onOptionSelected,
  });

  final ScreenItem screen;
  final LanguageAdapter adapter;
  final bool locked;
  final String? selectedOption;
  final ValueChanged<String> onOptionSelected;

  @override
  Widget build(BuildContext context) {
    return ListView(
      padding: const EdgeInsets.all(20),
      children: [
        const Text(
          'SELECT THE BEST ANSWER',
          style: TextStyle(
            fontFamily: 'monospace',
            fontSize: 11,
            fontWeight: FontWeight.w700,
            letterSpacing: 0.9,
            color: PlatypusTheme.brandTeal,
          ),
        ),
        const SizedBox(height: 10),
        Text(
          screen.prompt ?? '',
          style: const TextStyle(
            fontSize: 18,
            fontWeight: FontWeight.w800,
            height: 1.35,
            color: PlatypusTheme.textPrimary,
          ),
        ),
        const SizedBox(height: 18),
        for (final option in screen.options)
          Padding(
            padding: const EdgeInsets.only(bottom: 12),
            child: TactileCard(
              padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 16),
              color: selectedOption == option
                  ? PlatypusTheme.brandTealSoft
                  : PlatypusTheme.surfaceElevated,
              borderColor: selectedOption == option
                  ? PlatypusTheme.brandTeal
                  : PlatypusTheme.borderCrisp,
              bevelColor: selectedOption == option
                  ? PlatypusTheme.brandTealBevel
                  : PlatypusTheme.bevelDark,
              onTap: locked ? null : () => onOptionSelected(option),
              child: Text(
                option,
                textDirection: adapter.textDirection,
                style: const TextStyle(
                  fontSize: 16,
                  fontWeight: FontWeight.w700,
                  color: PlatypusTheme.textPrimary,
                ),
              ),
            ),
          ),
      ],
    );
  }
}

class _ClozeExerciseView extends StatelessWidget {
  const _ClozeExerciseView({
    required this.screen,
    required this.adapter,
    required this.showSubtext,
    required this.locked,
    required this.selectedOption,
    required this.onOptionSelected,
  });

  final ScreenItem screen;
  final LanguageAdapter adapter;
  final bool showSubtext;
  final bool locked;
  final String? selectedOption;
  final ValueChanged<String> onOptionSelected;

  @override
  Widget build(BuildContext context) {
    final sentence = (screen.sentenceWithBlank ?? '')
        .replaceAll('[___]', selectedOption ?? '[ ___ ]')
        .replaceAll('[ ? ]', selectedOption ?? '[ ___ ]');
    final subtext = adapter.secondarySubtext(screen, showSubtext: showSubtext);

    return ListView(
      padding: const EdgeInsets.all(20),
      children: [
        const Text(
          'FILL IN THE BLANK',
          style: TextStyle(
            fontFamily: 'monospace',
            fontSize: 11,
            fontWeight: FontWeight.w700,
            letterSpacing: 0.9,
            color: PlatypusTheme.brandTeal,
          ),
        ),
        const SizedBox(height: 10),
        Text(
          screen.prompt ?? '',
          style: const TextStyle(
            fontSize: 17,
            fontWeight: FontWeight.w800,
            color: PlatypusTheme.textPrimary,
          ),
        ),
        const SizedBox(height: 16),
        TactileCard(
          padding: const EdgeInsets.all(18),
          color: PlatypusTheme.surfaceCard,
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              Text(
                sentence,
                textDirection: adapter.textDirection,
                style: const TextStyle(
                  fontSize: 22,
                  fontWeight: FontWeight.w800,
                  color: PlatypusTheme.textPrimary,
                ),
              ),
              if (screen.targetSentenceEn != null) ...[
                const SizedBox(height: 8),
                Text(
                  screen.targetSentenceEn!,
                  style: const TextStyle(
                    fontSize: 13,
                    color: PlatypusTheme.textSecondary,
                  ),
                ),
              ],
              if (subtext != null) ...[
                const SizedBox(height: 4),
                Text(
                  subtext,
                  style: const TextStyle(
                    fontFamily: 'monospace',
                    fontSize: 11,
                    color: PlatypusTheme.textMuted,
                  ),
                ),
              ],
            ],
          ),
        ),
        const SizedBox(height: 20),
        Wrap(
          spacing: 10,
          runSpacing: 10,
          children: [
            for (final option in screen.options)
              SizedBox(
                width: (MediaQuery.of(context).size.width - 52) / 2,
                child: TactileCard(
                  padding: const EdgeInsets.symmetric(
                    horizontal: 14,
                    vertical: 14,
                  ),
                  color: selectedOption == option
                      ? PlatypusTheme.brandTealSoft
                      : PlatypusTheme.surfaceElevated,
                  borderColor: selectedOption == option
                      ? PlatypusTheme.brandTeal
                      : PlatypusTheme.borderCrisp,
                  bevelColor: selectedOption == option
                      ? PlatypusTheme.brandTealBevel
                      : PlatypusTheme.bevelDark,
                  onTap: locked ? null : () => onOptionSelected(option),
                  child: Center(
                    child: Text(
                      option,
                      textDirection: adapter.textDirection,
                      style: const TextStyle(
                        fontSize: 16,
                        fontWeight: FontWeight.w800,
                        color: PlatypusTheme.textPrimary,
                      ),
                    ),
                  ),
                ),
              ),
          ],
        ),
      ],
    );
  }
}

class _WordBankExerciseView extends StatefulWidget {
  const _WordBankExerciseView({
    super.key,
    required this.screen,
    required this.adapter,
    required this.locked,
    required this.selectedTokens,
    required this.onTokensChanged,
    required this.onSpeakToken,
  });

  final ScreenItem screen;
  final LanguageAdapter adapter;
  final bool locked;
  final List<WordBankToken> selectedTokens;
  final ValueChanged<List<WordBankToken>> onTokensChanged;
  final ValueChanged<String> onSpeakToken;

  @override
  State<_WordBankExerciseView> createState() => _WordBankExerciseViewState();
}

class _WordBankExerciseViewState extends State<_WordBankExerciseView> {
  late final List<WordBankToken> _shuffledTokens;

  @override
  void initState() {
    super.initState();
    _shuffledTokens = List<WordBankToken>.from(widget.screen.tokens)
      ..shuffle(math.Random(widget.screen.screenId.hashCode));
  }

  @override
  Widget build(BuildContext context) {
    final selectedIds = widget.selectedTokens.map((t) => t.id).toSet();

    return ListView(
      padding: const EdgeInsets.all(20),
      children: [
        const Text(
          'ASSEMBLE THE SENTENCE',
          style: TextStyle(
            fontFamily: 'monospace',
            fontSize: 11,
            fontWeight: FontWeight.w700,
            letterSpacing: 0.9,
            color: PlatypusTheme.brandTeal,
          ),
        ),
        const SizedBox(height: 10),
        Text(
          widget.screen.prompt ?? '',
          style: const TextStyle(
            fontSize: 18,
            fontWeight: FontWeight.w800,
            color: PlatypusTheme.textPrimary,
          ),
        ),
        const SizedBox(height: 16),
        TactileCard(
          padding: const EdgeInsets.all(16),
          color: PlatypusTheme.surfaceInset,
          child: ConstrainedBox(
            constraints: const BoxConstraints(minHeight: 74),
            child: widget.selectedTokens.isEmpty
                ? const Center(
                    child: Text(
                      'Tap tokens below in the right word order',
                      style: TextStyle(
                        fontSize: 13,
                        color: PlatypusTheme.textMuted,
                      ),
                    ),
                  )
                : Wrap(
                    spacing: 8,
                    runSpacing: 8,
                    textDirection: widget.adapter.textDirection,
                    children: [
                      for (final token in widget.selectedTokens)
                        _TokenChip(
                          label: token.text,
                          selected: true,
                          onTap: widget.locked
                              ? null
                              : () {
                                  final next = List<WordBankToken>.from(
                                    widget.selectedTokens,
                                  )..removeWhere((t) => t.id == token.id);
                                  widget.onTokensChanged(next);
                                },
                        ),
                    ],
                  ),
          ),
        ),
        const SizedBox(height: 22),
        Wrap(
          spacing: 10,
          runSpacing: 10,
          alignment: WrapAlignment.center,
          textDirection: widget.adapter.textDirection,
          children: [
            for (final token in _shuffledTokens)
              Opacity(
                opacity: selectedIds.contains(token.id) ? 0.28 : 1.0,
                child: _TokenChip(
                  label: token.text,
                  selected: false,
                  onTap: widget.locked || selectedIds.contains(token.id)
                      ? null
                      : () {
                          widget.onSpeakToken(token.text);
                          final next = List<WordBankToken>.from(
                            widget.selectedTokens,
                          )..add(token);
                          widget.onTokensChanged(next);
                        },
                ),
              ),
          ],
        ),
      ],
    );
  }
}

class _TokenChip extends StatelessWidget {
  const _TokenChip({
    required this.label,
    required this.selected,
    required this.onTap,
  });

  final String label;
  final bool selected;
  final VoidCallback? onTap;

  @override
  Widget build(BuildContext context) {
    return GestureDetector(
      onTap: onTap,
      child: Container(
        decoration: BoxDecoration(
          color: PlatypusTheme.bevelDark,
          borderRadius: BorderRadius.circular(12),
        ),
        padding: const EdgeInsets.only(bottom: 3),
        child: Container(
          padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 10),
          decoration: BoxDecoration(
            color: selected
                ? PlatypusTheme.brandTealSoft
                : PlatypusTheme.surfaceElevated,
            borderRadius: BorderRadius.circular(11),
            border: Border.all(
              color: selected
                  ? PlatypusTheme.brandTeal
                  : PlatypusTheme.borderCrisp,
            ),
          ),
          child: Text(
            label,
            style: const TextStyle(
              fontSize: 16,
              fontWeight: FontWeight.w700,
              color: PlatypusTheme.textPrimary,
            ),
          ),
        ),
      ),
    );
  }
}

class _MatchPairsView extends StatefulWidget {
  const _MatchPairsView({
    super.key,
    required this.screen,
    required this.adapter,
    required this.showSubtext,
    required this.locked,
    required this.onSpeakText,
    required this.onAllMatched,
  });

  final ScreenItem screen;
  final LanguageAdapter adapter;
  final bool showSubtext;
  final bool locked;
  final ValueChanged<String> onSpeakText;
  final ValueChanged<int> onAllMatched;

  @override
  State<_MatchPairsView> createState() => _MatchPairsViewState();
}

class _MatchPairsViewState extends State<_MatchPairsView> {
  late final List<MatchPairItem> _leftItems;
  late final List<MatchPairItem> _rightItems;
  final Set<String> _matchedIds = {};
  String? _selectedLeftId;
  String? _selectedRightId;
  String? _mismatchLeftId;
  String? _mismatchRightId;
  int _wrongAttempts = 0;

  @override
  void initState() {
    super.initState();
    final seed = widget.screen.screenId.hashCode;
    _leftItems = List<MatchPairItem>.from(widget.screen.pairs)
      ..shuffle(math.Random(seed));
    _rightItems = List<MatchPairItem>.from(widget.screen.pairs)
      ..shuffle(math.Random(seed ^ 0x5A5A));
  }

  void _selectLeft(MatchPairItem item) {
    if (widget.locked || _matchedIds.contains(item.id)) return;
    widget.onSpeakText(item.japanese);
    setState(() {
      _mismatchLeftId = null;
      _mismatchRightId = null;
      _selectedLeftId = item.id;
    });
    _tryMatch();
  }

  void _selectRight(MatchPairItem item) {
    if (widget.locked || _matchedIds.contains(item.id)) return;
    setState(() {
      _mismatchLeftId = null;
      _mismatchRightId = null;
      _selectedRightId = item.id;
    });
    _tryMatch();
  }

  void _tryMatch() {
    final left = _selectedLeftId;
    final right = _selectedRightId;
    if (left == null || right == null) return;

    if (left == right) {
      setState(() {
        _matchedIds.add(left);
        _selectedLeftId = null;
        _selectedRightId = null;
      });
      if (_matchedIds.length == widget.screen.pairs.length) {
        widget.onAllMatched(_wrongAttempts);
      }
    } else {
      setState(() {
        _wrongAttempts++;
        _mismatchLeftId = left;
        _mismatchRightId = right;
        _selectedLeftId = null;
        _selectedRightId = null;
      });
    }
  }

  @override
  Widget build(BuildContext context) {
    return ListView(
      padding: const EdgeInsets.all(20),
      children: [
        const Text(
          'MATCH PAIRS',
          style: TextStyle(
            fontFamily: 'monospace',
            fontSize: 11,
            fontWeight: FontWeight.w700,
            letterSpacing: 0.9,
            color: PlatypusTheme.brandTeal,
          ),
        ),
        const SizedBox(height: 10),
        Text(
          widget.screen.prompt ?? 'Tap matching pairs',
          style: const TextStyle(
            fontSize: 18,
            fontWeight: FontWeight.w800,
            color: PlatypusTheme.textPrimary,
          ),
        ),
        const SizedBox(height: 18),
        Row(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Expanded(
              child: Column(
                children: [
                  for (final item in _leftItems)
                    Padding(
                      padding: const EdgeInsets.only(bottom: 10),
                      child: _PairCard(
                        primary: item.japanese,
                        secondary:
                            widget.showSubtext && item.romaji.isNotEmpty
                                ? item.romaji
                                : null,
                        textDirection: widget.adapter.textDirection,
                        matched: _matchedIds.contains(item.id),
                        selected: _selectedLeftId == item.id,
                        mismatch: _mismatchLeftId == item.id,
                        onTap: () => _selectLeft(item),
                      ),
                    ),
                ],
              ),
            ),
            const SizedBox(width: 12),
            Expanded(
              child: Column(
                children: [
                  for (final item in _rightItems)
                    Padding(
                      padding: const EdgeInsets.only(bottom: 10),
                      child: _PairCard(
                        primary: item.english,
                        matched: _matchedIds.contains(item.id),
                        selected: _selectedRightId == item.id,
                        mismatch: _mismatchRightId == item.id,
                        onTap: () => _selectRight(item),
                      ),
                    ),
                ],
              ),
            ),
          ],
        ),
      ],
    );
  }
}

class _PairCard extends StatelessWidget {
  const _PairCard({
    required this.primary,
    this.secondary,
    this.textDirection = TextDirection.ltr,
    required this.matched,
    required this.selected,
    required this.mismatch,
    required this.onTap,
  });

  final String primary;
  final String? secondary;
  final TextDirection textDirection;
  final bool matched;
  final bool selected;
  final bool mismatch;
  final VoidCallback onTap;

  @override
  Widget build(BuildContext context) {
    final bg = matched
        ? PlatypusTheme.successBg
        : mismatch
            ? PlatypusTheme.errorBg
            : selected
                ? PlatypusTheme.brandTealSoft
                : PlatypusTheme.surfaceElevated;
    final border = matched
        ? PlatypusTheme.successSage
        : mismatch
            ? PlatypusTheme.errorBrick
            : selected
                ? PlatypusTheme.brandTeal
                : PlatypusTheme.borderCrisp;

    return Opacity(
      opacity: matched ? 0.55 : 1.0,
      child: TactileCard(
        padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 14),
        color: bg,
        borderColor: border,
        onTap: matched ? null : onTap,
        child: Column(
          children: [
            Text(
              primary,
              textAlign: TextAlign.center,
              textDirection: textDirection,
              style: const TextStyle(
                fontSize: 14,
                fontWeight: FontWeight.w700,
                color: PlatypusTheme.textPrimary,
              ),
            ),
            if (secondary != null) ...[
              const SizedBox(height: 3),
              Text(
                secondary!,
                textAlign: TextAlign.center,
                style: const TextStyle(
                  fontFamily: 'monospace',
                  fontSize: 11,
                  color: PlatypusTheme.textSecondary,
                ),
              ),
            ],
          ],
        ),
      ),
    );
  }
}

class _ConversationalTurnView extends StatefulWidget {
  const _ConversationalTurnView({
    required this.screen,
    required this.adapter,
    required this.locked,
    required this.selectedOption,
    required this.onOptionSelected,
    required this.onSpeakPartner,
  });

  final ScreenItem screen;
  final LanguageAdapter adapter;
  final bool locked;
  final String? selectedOption;
  final ValueChanged<String> onOptionSelected;
  final void Function(String text, {bool slow}) onSpeakPartner;

  @override
  State<_ConversationalTurnView> createState() =>
      _ConversationalTurnViewState();
}

class _ConversationalTurnViewState extends State<_ConversationalTurnView> {
  bool _showTranslation = false;

  @override
  Widget build(BuildContext context) {
    final dialogue = widget.screen.conversationalDialogue;
    final partnerSpeech = widget.adapter.ttsSpeechText(widget.screen);

    return ListView(
      padding: const EdgeInsets.all(20),
      children: [
        Row(
          children: [
            const Text(
              'CONVERSATION TURN',
              style: TextStyle(
                fontFamily: 'monospace',
                fontSize: 11,
                fontWeight: FontWeight.w700,
                letterSpacing: 0.9,
                color: PlatypusTheme.brandTeal,
              ),
            ),
            const Spacer(),
            if (dialogue != null && dialogue.scenario.isNotEmpty)
              Text(
                dialogue.scenario,
                style: const TextStyle(
                  fontSize: 12,
                  color: PlatypusTheme.textSecondary,
                ),
              ),
          ],
        ),
        const SizedBox(height: 12),
        if (dialogue != null)
          TactileCard(
            padding: const EdgeInsets.all(18),
            color: PlatypusTheme.surfaceCard,
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Row(
                  children: [
                    Container(
                      padding: const EdgeInsets.symmetric(
                        horizontal: 8,
                        vertical: 3,
                      ),
                      decoration: BoxDecoration(
                        color: PlatypusTheme.brandTealSoft,
                        borderRadius: BorderRadius.circular(8),
                        border: Border.all(color: PlatypusTheme.brandTeal),
                      ),
                      child: Text(
                        dialogue.partnerName,
                        style: const TextStyle(
                          fontSize: 11,
                          fontWeight: FontWeight.w700,
                          color: PlatypusTheme.textPrimary,
                        ),
                      ),
                    ),
                    const Spacer(),
                    _SmallAudioPill(
                      icon: Icons.volume_up_rounded,
                      label: 'Replay',
                      onTap: () =>
                          widget.onSpeakPartner(partnerSpeech, slow: false),
                    ),
                  ],
                ),
                const SizedBox(height: 12),
                Text(
                  dialogue.partnerSpeechKanji.isNotEmpty
                      ? dialogue.partnerSpeechKanji
                      : dialogue.partnerSpeechSurface,
                  textDirection: widget.adapter.textDirection,
                  style: const TextStyle(
                    fontSize: 20,
                    fontWeight: FontWeight.w800,
                    color: PlatypusTheme.textPrimary,
                  ),
                ),
                const SizedBox(height: 10),
                InkWell(
                  onTap: () =>
                      setState(() => _showTranslation = !_showTranslation),
                  child: Text(
                    _showTranslation
                        ? dialogue.partnerTranslation
                        : 'Tap to reveal translation',
                    style: TextStyle(
                      fontSize: 13,
                      color: _showTranslation
                          ? PlatypusTheme.textSecondary
                          : PlatypusTheme.brandTeal,
                      fontWeight: _showTranslation
                          ? FontWeight.w500
                          : FontWeight.w700,
                    ),
                  ),
                ),
              ],
            ),
          ),
        const SizedBox(height: 16),
        Text(
          dialogue?.userRolePrompt ?? widget.screen.prompt ?? '',
          style: const TextStyle(
            fontSize: 16,
            fontWeight: FontWeight.w800,
            color: PlatypusTheme.textPrimary,
          ),
        ),
        const SizedBox(height: 12),
        for (final option in widget.screen.options)
          Padding(
            padding: const EdgeInsets.only(bottom: 10),
            child: TactileCard(
              padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 15),
              color: widget.selectedOption == option
                  ? PlatypusTheme.brandTealSoft
                  : PlatypusTheme.surfaceElevated,
              borderColor: widget.selectedOption == option
                  ? PlatypusTheme.brandTeal
                  : PlatypusTheme.borderCrisp,
              onTap: widget.locked ? null : () => widget.onOptionSelected(option),
              child: Text(
                option,
                textDirection: widget.adapter.textDirection,
                style: const TextStyle(
                  fontSize: 15,
                  fontWeight: FontWeight.w700,
                  color: PlatypusTheme.textPrimary,
                ),
              ),
            ),
          ),
      ],
    );
  }
}
