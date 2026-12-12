import '../../models/course_node.dart';

/// A single display unit paired with its optional per-character/unit ruby subtext.
class RubySegment {
  const RubySegment(this.text, [this.ruby]);

  final String text;
  final String? ruby;
}

/// Deterministic Japanese kana/vocab to Hepburn ASCII romaji helper.
abstract final class JapaneseRomaji {
  static const Map<String, String> _digraphs = {
    'きゃ': 'kya', 'きゅ': 'kyu', 'きょ': 'kyo',
    'しゃ': 'sha', 'しゅ': 'shu', 'しょ': 'sho',
    'ちゃ': 'cha', 'ちゅ': 'chu', 'ちょ': 'cho',
    'にゃ': 'nya', 'にゅ': 'nyu', 'にょ': 'nyo',
    'ひゃ': 'hya', 'ひゅ': 'hyu', 'ひょ': 'hyo',
    'みゃ': 'mya', 'みゅ': 'myu', 'みょ': 'myo',
    'りゃ': 'rya', 'りゅ': 'ryu', 'りょ': 'ryo',
    'ぎゃ': 'gya', 'ぎゅ': 'gyu', 'ぎょ': 'gyo',
    'じゃ': 'ja', 'じゅ': 'ju', 'じょ': 'jo',
    'びゃ': 'bya', 'びゅ': 'byu', 'びょ': 'pyo',
    'ぴゃ': 'pya', 'ぴゅ': 'pyu', 'ぴょ': 'pyo',
    'キャ': 'kya', 'キュ': 'kyu', 'キョ': 'kyo',
    'シャ': 'sha', 'シュ': 'shu', 'ショ': 'sho',
    'チャ': 'cha', 'チュ': 'chu', 'チョ': 'cho',
    'ニャ': 'nya', 'ニュ': 'nyu', 'ニョ': 'nyo',
    'ヒャ': 'hya', 'ヒュ': 'hyu', 'ヒョ': 'hyo',
    'ミャ': 'mya', 'ミュ': 'myu', 'ミョ': 'myo',
    'リャ': 'rya', 'リュ': 'ryu', 'リョ': 'ryo',
    'ギャ': 'gya', 'ギュ': 'gyu', 'ギョ': 'gyo',
    'ジャ': 'ja', 'ジュ': 'ju', 'ジョ': 'jo',
    'ビャ': 'bya', 'ビュ': 'byu', 'ビョ': 'byo',
    'ピャ': 'pya', 'ピュ': 'pyu', 'ピョ': 'pyo',
    'ふぁ': 'fa', 'ふぃ': 'fi', 'ふぇ': 'fe', 'ふぉ': 'fo',
    'ファ': 'fa', 'フィ': 'fi', 'フェ': 'fe', 'フォ': 'fo',
    'てぃ': 'ti', 'でぃ': 'di', 'ティ': 'ti', 'ディ': 'di',
    'しぇ': 'she', 'ちぇ': 'che', 'じぇ': 'je',
    'シェ': 'she', 'チェ': 'che', 'ジェ': 'je',
  };

  static const Map<String, String> _monographs = {
    'あ': 'a', 'い': 'i', 'う': 'u', 'え': 'e', 'お': 'o',
    'か': 'ka', 'き': 'ki', 'く': 'ku', 'け': 'ke', 'こ': 'ko',
    'さ': 'sa', 'し': 'shi', 'す': 'su', 'せ': 'se', 'そ': 'so',
    'た': 'ta', 'ち': 'chi', 'つ': 'tsu', 'て': 'te', 'と': 'to',
    'な': 'na', 'に': 'ni', 'ぬ': 'nu', 'ね': 'ne', 'の': 'no',
    'は': 'ha', 'ひ': 'hi', 'ふ': 'fu', 'へ': 'he', 'ほ': 'ho',
    'ま': 'ma', 'み': 'mi', 'む': 'mu', 'め': 'me', 'も': 'mo',
    'や': 'ya', 'ゆ': 'yu', 'よ': 'yo',
    'ら': 'ra', 'り': 'ri', 'る': 'ru', 'れ': 're', 'ろ': 'ro',
    'わ': 'wa', 'を': 'o', 'ん': 'n',
    'が': 'ga', 'ぎ': 'gi', 'ぐ': 'gu', 'げ': 'ge', 'ご': 'go',
    'ざ': 'za', 'じ': 'ji', 'ず': 'zu', 'ぜ': 'ze', 'ぞ': 'zo',
    'だ': 'da', 'ぢ': 'ji', 'づ': 'zu', 'で': 'de', 'ど': 'do',
    'ば': 'ba', 'び': 'bi', 'ぶ': 'bu', 'べ': 'be', 'ぼ': 'bo',
    'ぱ': 'pa', 'ぴ': 'pi', 'ぷ': 'pu', 'ぺ': 'pe', 'ぽ': 'po',
    'ぁ': 'a', 'ぃ': 'i', 'ぅ': 'u', 'ぇ': 'e', 'ぉ': 'o',
    'ゃ': 'ya', 'ゅ': 'yu', 'ょ': 'yo',
    'ア': 'a', 'イ': 'i', 'ウ': 'u', 'エ': 'e', 'オ': 'o',
    'カ': 'ka', 'キ': 'ki', 'ク': 'ku', 'ケ': 'ke', 'コ': 'ko',
    'サ': 'sa', 'シ': 'shi', 'ス': 'su', 'セ': 'se', 'ソ': 'so',
    'タ': 'ta', 'チ': 'chi', 'ツ': 'tsu', 'テ': 'te', 'ト': 'to',
    'ナ': 'na', 'ニ': 'ni', 'ヌ': 'nu', 'ネ': 'ne', 'ノ': 'no',
    'ハ': 'ha', 'ヒ': 'hi', 'フ': 'fu', 'ヘ': 'he', 'ホ': 'ho',
    'マ': 'ma', 'ミ': 'mi', 'ム': 'mu', 'メ': 'me', 'モ': 'mo',
    'ヤ': 'ya', 'ユ': 'yu', 'ヨ': 'yo',
    'ラ': 'ra', 'リ': 'ri', 'ル': 'ru', 'レ': 're', 'ロ': 'ro',
    'ワ': 'wa', 'ヲ': 'o', 'ン': 'n',
    'ガ': 'ga', 'ギ': 'gi', 'グ': 'gu', 'ゲ': 'ge', 'ゴ': 'go',
    'ザ': 'za', 'ジ': 'ji', 'ズ': 'zu', 'ゼ': 'ze', 'ゾ': 'zo',
    'ダ': 'da', 'ヂ': 'ji', 'ヅ': 'zu', 'デ': 'de', 'ド': 'do',
    'バ': 'ba', 'ビ': 'bi', 'ブ': 'bu', 'ベ': 'be', 'ボ': 'bo',
    'パ': 'pa', 'ピ': 'pi', 'プ': 'pu', 'ペ': 'pe', 'ポ': 'po',
    'ァ': 'a', 'ィ': 'i', 'ゥ': 'u', 'ェ': 'e', 'ォ': 'o',
    'ャ': 'ya', 'ュ': 'yu', 'ョ': 'yo',
  };

  /// Splits [text] into individual character/mora segments with romaji below each unit.
  static List<RubySegment> segmentForRuby(
    String text, {
    CourseNode? node,
  }) {
    final trimmed = text.trim();
    if (trimmed.isEmpty) return const [];

    final kanjiMap = _buildKanjiRomajiMap(node);
    final segments = <RubySegment>[];
    var i = 0;

    while (i < trimmed.length) {
      // Preserve blank placeholders like `[___]` or `[ ? ]` intact.
      if (trimmed[i] == '[') {
        final end = trimmed.indexOf(']', i);
        if (end != -1) {
          segments.add(RubySegment(trimmed.substring(i, end + 1)));
          i = end + 1;
          continue;
        }
      }

      // Match longest known kanji compound from node vocabulary/variants.
      String? matchedKanji;
      for (final key in kanjiMap.keys) {
        if (trimmed.startsWith(key, i)) {
          matchedKanji = key;
          break;
        }
      }
      if (matchedKanji != null) {
        segments.add(RubySegment(matchedKanji, kanjiMap[matchedKanji]));
        i += matchedKanji.length;
        continue;
      }

      final ch = trimmed[i];

      // Small tsu doubles the following consonant.
      if ((ch == 'っ' || ch == 'ッ') && i + 1 < trimmed.length) {
        final next = _peekRomaji(trimmed, i + 1);
        final gem = (next != null && next.isNotEmpty)
            ? (next[0] == 'c' ? 't' : next[0])
            : '';
        segments.add(RubySegment(ch, gem.isEmpty ? null : gem));
        i++;
        continue;
      }

      // Long vowel mark repeats previous vowel.
      if (ch == 'ー') {
        segments.add(const RubySegment('ー', '-'));
        i++;
        continue;
      }

      // Check 2-char digraphs (きゃ, しゃ, ちゃ, etc.).
      if (i + 1 < trimmed.length) {
        final pair = trimmed.substring(i, i + 2);
        final di = _digraphs[pair];
        if (di != null) {
          segments.add(RubySegment(pair, di));
          i += 2;
          continue;
        }
      }

      // Handle は as topic particle `wa` vs `ha`.
      if (ch == 'は') {
        final isStandalone = trimmed == 'は';
        final startsHaWord = (i == 0 && !isStandalone) &&
            (trimmed.startsWith('はい') ||
                trimmed.startsWith('はん') ||
                trimmed.startsWith('はじ') ||
                trimmed.startsWith('はち'));
        final isPartOfHan = i > 0 && trimmed.startsWith('はん', i);
        final isParticleWa = isStandalone || (!startsHaWord && !isPartOfHan);
        segments.add(RubySegment(ch, isParticleWa ? 'wa' : 'ha'));
        i++;
        continue;
      }

      final mono = _monographs[ch];
      if (mono != null) {
        segments.add(RubySegment(ch, mono));
      } else {
        segments.add(RubySegment(ch));
      }
      i++;
    }

    return segments;
  }

  /// Resolves a flat romaji string (used by tests and fallback displays).
  static String? optionToRomaji(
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

  static const Map<String, String> _defaultKanjiMap = {
    'アメリカ人': 'amerikajin',
    '日本人': 'nihonjin',
    'この人': 'kono hito',
    '会社員': 'kaishain',
    '銀行員': 'ginkouin',
    '間違い': 'machigai',
    '学生': 'gakusei',
    '先生': 'sensei',
    '田中': 'tanaka',
    '日本': 'nihon',
    '時計': 'tokei',
    '大学': 'daigaku',
    '友達': 'tomodachi',
    '学校': 'gakkou',
    '午前': 'gozen',
    '午後': 'gogo',
    '休み': 'yasumi',
    '毎日': 'mainichi',
    '私': 'watashi',
    '僕': 'boku',
    '俺': 'ore',
    '車': 'kuruma',
    '誰': 'dare',
    '何': 'nani',
    '百': 'hyaku',
    '千': 'sen',
    '円': 'en',
    '今': 'ima',
    '半': 'han',
    '上': 'ue',
    '下': 'shita',
    '学': 'gaku',
    '生': 'sei',
    '先': 'sen',
    '日': 'ni',
    '本': 'hon',
    '人': 'jin',
    '田': 'ta',
    '中': 'naka',
    '時': 'ji',
    '計': 'kei',
    '方': 'kata',
    '大': 'dai',
    '友': 'tomo',
    '校': 'kou',
    '会': 'kai',
    '社': 'sha',
    '行': 'kou',
    '間': 'aida',
    '分': 'fun',
    '午': 'go',
    '前': 'mae',
    '後': 'ato',
    '休': 'yasumi',
    '毎': 'mai',
  };

  static Map<String, String> _buildKanjiRomajiMap(CourseNode? node) {
    final entries = <MapEntry<String, String>>[
      if (node != null) ...[
        for (final v in node.coreVocabulary)
          if (v.kanji != null && v.kanji!.isNotEmpty)
            MapEntry(v.kanji!, v.romaji),
        for (final kv in node.unlockedKanjiVariants) ...[
          for (final cw in kv.unlockedCompoundWords)
            if (cw.kanji.isNotEmpty) MapEntry(cw.kanji, cw.romaji),
          if (kv.kanjiChar.isNotEmpty && kv.readingRomaji.isNotEmpty)
            MapEntry(kv.kanjiChar, kv.readingRomaji),
        ],
      ],
      ..._defaultKanjiMap.entries,
    ]..sort((a, b) => b.key.length.compareTo(a.key.length));

    final map = <String, String>{};
    for (final e in entries) {
      map.putIfAbsent(e.key, () => e.value);
    }
    return map;
  }

  static String? _peekRomaji(String input, int index) {
    if (index + 1 < input.length) {
      final pair = input.substring(index, index + 2);
      if (_digraphs.containsKey(pair)) return _digraphs[pair];
    }
    return _monographs[input[index]];
  }
}
