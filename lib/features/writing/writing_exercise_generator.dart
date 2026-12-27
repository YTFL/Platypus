import 'dart:math' as math;

import '../../models/writing_stroke.dart';

/// Polymorphic exercise kinds inside a 15-exercise character mastery lesson.
enum WritingExerciseKind {
  /// Intro card showing the glyph, English pronunciation cue, examples & stroke preview.
  intro,

  /// Multiple choice evaluating character/sound/cue/word recognition (counts toward accuracy).
  multipleChoice,

  /// Match 4 characters against their readings or meanings (counts toward accuracy).
  matchPairs,

  /// Guided stroke trace — completion only; neatness never affects recognition accuracy.
  traceWrite,

  /// Memory stroke recall — completion only; neatness never affects recognition accuracy.
  recallWrite,
}

class WritingMatchPair {
  const WritingMatchPair({
    required this.id,
    required this.left,
    required this.right,
    this.speakText,
  });

  final String id;
  final String left;
  final String right;
  final String? speakText;
}

class WritingExerciseItem {
  const WritingExerciseItem({
    required this.id,
    required this.kind,
    required this.character,
    required this.title,
    required this.prompt,
    this.countsTowardRecognition = false,
    this.autoPlayAudio = false,
    this.hideGlyph = false,
    this.displayHero,
    this.subLabel,
    this.speakText,
    this.options = const [],
    this.correctAnswer,
    this.pairs = const [],
  });

  final String id;
  final WritingExerciseKind kind;
  final WritingCharacter character;
  final String title;
  final String prompt;

  /// True for recognition drills (MCQ / Match Pairs); ALWAYS false for writing & intro.
  final bool countsTowardRecognition;
  final bool autoPlayAudio;
  final bool hideGlyph;
  final String? displayHero;
  final String? subLabel;
  final String? speakText;
  final List<String> options;
  final String? correctAnswer;
  final List<WritingMatchPair> pairs;
}

/// Builds a rich, varied 15-exercise lesson for any character in any language pack
/// (or a concise mixed recognition + recall deck for multi-character Overall Review).
abstract final class WritingExerciseGenerator {
  static const int exercisesPerCharacter = 15;

  static List<WritingExerciseItem> buildCharacterLesson({
    required WritingCharacter target,
    required List<WritingCharacter> pool,
    math.Random? random,
  }) {
    final rng = random ?? math.Random();
    final sameScript = pool
        .where((c) => c.script == target.script && c.char != target.char)
        .toList(growable: false);
    final candidates = sameScript.length >= 3
        ? sameScript
        : pool.where((c) => c.char != target.char).toList(growable: false);

    List<WritingCharacter> pickDistractors(int count, {bool preferRow = false}) {
      final list = List<WritingCharacter>.from(candidates);
      if (preferRow && target.row != null) {
        final sameRow = list.where((c) => c.row == target.row).toList()
          ..shuffle(rng);
        final others = list.where((c) => c.row != target.row).toList()
          ..shuffle(rng);
        return [...sameRow, ...others].take(count).toList(growable: false);
      }
      list.shuffle(rng);
      return list.take(count).toList(growable: false);
    }

    List<String> shuffledOptions(String correct, Iterable<String> wrong) {
      final set = <String>{correct};
      for (final w in wrong) {
        if (w.isNotEmpty && w != correct) set.add(w);
        if (set.length >= 4) break;
      }
      final list = set.toList()..shuffle(rng);
      return list;
    }

    String cueOf(WritingCharacter c) {
      if (c.pronunciationHint.isNotEmpty) return c.pronunciationHint;
      return 'Sound "${c.romaji}"';
    }

    final ex1 = target.exampleWords.isNotEmpty
        ? target.exampleWords.first
        : WritingExampleWord(
            word: target.char,
            romaji: target.romaji,
            english: target.meaning.isNotEmpty ? target.meaning : target.romaji,
          );
    final ex2 = target.exampleWords.length > 1
        ? target.exampleWords[1]
        : ex1;

    final d1 = pickDistractors(3, preferRow: true);
    final d2 = pickDistractors(3);
    final d3 = pickDistractors(3, preferRow: true);
    final d4 = pickDistractors(3);
    final d5 = pickDistractors(3, preferRow: true);
    final d6 = pickDistractors(3);
    final d7 = pickDistractors(3);

    final speakTarget = target.kana.isNotEmpty ? target.kana : target.char;
    final cueText = cueOf(target);

    // For kanji with meaning, mix meaning and reading recognition!
    final readingLabel = target.meaning.isNotEmpty
        ? '${target.romaji} — ${target.meaning}'
        : target.romaji;
    String labelFor(WritingCharacter c) =>
        c.meaning.isNotEmpty ? '${c.romaji} — ${c.meaning}' : c.romaji;

    // Distractor words for word-spot exercise
    final wrongWordOpts = d2
        .map((c) => c.exampleWords.isNotEmpty
            ? c.exampleWords.first.word
            : c.char)
        .where((w) => !w.contains(target.char))
        .toList();
    if (wrongWordOpts.length < 3) {
      for (final c in d4) {
        if (!c.char.contains(target.char) && !wrongWordOpts.contains(c.char)) {
          wrongWordOpts.add(c.char);
        }
        if (wrongWordOpts.length >= 3) break;
      }
    }

    // Wrong word readings for example word quiz
    final wrongExReadings = d3
        .map((c) => c.exampleWords.isNotEmpty
            ? '${c.exampleWords.first.romaji} (${c.exampleWords.first.english})'
            : labelFor(c))
        .toList();

    return [
      // 1. Meet the character + English pronunciation examples + sample words
      WritingExerciseItem(
        id: 'wx_${target.char}_01_intro',
        kind: WritingExerciseKind.intro,
        character: target,
        title: 'Meet ${target.char}',
        prompt: 'Look at the character, listen to its sound, and notice the English pronunciation cue.',
        speakText: speakTarget,
        autoPlayAudio: true,
      ),

      // 2. Listen to audio only -> pick matching character
      WritingExerciseItem(
        id: 'wx_${target.char}_02_hear_char',
        kind: WritingExerciseKind.multipleChoice,
        character: target,
        title: 'Listen & Spot',
        prompt: 'Tap Listen and pick the character you hear:',
        countsTowardRecognition: true,
        autoPlayAudio: true,
        hideGlyph: true,
        speakText: speakTarget,
        options: shuffledOptions(target.char, d1.map((c) => c.char)),
        correctAnswer: target.char,
      ),

      // 3. See character -> pick romaji/reading
      WritingExerciseItem(
        id: 'wx_${target.char}_03_char_sound',
        kind: WritingExerciseKind.multipleChoice,
        character: target,
        title: 'Read the Character',
        prompt: 'What is the reading of this character?',
        countsTowardRecognition: true,
        displayHero: target.char,
        speakText: speakTarget,
        options: shuffledOptions(readingLabel, d2.map(labelFor)),
        correctAnswer: readingLabel,
      ),

      // 4. English pronunciation cue -> pick character
      WritingExerciseItem(
        id: 'wx_${target.char}_04_cue_char',
        kind: WritingExerciseKind.multipleChoice,
        character: target,
        title: 'Sound Clue Match',
        prompt: 'Which character matches this English sound clue?',
        countsTowardRecognition: true,
        displayHero: cueText,
        options: shuffledOptions(target.char, d3.map((c) => c.char)),
        correctAnswer: target.char,
      ),

      // 5. Guided trace (completion only — neatness NOT counted!)
      WritingExerciseItem(
        id: 'wx_${target.char}_05_trace',
        kind: WritingExerciseKind.traceWrite,
        character: target,
        title: 'Guided Trace',
        prompt: 'Follow the numbered dots to get a feel for the shape (neatness is not graded).',
        speakText: speakTarget,
      ),

      // 6. Spot target character inside an example word
      WritingExerciseItem(
        id: 'wx_${target.char}_06_word_spot',
        kind: WritingExerciseKind.multipleChoice,
        character: target,
        title: 'Spot It in a Word',
        prompt: 'Which word contains ${target.char}?',
        countsTowardRecognition: true,
        subLabel: 'Look carefully for ${target.char} (${target.romaji})',
        speakText: ex1.word,
        options: shuffledOptions(ex1.word, wrongWordOpts),
        correctAnswer: ex1.word,
      ),

      // 7. Match pairs (char -> reading)
      WritingExerciseItem(
        id: 'wx_${target.char}_07_match',
        kind: WritingExerciseKind.matchPairs,
        character: target,
        title: 'Quick Match',
        prompt: 'Match each character with its reading:',
        countsTowardRecognition: true,
        pairs: [
          WritingMatchPair(
            id: 'p0',
            left: target.char,
            right: target.romaji,
            speakText: speakTarget,
          ),
          for (var i = 0; i < d4.length; i++)
            WritingMatchPair(
              id: 'p${i + 1}',
              left: d4[i].char,
              right: d4[i].romaji,
              speakText: d4[i].kana.isNotEmpty ? d4[i].kana : d4[i].char,
            ),
        ],
      ),

      // 8. Audio -> reading
      WritingExerciseItem(
        id: 'wx_${target.char}_08_audio_reading',
        kind: WritingExerciseKind.multipleChoice,
        character: target,
        title: 'Hear & Read',
        prompt: 'Listen carefully and choose the matching reading:',
        countsTowardRecognition: true,
        autoPlayAudio: true,
        hideGlyph: true,
        speakText: speakTarget,
        options: shuffledOptions(target.romaji, d5.map((c) => c.romaji)),
        correctAnswer: target.romaji,
      ),

      // 9. Character -> English pronunciation cue
      WritingExerciseItem(
        id: 'wx_${target.char}_09_char_cue',
        kind: WritingExerciseKind.multipleChoice,
        character: target,
        title: 'English Sound Cue',
        prompt: 'Which English sound clue best matches this character?',
        countsTowardRecognition: true,
        displayHero: target.char,
        speakText: speakTarget,
        options: shuffledOptions(cueText, d6.map(cueOf)),
        correctAnswer: cueText,
      ),

      // 10. Confusable same-row discrimination
      WritingExerciseItem(
        id: 'wx_${target.char}_10_discriminate',
        kind: WritingExerciseKind.multipleChoice,
        character: target,
        title: 'Tricky Look-Alikes',
        prompt: 'Pick the exact character for "${target.romaji}":',
        countsTowardRecognition: true,
        displayHero: target.romaji,
        speakText: speakTarget,
        options: shuffledOptions(target.char, d5.map((c) => c.char)),
        correctAnswer: target.char,
      ),

      // 11. Read the example word containing target
      WritingExerciseItem(
        id: 'wx_${target.char}_11_word_read',
        kind: WritingExerciseKind.multipleChoice,
        character: target,
        title: 'Read in Context',
        prompt: 'What does this word mean / how is it read?',
        countsTowardRecognition: true,
        displayHero: ex2.word,
        speakText: ex2.word,
        options: shuffledOptions(
          '${ex2.romaji} (${ex2.english})',
          wrongExReadings,
        ),
        correctAnswer: '${ex2.romaji} (${ex2.english})',
      ),

      // 12. Match pairs (reading/meaning -> character)
      WritingExerciseItem(
        id: 'wx_${target.char}_12_match_rev',
        kind: WritingExerciseKind.matchPairs,
        character: target,
        title: 'Match Sound to Symbol',
        prompt: 'Pair each reading with its character:',
        countsTowardRecognition: true,
        pairs: [
          WritingMatchPair(
            id: 'r0',
            left: labelFor(target),
            right: target.char,
            speakText: speakTarget,
          ),
          for (var i = 0; i < d7.length; i++)
            WritingMatchPair(
              id: 'r${i + 1}',
              left: labelFor(d7[i]),
              right: d7[i].char,
              speakText: d7[i].kana.isNotEmpty ? d7[i].kana : d7[i].char,
            ),
        ],
      ),

      // 13. Fast visual recognition check
      WritingExerciseItem(
        id: 'wx_${target.char}_13_fast_check',
        kind: WritingExerciseKind.multipleChoice,
        character: target,
        title: 'Recognition Check',
        prompt: 'Identify this character without hints:',
        countsTowardRecognition: true,
        displayHero: target.char,
        options: shuffledOptions(readingLabel, d1.map(labelFor)),
        correctAnswer: readingLabel,
      ),

      // 14. Final audio discrimination check
      WritingExerciseItem(
        id: 'wx_${target.char}_14_final_ear',
        kind: WritingExerciseKind.multipleChoice,
        character: target,
        title: 'Final Ear Check',
        prompt: 'One last listening check — which character matches?',
        countsTowardRecognition: true,
        autoPlayAudio: true,
        hideGlyph: true,
        speakText: speakTarget,
        options: shuffledOptions(target.char, d6.map((c) => c.char)),
        correctAnswer: target.char,
      ),

      // 15. Write from memory (completion only — neatness NOT counted!)
      WritingExerciseItem(
        id: 'wx_${target.char}_15_recall',
        kind: WritingExerciseKind.recallWrite,
        character: target,
        title: 'Write from Memory',
        prompt: 'Write "${target.romaji}" from memory (use Hint if you need a quick peek; neatness is not graded).',
        speakText: speakTarget,
      ),
    ];
  }

  /// Concise multi-character review deck for Overall Review sessions.
  static List<WritingExerciseItem> buildReviewDeck({
    required List<WritingCharacter> targets,
    required List<WritingCharacter> pool,
    math.Random? random,
  }) {
    final rng = random ?? math.Random();
    final items = <WritingExerciseItem>[];
    for (final target in targets) {
      final full = buildCharacterLesson(target: target, pool: pool, random: rng);
      // Pick 1 ear check, 1 recognition check, and 1 memory recall write per char
      items.add(full[1]);
      items.add(full[2]);
      items.add(full[14]);
    }
    return items;
  }
}
