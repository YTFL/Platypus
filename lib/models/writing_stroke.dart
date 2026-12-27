/// Schema models and local mastery state for modular multi-script writing practice.
class WritingExampleWord {
  const WritingExampleWord({
    required this.word,
    required this.romaji,
    required this.english,
  });

  factory WritingExampleWord.fromJson(Map<String, dynamic> json) {
    return WritingExampleWord(
      word: json['word'] as String? ?? '',
      romaji: json['romaji'] as String? ?? '',
      english: json['english'] as String? ?? '',
    );
  }

  final String word;
  final String romaji;
  final String english;

  Map<String, dynamic> toJson() => {
        'word': word,
        'romaji': romaji,
        'english': english,
      };
}

class WritingScriptSection {
  const WritingScriptSection({
    required this.scriptId,
    required this.title,
    required this.layout,
    this.file,
  });

  factory WritingScriptSection.fromJson(Map<String, dynamic> json) {
    return WritingScriptSection(
      scriptId: json['script_id'] as String,
      title: json['title'] as String? ?? json['script_id'] as String,
      layout: json['layout'] as String? ?? 'grid',
      file: json['file'] as String?,
    );
  }

  final String scriptId;
  final String title;
  final String layout;
  final String? file;

  Map<String, dynamic> toJson() => {
        'script_id': scriptId,
        'title': title,
        'layout': layout,
        if (file != null) 'file': file,
      };
}

class WritingCharacter {
  const WritingCharacter({
    required this.char,
    required this.script,
    required this.romaji,
    required this.kana,
    required this.strokes,
    this.formGroup = 'basic',
    this.meaning = '',
    this.pronunciationHint = '',
    this.exampleWords = const [],
    this.row,
    this.col,
  });

  factory WritingCharacter.fromJson(Map<String, dynamic> json) {
    final rawStrokes = json['strokes'] as List<dynamic>? ?? const [];
    final rawExamples = json['example_words'] as List<dynamic>? ?? const [];
    return WritingCharacter(
      char: json['char'] as String,
      script: json['script'] as String? ?? 'kanji',
      romaji: json['romaji'] as String? ?? '',
      kana: json['kana'] as String? ?? json['char'] as String,
      formGroup: json['form_group'] as String? ?? 'basic',
      meaning: json['meaning'] as String? ?? '',
      pronunciationHint: json['pronunciation_hint'] as String? ?? '',
      exampleWords: rawExamples
          .whereType<Map<String, dynamic>>()
          .map(WritingExampleWord.fromJson)
          .toList(growable: false),
      row: json['row'] as String?,
      col: (json['col'] as num?)?.toInt(),
      strokes: rawStrokes.whereType<String>().toList(growable: false),
    );
  }

  final String char;
  final String script;
  final String romaji;
  final String kana;

  /// Group inside a script tab (e.g. `basic`, `dakuten`, `yoon`, `kanji`).
  final String formGroup;
  final String meaning;

  /// English sound cue (e.g. `Like "a" in "father"`).
  final String pronunciationHint;

  /// Sample words containing this character with reading & translation.
  final List<WritingExampleWord> exampleWords;
  final String? row;
  final int? col;
  final List<String> strokes;

  int get strokeCount => strokes.length;

  /// Compact English reading/meaning label used in recognition quizzes.
  String get displayReading =>
      meaning.isNotEmpty ? '$romaji ($meaning)' : romaji;

  Map<String, dynamic> toJson() => {
        'char': char,
        'script': script,
        'romaji': romaji,
        'kana': kana,
        'form_group': formGroup,
        if (meaning.isNotEmpty) 'meaning': meaning,
        if (pronunciationHint.isNotEmpty)
          'pronunciation_hint': pronunciationHint,
        if (exampleWords.isNotEmpty)
          'example_words': exampleWords.map((e) => e.toJson()).toList(),
        if (row != null) 'row': row,
        if (col != null) 'col': col,
        'strokes': strokes,
      };
}

class WritingPack {
  const WritingPack({
    required this.schemaVersion,
    required this.courseId,
    required this.viewBox,
    required this.scripts,
    required this.characters,
    this.attribution,
  });

  factory WritingPack.fromJson(Map<String, dynamic> json) {
    final rawScripts = json['scripts'] as List<dynamic>? ?? const [];
    final rawChars = json['characters'] as Map<String, dynamic>? ?? const {};
    final parsedChars = <String, WritingCharacter>{};
    for (final entry in rawChars.entries) {
      if (entry.value is Map<String, dynamic>) {
        parsedChars[entry.key] = WritingCharacter.fromJson(
          entry.value as Map<String, dynamic>,
        );
      }
    }
    return WritingPack(
      schemaVersion: json['schema_version'] as String? ?? '1.0.0',
      courseId: json['course_id'] as String? ?? '',
      viewBox: (json['view_box'] as num?)?.toDouble() ?? 109.0,
      attribution: json['attribution'] as String?,
      scripts: rawScripts
          .whereType<Map<String, dynamic>>()
          .map(WritingScriptSection.fromJson)
          .toList(growable: false),
      characters: parsedChars,
    );
  }

  /// Merges multiple per-script JSON packs into a single unified [WritingPack].
  factory WritingPack.merge(
    String courseId,
    List<WritingScriptSection> sections,
    List<WritingPack> parts,
  ) {
    final mergedChars = <String, WritingCharacter>{};
    final mergedScripts = <WritingScriptSection>[];
    final seenScriptIds = <String>{};

    for (final s in sections) {
      if (seenScriptIds.add(s.scriptId)) {
        mergedScripts.add(s);
      }
    }
    double viewBox = 109.0;
    String? attribution;
    for (final p in parts) {
      viewBox = p.viewBox;
      attribution ??= p.attribution;
      for (final s in p.scripts) {
        if (seenScriptIds.add(s.scriptId)) {
          mergedScripts.add(s);
        }
      }
      mergedChars.addAll(p.characters);
    }

    return WritingPack(
      schemaVersion: '1.1.0',
      courseId: courseId,
      viewBox: viewBox,
      attribution: attribution,
      scripts: mergedScripts,
      characters: mergedChars,
    );
  }

  final String schemaVersion;
  final String courseId;
  final double viewBox;
  final String? attribution;
  final List<WritingScriptSection> scripts;
  final Map<String, WritingCharacter> characters;

  List<WritingCharacter> charactersForScript(String scriptId) {
    return characters.values
        .where((c) => c.script == scriptId)
        .toList(growable: false);
  }
}

/// Dynamic per-character mastery state driven purely by **recognition accuracy**
/// and exercise completion — never penalized for stroke neatness.
class WritingProgress {
  const WritingProgress({
    required this.courseId,
    required this.char,
    this.practiceCount = 0,
    this.traceCompleted = false,
    this.recallCompleted = false,
    this.exercisesCompleted = 0,
    this.totalExercises = 15,
    this.recognitionCorrect = 0,
    this.recognitionTotal = 0,
    this.bestAccuracy = 0.0,
    this.lastPracticedEpoch,
  });

  factory WritingProgress.fromMap(Map<dynamic, dynamic> map) {
    return WritingProgress(
      courseId: map['course_id'] as String? ?? '',
      char: map['char'] as String? ?? '',
      practiceCount: (map['practice_count'] as num?)?.toInt() ?? 0,
      traceCompleted: map['trace_completed'] as bool? ?? false,
      recallCompleted: map['recall_completed'] as bool? ?? false,
      exercisesCompleted: (map['exercises_completed'] as num?)?.toInt() ?? 0,
      totalExercises: (map['total_exercises'] as num?)?.toInt() ?? 15,
      recognitionCorrect: (map['recognition_correct'] as num?)?.toInt() ?? 0,
      recognitionTotal: (map['recognition_total'] as num?)?.toInt() ?? 0,
      bestAccuracy: (map['best_accuracy'] as num?)?.toDouble() ?? 0.0,
      lastPracticedEpoch: (map['last_practiced_epoch'] as num?)?.toInt(),
    );
  }

  final String courseId;
  final String char;
  final int practiceCount;
  final bool traceCompleted;
  final bool recallCompleted;
  final int exercisesCompleted;
  final int totalExercises;
  final int recognitionCorrect;
  final int recognitionTotal;

  /// Best recognition accuracy achieved (0.0–1.0). Never includes writing neatness.
  final double bestAccuracy;
  final int? lastPracticedEpoch;

  /// Current recognition accuracy ratio (0.0–1.0).
  double get recognitionAccuracy => recognitionTotal > 0
      ? (recognitionCorrect / recognitionTotal).clamp(0.0, 1.0)
      : bestAccuracy.clamp(0.0, 1.0);

  /// Dynamic progress bar value reflecting exercise completion weighted by
  /// pure recognition accuracy (stroke neatness is never counted).
  double get completionRatio {
    if (recognitionTotal > 0 || exercisesCompleted > 0) {
      final denom = totalExercises > 0 ? totalExercises : 15;
      final doneFrac = (exercisesCompleted / denom).clamp(0.0, 1.0);
      final acc = recognitionTotal > 0 ? recognitionAccuracy : 1.0;
      return (doneFrac * acc).clamp(0.0, 1.0);
    }
    // Legacy compatibility for older records saved before 15-exercise studio.
    if (traceCompleted && recallCompleted) return 1.0;
    if (traceCompleted || recallCompleted) return 0.5;
    return 0.0;
  }

  bool get isMastered {
    if (recognitionTotal > 0 || exercisesCompleted > 0) {
      return exercisesCompleted >= totalExercises &&
          recognitionAccuracy >= 0.70;
    }
    return traceCompleted && recallCompleted;
  }

  Map<String, dynamic> toMap() => {
        'course_id': courseId,
        'char': char,
        'practice_count': practiceCount,
        'trace_completed': traceCompleted,
        'recall_completed': recallCompleted,
        'exercises_completed': exercisesCompleted,
        'total_exercises': totalExercises,
        'recognition_correct': recognitionCorrect,
        'recognition_total': recognitionTotal,
        'best_accuracy': bestAccuracy,
        'last_practiced_epoch': lastPracticedEpoch,
      };

  WritingProgress copyWith({
    int? practiceCount,
    bool? traceCompleted,
    bool? recallCompleted,
    int? exercisesCompleted,
    int? totalExercises,
    int? recognitionCorrect,
    int? recognitionTotal,
    double? bestAccuracy,
    int? lastPracticedEpoch,
  }) {
    return WritingProgress(
      courseId: courseId,
      char: char,
      practiceCount: practiceCount ?? this.practiceCount,
      traceCompleted: traceCompleted ?? this.traceCompleted,
      recallCompleted: recallCompleted ?? this.recallCompleted,
      exercisesCompleted: exercisesCompleted ?? this.exercisesCompleted,
      totalExercises: totalExercises ?? this.totalExercises,
      recognitionCorrect: recognitionCorrect ?? this.recognitionCorrect,
      recognitionTotal: recognitionTotal ?? this.recognitionTotal,
      bestAccuracy: bestAccuracy ?? this.bestAccuracy,
      lastPracticedEpoch: lastPracticedEpoch ?? this.lastPracticedEpoch,
    );
  }
}
