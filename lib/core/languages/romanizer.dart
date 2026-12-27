import '../../models/course_node.dart';

/// A single display unit paired with its optional per-character/unit subtext.
class RubySegment {
  const RubySegment(this.text, [this.ruby]);

  final String text;
  final String? ruby;
}

/// Declarative context-sensitive transliteration rule loaded from `romanizer.json`.
///
/// Example (Japanese topic particle は -> `wa`, while はい/はん/はじ/はち stay `ha`):
/// ```json
/// {
///   "match": "は",
///   "output": "wa",
///   "fallback": "ha",
///   "when_not_standalone_and_prefix_in": ["はい", "はん", "はじ", "はち"],
///   "when_not_substring_at_index_in": ["はん"]
/// }
/// ```
class RomanizerContextRule {
  const RomanizerContextRule({
    required this.match,
    required this.output,
    required this.fallback,
    this.whenNotStandaloneAndPrefixIn = const [],
    this.whenNotSubstringAtIndexIn = const [],
  });

  factory RomanizerContextRule.fromJson(Map<String, dynamic> json) {
    return RomanizerContextRule(
      match: json['match'] as String? ?? '',
      output: json['output'] as String? ?? '',
      fallback: json['fallback'] as String? ?? '',
      whenNotStandaloneAndPrefixIn:
          (json['when_not_standalone_and_prefix_in'] as List<dynamic>? ??
                  const [])
              .cast<String>(),
      whenNotSubstringAtIndexIn:
          (json['when_not_substring_at_index_in'] as List<dynamic>? ?? const [])
              .cast<String>(),
    );
  }

  final String match;
  final String output;
  final String fallback;
  final List<String> whenNotStandaloneAndPrefixIn;
  final List<String> whenNotSubstringAtIndexIn;

  String resolve(String fullText, int index) {
    final isStandalone = fullText == match;
    if (isStandalone) return output;

    if (index == 0) {
      for (final prefix in whenNotStandaloneAndPrefixIn) {
        if (fullText.startsWith(prefix)) return fallback;
      }
    }
    if (index > 0) {
      for (final sub in whenNotSubstringAtIndexIn) {
        if (fullText.startsWith(sub, index)) return fallback;
      }
    }
    return output;
  }
}

/// Reusable, pack-driven transliteration & ruby segmentation engine.
///
/// Any language course pack can ship an optional `romanizer.json` referenced by
/// `course.json -> latin_subtext_config.romanizer_file` (e.g. Japanese Romaji,
/// Chinese Pinyin, Korean RR, Hindi IAST, Telugu/Kannada/Tamil ISO-15919, etc.)
/// without bundling any language-specific lookup tables in the app binary.
class Romanizer {
  Romanizer({
    this.schemaVersion = '1.0.0',
    this.courseId = '',
    this.standard = '',
    Map<String, String> multiCharMap = const {},
    this.charMap = const {},
    Map<String, String> wordOverrides = const {},
    this.geminateChars = const {},
    this.geminateConsonantMap = const {},
    this.prolongedMarks = const {},
    List<RomanizerContextRule> contextRules = const [],
    this.preserveBrackets = true,
  })  : _multiCharMap = multiCharMap,
        _wordOverrides = wordOverrides,
        _contextRulesByMatch = {
          for (final rule in contextRules)
            if (rule.match.isNotEmpty) rule.match: rule,
        },
        _sortedMultiKeys = multiCharMap.keys.toList()
          ..sort((a, b) => b.length.compareTo(a.length)),
        _sortedWordKeys = wordOverrides.keys.toList()
          ..sort((a, b) => b.length.compareTo(a.length));

  factory Romanizer.fromJson(Map<String, dynamic> json) {
    Map<String, String> strMap(String key) {
      final raw = json[key] as Map<String, dynamic>? ?? const {};
      return raw.map((k, v) => MapEntry(k, v.toString()));
    }

    final rawRules = json['context_rules'] as List<dynamic>? ?? const [];
    final rawGem = json['geminate_chars'] as List<dynamic>? ?? const [];
    return Romanizer(
      schemaVersion: json['schema_version'] as String? ?? '1.0.0',
      courseId: json['course_id'] as String? ?? '',
      standard: json['standard'] as String? ?? '',
      multiCharMap: strMap('multi_char_map'),
      charMap: strMap('char_map'),
      wordOverrides: strMap('word_overrides'),
      geminateChars: rawGem.cast<String>().toSet(),
      geminateConsonantMap: strMap('geminate_consonant_map'),
      prolongedMarks: strMap('prolonged_marks'),
      contextRules: rawRules
          .map((e) => RomanizerContextRule.fromJson(e as Map<String, dynamic>))
          .toList(growable: false),
      preserveBrackets: json['preserve_brackets'] as bool? ?? true,
    );
  }

  /// No-op romanizer used when a course pack does not ship a `romanizer.json`.
  static final Romanizer empty = Romanizer();

  final String schemaVersion;
  final String courseId;
  final String standard;
  final Map<String, String> _multiCharMap;
  final Map<String, String> charMap;
  final Map<String, String> _wordOverrides;
  final Set<String> geminateChars;
  final Map<String, String> geminateConsonantMap;
  final Map<String, String> prolongedMarks;
  final Map<String, RomanizerContextRule> _contextRulesByMatch;
  final List<String> _sortedMultiKeys;
  final List<String> _sortedWordKeys;
  final bool preserveBrackets;

  bool get isEmpty =>
      _multiCharMap.isEmpty &&
      charMap.isEmpty &&
      _wordOverrides.isEmpty &&
      _contextRulesByMatch.isEmpty;

  /// Splits [text] into display units paired with their transliteration subtext.
  ///
  /// Dynamic vocabulary & script variants from [node] take priority over the
  /// pack's static `word_overrides` (longest match first).
  List<RubySegment> segmentForRuby(
    String text, {
    CourseNode? node,
  }) {
    final trimmed = text.trim();
    if (trimmed.isEmpty) return const [];
    if (isEmpty && node == null) return [RubySegment(trimmed)];

    final dynamicOverrides = _buildNodeOverrideMap(node);
    final segments = <RubySegment>[];
    var i = 0;

    while (i < trimmed.length) {
      // 1. Preserve blank placeholders like `[___]` or `[ ? ]` intact.
      if (preserveBrackets && trimmed[i] == '[') {
        final end = trimmed.indexOf(']', i);
        if (end != -1) {
          segments.add(RubySegment(trimmed.substring(i, end + 1)));
          i = end + 1;
          continue;
        }
      }

      // 2. Match longest dynamic node override (vocab kanji / compound words).
      final dynMatch = _longestMatch(trimmed, i, dynamicOverrides.keys);
      if (dynMatch != null) {
        segments.add(RubySegment(dynMatch, dynamicOverrides[dynMatch]));
        i += dynMatch.length;
        continue;
      }

      // 3. Match longest static pack word override (e.g. Kanji/Hanzi/idiom).
      final wordMatch = _longestMatch(trimmed, i, _sortedWordKeys);
      if (wordMatch != null) {
        segments.add(RubySegment(wordMatch, _wordOverrides[wordMatch]));
        i += wordMatch.length;
        continue;
      }

      final ch = trimmed[i];

      // 4. Geminate markers (e.g. Japanese っ/ッ doubling the next consonant).
      if (geminateChars.contains(ch) && i + 1 < trimmed.length) {
        final next = _peekTranslit(trimmed, i + 1);
        final first = (next != null && next.isNotEmpty) ? next[0] : '';
        final doubled = geminateConsonantMap[first] ?? first;
        segments.add(RubySegment(ch, doubled.isEmpty ? null : doubled));
        i++;
        continue;
      }

      // 5. Prolonged vowel / extension marks (e.g. Japanese ー).
      final prolonged = prolongedMarks[ch];
      if (prolonged != null) {
        segments.add(RubySegment(ch, prolonged));
        i++;
        continue;
      }

      // 6. Multi-character sequences (e.g. digraphs きゃ, Indic matras/conjuncts).
      final multiMatch = _longestMatch(trimmed, i, _sortedMultiKeys);
      if (multiMatch != null) {
        segments.add(RubySegment(multiMatch, _multiCharMap[multiMatch]));
        i += multiMatch.length;
        continue;
      }

      // 7. Context-sensitive single-character rules (e.g. は -> wa vs ha).
      final rule = _contextRulesByMatch[ch];
      if (rule != null) {
        segments.add(RubySegment(ch, rule.resolve(trimmed, i)));
        i++;
        continue;
      }

      // 8. Single-character fallback lookup.
      final mapped = charMap[ch];
      if (mapped != null) {
        segments.add(RubySegment(ch, mapped));
      } else {
        segments.add(RubySegment(ch));
      }
      i++;
    }

    return segments;
  }

  /// Resolves a flat transliteration string for an individual exercise option.
  String? optionToSubtext(
    String option, {
    required ScreenItem screen,
    required CourseNode node,
  }) {
    final trimmed = option.trim();
    if (trimmed.isEmpty) return null;
    if ((trimmed == screen.targetSentenceJa?.trim() ||
            trimmed == screen.targetSentenceKana?.trim()) &&
        (screen.targetSentenceRomaji?.trim().isNotEmpty ?? false)) {
      return screen.targetSentenceRomaji!.trim();
    }
    final segs = segmentForRuby(trimmed, node: node);
    final joined = segs
        .map((s) => s.ruby ?? s.text)
        .join(' ')
        .replaceAll(RegExp(r'\s+'), ' ')
        .trim();
    return joined.isEmpty ? null : joined;
  }

  Map<String, String> _buildNodeOverrideMap(CourseNode? node) {
    if (node == null) return const {};
    final entries = <MapEntry<String, String>>[
      for (final v in node.coreVocabulary)
        if (v.kanji != null && v.kanji!.isNotEmpty && v.romaji.isNotEmpty)
          MapEntry(v.kanji!, v.romaji),
      for (final kv in node.unlockedKanjiVariants) ...[
        for (final cw in kv.unlockedCompoundWords)
          if (cw.kanji.isNotEmpty && cw.romaji.isNotEmpty)
            MapEntry(cw.kanji, cw.romaji),
        if (kv.kanjiChar.isNotEmpty && kv.readingRomaji.isNotEmpty)
          MapEntry(kv.kanjiChar, kv.readingRomaji),
      ],
    ]..sort((a, b) => b.key.length.compareTo(a.key.length));

    final map = <String, String>{};
    for (final e in entries) {
      map.putIfAbsent(e.key, () => e.value);
    }
    return map;
  }

  String? _longestMatch(String input, int start, Iterable<String> sortedKeys) {
    for (final key in sortedKeys) {
      if (input.startsWith(key, start)) return key;
    }
    return null;
  }

  String? _peekTranslit(String input, int index) {
    final multiMatch = _longestMatch(input, index, _sortedMultiKeys);
    if (multiMatch != null) return _multiCharMap[multiMatch];
    final wordMatch = _longestMatch(input, index, _sortedWordKeys);
    if (wordMatch != null) return _wordOverrides[wordMatch];
    return charMap[input[index]];
  }
}
