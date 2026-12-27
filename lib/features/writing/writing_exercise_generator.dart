import 'dart:math' as math;

import '../../models/writing_stroke.dart';

/// Polymorphic exercise kinds inside a 15-exercise writing-first character lesson.
enum WritingExerciseKind {
  /// Intro card showing the glyph, English pronunciation cue, examples & stroke preview.
  intro,

  /// Focused character recognition check (counts toward recognition accuracy).
  multipleChoice,

  /// Match 4 characters against their readings/meanings (counts toward recognition accuracy).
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

/// Builds a writing-first 15-exercise lesson for any character in any language pack:
/// - 1 character intro (glyph, stroke preview, English pronunciation cue, example words)
/// - 5 focused recognition checks strictly limited to recognizing that character
/// - 9 hands-on writing exercises (4 guided traces + 5 write-from-memory recalls)
///
/// Stroke neatness is NEVER penalized — only the 5 recognition checks determine accuracy.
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

    final ex1 = target.exampleWords.isNotEmpty
        ? target.exampleWords.first
        : WritingExampleWord(
            word: target.char,
            romaji: target.romaji,
            english: target.meaning.isNotEmpty ? target.meaning : target.romaji,
          );

    final d1 = pickDistractors(3, preferRow: true);
    final d2 = pickDistractors(3);
    final d3 = pickDistractors(3);
    final d4 = pickDistractors(3);
    final d5 = pickDistractors(3, preferRow: true);

    final speakTarget = target.kana.isNotEmpty ? target.kana : target.char;

    final readingLabel = target.meaning.isNotEmpty
        ? '${target.romaji} — ${target.meaning}'
        : target.romaji;
    String labelFor(WritingCharacter c) =>
        c.meaning.isNotEmpty ? '${c.romaji} — ${c.meaning}' : c.romaji;

    // Distractor words for strictly spotting target character in a word
    final wrongWordOpts = d3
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

    return [
      // 1. Character Intro (glyph, sound cue, example words, stroke preview)
      WritingExerciseItem(
        id: 'wx_${target.char}_01_intro',
        kind: WritingExerciseKind.intro,
        character: target,
        title: 'Meet ${target.char}',
        prompt: 'Look at the character, listen to its sound, and notice the English pronunciation cue.',
        speakText: speakTarget,
        autoPlayAudio: true,
      ),

      // 2. Recognition #1 — Listen to target sound & spot the character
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

      // 3. Recognition #2 — Recognize reading of this character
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

      // 4. Writing #1 — Guided Trace 1/4
      WritingExerciseItem(
        id: 'wx_${target.char}_04_trace_1',
        kind: WritingExerciseKind.traceWrite,
        character: target,
        title: 'Guided Trace 1/4',
        prompt: 'Follow the numbered dots carefully to learn the stroke order.',
        speakText: speakTarget,
      ),

      // 5. Writing #2 — Guided Trace 2/4
      WritingExerciseItem(
        id: 'wx_${target.char}_05_trace_2',
        kind: WritingExerciseKind.traceWrite,
        character: target,
        title: 'Guided Trace 2/4',
        prompt: 'Trace again smoothly following the exact stroke direction.',
        speakText: speakTarget,
      ),

      // 6. Recognition #3 — Spot the character inside an example word
      WritingExerciseItem(
        id: 'wx_${target.char}_06_word_spot',
        kind: WritingExerciseKind.multipleChoice,
        character: target,
        title: 'Spot It in a Word',
        prompt: 'Which word contains ${target.char}?',
        countsTowardRecognition: true,
        subLabel: 'Find the character ${target.char}',
        speakText: ex1.word,
        options: shuffledOptions(ex1.word, wrongWordOpts),
        correctAnswer: ex1.word,
      ),

      // 7. Writing #3 — Guided Trace 3/4
      WritingExerciseItem(
        id: 'wx_${target.char}_07_trace_3',
        kind: WritingExerciseKind.traceWrite,
        character: target,
        title: 'Guided Trace 3/4',
        prompt: 'Keep your stroke rhythm steady from start to finish.',
        speakText: speakTarget,
      ),

      // 8. Recognition #4 — Match character with reading
      WritingExerciseItem(
        id: 'wx_${target.char}_08_match',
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

      // 9. Writing #4 — Guided Trace 4/4
      WritingExerciseItem(
        id: 'wx_${target.char}_09_trace_4',
        kind: WritingExerciseKind.traceWrite,
        character: target,
        title: 'Guided Trace 4/4',
        prompt: 'One last guided trace before writing from memory!',
        speakText: speakTarget,
      ),

      // 10. Recognition #5 — Discriminate target character from confusables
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

      // 11. Writing #5 — Write from Memory 1/5
      WritingExerciseItem(
        id: 'wx_${target.char}_11_recall_1',
        kind: WritingExerciseKind.recallWrite,
        character: target,
        title: 'Write from Memory 1/5',
        prompt: 'Write "${target.romaji}" without the guide (tap Hint if you need a peek).',
        speakText: speakTarget,
      ),

      // 12. Writing #6 — Write from Memory 2/5
      WritingExerciseItem(
        id: 'wx_${target.char}_12_recall_2',
        kind: WritingExerciseKind.recallWrite,
        character: target,
        title: 'Write from Memory 2/5',
        prompt: 'Write "${target.romaji}" again from memory.',
        speakText: speakTarget,
      ),

      // 13. Writing #7 — Write from Memory 3/5
      WritingExerciseItem(
        id: 'wx_${target.char}_13_recall_3',
        kind: WritingExerciseKind.recallWrite,
        character: target,
        title: 'Write from Memory 3/5',
        prompt: 'Focus on natural stroke order — neatness is not graded.',
        speakText: speakTarget,
      ),

      // 14. Writing #8 — Write from Memory 4/5
      WritingExerciseItem(
        id: 'wx_${target.char}_14_recall_4',
        kind: WritingExerciseKind.recallWrite,
        character: target,
        title: 'Write from Memory 4/5',
        prompt: 'Almost there — write "${target.romaji}" from memory.',
        speakText: speakTarget,
      ),

      // 15. Writing #9 — Final Write from Memory 5/5
      WritingExerciseItem(
        id: 'wx_${target.char}_15_recall_5',
        kind: WritingExerciseKind.recallWrite,
        character: target,
        title: 'Final Memory Write 5/5',
        prompt: 'Final pass! Write "${target.romaji}" cleanly from memory.',
        speakText: speakTarget,
      ),
    ];
  }

  /// Writing-focused review deck for Overall Review sessions:
  /// 1 ear recognition + 1 reading recognition + 2 memory writes per character.
  static List<WritingExerciseItem> buildReviewDeck({
    required List<WritingCharacter> targets,
    required List<WritingCharacter> pool,
    math.Random? random,
  }) {
    final rng = random ?? math.Random();
    final items = <WritingExerciseItem>[];
    for (final target in targets) {
      final full = buildCharacterLesson(target: target, pool: pool, random: rng);
      items.add(full[1]); // Listen & Spot
      items.add(full[2]); // Read the Character
      items.add(full[10]); // Write from Memory 1
      items.add(full[14]); // Write from Memory 5
    }
    return items;
  }
}
