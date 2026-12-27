import 'package:flutter/material.dart';

import '../../models/course_manifest.dart';
import 'language_adapter.dart';
import 'romanizer.dart';

/// Built-in 12-language registry plus dynamic adapter lookup for future packs.
abstract final class LanguageRegistry {
  static const List<CourseCatalogEntry> builtInCatalog = [
    CourseCatalogEntry(
      courseId: 'japanese',
      language: 'Japanese',
      nativeName: '日本語',
      locale: 'ja-JP',
      scriptCode: 'Jpan',
      isRtl: false,
      status: CourseAvailability.available,
      courseVersion: '1.0.2',
      totalNodes: 75,
      manifestPath: 'japanese/course.json',
      changelog:
          'Complete JLPT N5 75-node curriculum (15 batches, 375 lessons, 5,625 screens), 5 Gateway Checkpoint Exams, 1 Full 91-item Mock Exam, pack-driven Romanizer, and Hiragana/Katakana/Kanji Writing Studio.',
      accentHex: '#D46A43',
    ),
    CourseCatalogEntry(
      courseId: 'chinese',
      language: 'Chinese',
      nativeName: '中文',
      locale: 'zh-CN',
      scriptCode: 'Hans',
      isRtl: false,
      status: CourseAvailability.comingSoon,
      courseVersion: '0.0.0',
      totalNodes: 0,
      manifestPath: 'chinese/course.json',
      changelog: 'HSK 1-2 modular Mandarin pack in development.',
      accentHex: '#A8564B',
    ),
    CourseCatalogEntry(
      courseId: 'korean',
      language: 'Korean',
      nativeName: '한국어',
      locale: 'ko-KR',
      scriptCode: 'Kore',
      isRtl: false,
      status: CourseAvailability.comingSoon,
      courseVersion: '0.0.0',
      totalNodes: 0,
      manifestPath: 'korean/course.json',
      changelog: 'TOPIK I Hangul & foundational grammar pack in development.',
      accentHex: '#4E78A8',
    ),
    CourseCatalogEntry(
      courseId: 'spanish',
      language: 'Spanish',
      nativeName: 'Español',
      locale: 'es-ES',
      scriptCode: 'Latn',
      isRtl: false,
      status: CourseAvailability.comingSoon,
      courseVersion: '0.0.0',
      totalNodes: 0,
      manifestPath: 'spanish/course.json',
      changelog: 'CEFR A1 Spanish pack in development.',
      accentHex: '#B87A35',
    ),
    CourseCatalogEntry(
      courseId: 'german',
      language: 'German',
      nativeName: 'Deutsch',
      locale: 'de-DE',
      scriptCode: 'Latn',
      isRtl: false,
      status: CourseAvailability.comingSoon,
      courseVersion: '0.0.0',
      totalNodes: 0,
      manifestPath: 'german/course.json',
      changelog: 'CEFR A1 German pack in development.',
      accentHex: '#8B7D4B',
    ),
    CourseCatalogEntry(
      courseId: 'esperanto',
      language: 'Esperanto',
      nativeName: 'Esperanto',
      locale: 'eo',
      scriptCode: 'Latn',
      isRtl: false,
      status: CourseAvailability.comingSoon,
      courseVersion: '0.0.0',
      totalNodes: 0,
      manifestPath: 'esperanto/course.json',
      changelog: 'Foundational Esperanto pack in development.',
      accentHex: '#4B8F6B',
    ),
    CourseCatalogEntry(
      courseId: 'hindi',
      language: 'Hindi',
      nativeName: 'हिन्दी',
      locale: 'hi-IN',
      scriptCode: 'Deva',
      isRtl: false,
      status: CourseAvailability.comingSoon,
      courseVersion: '0.0.0',
      totalNodes: 0,
      manifestPath: 'hindi/course.json',
      changelog: 'Devanagari & everyday Hindi pack in development.',
      accentHex: '#B56A45',
    ),
    CourseCatalogEntry(
      courseId: 'telugu',
      language: 'Telugu',
      nativeName: 'తెలుగు',
      locale: 'te-IN',
      scriptCode: 'Telu',
      isRtl: false,
      status: CourseAvailability.comingSoon,
      courseVersion: '0.0.0',
      totalNodes: 0,
      manifestPath: 'telugu/course.json',
      changelog: 'Telugu script & conversational pack in development.',
      accentHex: '#6E8B5B',
    ),
    CourseCatalogEntry(
      courseId: 'kannada',
      language: 'Kannada',
      nativeName: 'ಕನ್ನಡ',
      locale: 'kn-IN',
      scriptCode: 'Knda',
      isRtl: false,
      status: CourseAvailability.comingSoon,
      courseVersion: '0.0.0',
      totalNodes: 0,
      manifestPath: 'kannada/course.json',
      changelog: 'Kannada script & conversational pack in development.',
      accentHex: '#9C6B4E',
    ),
    CourseCatalogEntry(
      courseId: 'tamil',
      language: 'Tamil',
      nativeName: 'தமிழ்',
      locale: 'ta-IN',
      scriptCode: 'Taml',
      isRtl: false,
      status: CourseAvailability.comingSoon,
      courseVersion: '0.0.0',
      totalNodes: 0,
      manifestPath: 'tamil/course.json',
      changelog: 'Tamil script & foundational grammar pack in development.',
      accentHex: '#8F5A6E',
    ),
    CourseCatalogEntry(
      courseId: 'arabic',
      language: 'Arabic',
      nativeName: 'العربية',
      locale: 'ar-SA',
      scriptCode: 'Arab',
      isRtl: true,
      status: CourseAvailability.comingSoon,
      courseVersion: '0.0.0',
      totalNodes: 0,
      manifestPath: 'arabic/course.json',
      changelog: 'Modern Standard Arabic RTL pack in development.',
      accentHex: '#4E8A7C',
    ),
    CourseCatalogEntry(
      courseId: 'urdu',
      language: 'Urdu',
      nativeName: 'اردو',
      locale: 'ur-PK',
      scriptCode: 'Arab',
      isRtl: true,
      status: CourseAvailability.comingSoon,
      courseVersion: '0.0.0',
      totalNodes: 0,
      manifestPath: 'urdu/course.json',
      changelog: 'Urdu Nastaliq RTL conversational pack in development.',
      accentHex: '#5E7C8F',
    ),
  ];

  static const List<LanguageLevelDefinition> _hskLevels = [
    LanguageLevelDefinition(levelId: 'HSK1', title: 'HSK 1', subtitle: 'Foundations (150 words)', displayOrder: 1),
    LanguageLevelDefinition(levelId: 'HSK2', title: 'HSK 2', subtitle: 'Elementary (300 words)', displayOrder: 2),
    LanguageLevelDefinition(levelId: 'HSK3', title: 'HSK 3', subtitle: 'Intermediate (600 words)', displayOrder: 3),
    LanguageLevelDefinition(levelId: 'HSK4', title: 'HSK 4', subtitle: 'Upper-Intermediate (1,200 words)', displayOrder: 4),
    LanguageLevelDefinition(levelId: 'HSK5', title: 'HSK 5', subtitle: 'Advanced Fluency', displayOrder: 5),
    LanguageLevelDefinition(levelId: 'HSK6', title: 'HSK 6', subtitle: 'Native-Level Mastery', displayOrder: 6),
  ];

  static const List<LanguageLevelDefinition> _topikLevels = [
    LanguageLevelDefinition(levelId: 'TOPIK1', title: 'TOPIK I • Level 1', subtitle: 'Survival & Hangul', displayOrder: 1),
    LanguageLevelDefinition(levelId: 'TOPIK2', title: 'TOPIK I • Level 2', subtitle: 'Daily Conversation', displayOrder: 2),
    LanguageLevelDefinition(levelId: 'TOPIK3', title: 'TOPIK II • Level 3', subtitle: 'Intermediate Fluency', displayOrder: 3),
    LanguageLevelDefinition(levelId: 'TOPIK4', title: 'TOPIK II • Level 4', subtitle: 'Social & Work Contexts', displayOrder: 4),
    LanguageLevelDefinition(levelId: 'TOPIK5', title: 'TOPIK II • Level 5', subtitle: 'Academic & Professional', displayOrder: 5),
    LanguageLevelDefinition(levelId: 'TOPIK6', title: 'TOPIK II • Level 6', subtitle: 'Mastery', displayOrder: 6),
  ];

  static final Map<String, LanguageAdapter> _adapters = {
    'japanese': const JapaneseLanguageAdapter(),
    'chinese': const GenericLanguageAdapter(
      courseId: 'chinese',
      displayName: 'Chinese',
      nativeName: '中文',
      emblemScript: '中',
      emblemCode: 'ZH',
      locale: 'zh-CN',
      accentColor: Color(0xFFA8564B),
      plannedSummary:
          'Mandarin Chinese with Pinyin subtext overlays, tone chips, and Hanzi studio.',
      subtextToggleLabel: 'Pinyin',
      scriptStudioTitle: 'Hanzi Studio',
      majorLevels: _hskLevels,
    ),
    'korean': const GenericLanguageAdapter(
      courseId: 'korean',
      displayName: 'Korean',
      nativeName: '한국어',
      emblemScript: '한',
      emblemCode: 'KO',
      locale: 'ko-KR',
      accentColor: Color(0xFF4E78A8),
      plannedSummary:
          'Korean TOPIK I curriculum with Hangul jamo studio and speech-level drills.',
      subtextToggleLabel: 'Romanization',
      scriptStudioTitle: 'Hangul Studio',
      majorLevels: _topikLevels,
    ),
    'spanish': const GenericLanguageAdapter(
      courseId: 'spanish',
      displayName: 'Spanish',
      nativeName: 'Español',
      emblemScript: 'Ñ',
      emblemCode: 'ES',
      locale: 'es-ES',
      accentColor: Color(0xFFB87A35),
      plannedSummary:
          'Spanish CEFR A1 conversational grammar, conjugation drills, and TTS audio.',
      subtextToggleLabel: 'Hints',
      scriptStudioTitle: 'Practice Hub',
    ),
    'german': const GenericLanguageAdapter(
      courseId: 'german',
      displayName: 'German',
      nativeName: 'Deutsch',
      emblemScript: 'Ä',
      emblemCode: 'DE',
      locale: 'de-DE',
      accentColor: Color(0xFF8B7D4B),
      plannedSummary:
          'German CEFR A1 cases, word-order assembly, and gender markers.',
      subtextToggleLabel: 'Notes',
      scriptStudioTitle: 'Practice Hub',
    ),
    'esperanto': const GenericLanguageAdapter(
      courseId: 'esperanto',
      displayName: 'Esperanto',
      nativeName: 'Esperanto',
      emblemScript: 'Ĉ',
      emblemCode: 'EO',
      locale: 'eo',
      accentColor: Color(0xFF4B8F6B),
      plannedSummary:
          'Regular agglutinative grammar, correlatives, and conversational turns.',
      subtextToggleLabel: 'Notes',
      scriptStudioTitle: 'Practice Hub',
    ),
    'hindi': const GenericLanguageAdapter(
      courseId: 'hindi',
      displayName: 'Hindi',
      nativeName: 'हिन्दी',
      locale: 'hi-IN',
      emblemScript: 'अ',
      emblemCode: 'HI',
      accentColor: Color(0xFFB56A45),
      plannedSummary:
          'Devanagari script studio, postpositions, and everyday Hindi dialogue.',
      subtextToggleLabel: 'IAST',
      scriptStudioTitle: 'Devanagari Studio',
      majorLevels: indianDakshinLevels,
    ),
    'telugu': const GenericLanguageAdapter(
      courseId: 'telugu',
      displayName: 'Telugu',
      nativeName: 'తెలుగు',
      locale: 'te-IN',
      emblemScript: 'అ',
      emblemCode: 'TE',
      accentColor: Color(0xFF6E8B5B),
      plannedSummary:
          'Telugu akshara script studio and conversational grammar nodes.',
      subtextToggleLabel: 'Romanization',
      scriptStudioTitle: 'Script Studio',
      majorLevels: indianDakshinLevels,
    ),
    'kannada': const GenericLanguageAdapter(
      courseId: 'kannada',
      displayName: 'Kannada',
      nativeName: 'ಕನ್ನಡ',
      locale: 'kn-IN',
      emblemScript: 'ಅ',
      emblemCode: 'KN',
      accentColor: Color(0xFF9C6B4E),
      plannedSummary:
          'Kannada script studio and conversational everyday expressions.',
      subtextToggleLabel: 'Romanization',
      scriptStudioTitle: 'Script Studio',
      majorLevels: indianDakshinLevels,
    ),
    'tamil': const GenericLanguageAdapter(
      courseId: 'tamil',
      displayName: 'Tamil',
      nativeName: 'தமிழ்',
      locale: 'ta-IN',
      emblemScript: 'அ',
      emblemCode: 'TA',
      accentColor: Color(0xFF8F5A6E),
      plannedSummary:
          'Tamil script studio, case markers, and situational dialogues.',
      subtextToggleLabel: 'Romanization',
      scriptStudioTitle: 'Script Studio',
      majorLevels: indianDakshinLevels,
    ),
    'arabic': const GenericLanguageAdapter(
      courseId: 'arabic',
      displayName: 'Arabic',
      nativeName: 'العربية',
      locale: 'ar-SA',
      emblemScript: 'ع',
      emblemCode: 'AR',
      isRtl: true,
      accentColor: Color(0xFF4E8A7C),
      plannedSummary:
          'RTL Arabic abjad studio, vocalized script toggles, and Modern Standard dialogues.',
      subtextToggleLabel: 'Transliteration',
      scriptStudioTitle: 'Abjad Studio',
    ),
    'urdu': const GenericLanguageAdapter(
      courseId: 'urdu',
      displayName: 'Urdu',
      nativeName: 'اردو',
      locale: 'ur-PK',
      emblemScript: 'اُ',
      emblemCode: 'UR',
      isRtl: true,
      accentColor: Color(0xFF5E7C8F),
      plannedSummary:
          'RTL Urdu script studio and polite conversational nodes.',
      subtextToggleLabel: 'Roman Urdu',
      scriptStudioTitle: 'Script Studio',
    ),
  };

  /// Returns the language adapter for [courseId], falling back dynamically for new packs.
  static LanguageAdapter adapterFor(
    String courseId, {
    CourseCatalogEntry? catalogEntry,
    Romanizer? romanizer,
  }) {
    final known = _adapters[courseId];
    if (known != null) {
      return romanizer != null ? known.withRomanizer(romanizer) : known;
    }

    final language = catalogEntry?.language ?? courseId;
    final code = language.length >= 2
        ? language.substring(0, 2).toUpperCase()
        : courseId.toUpperCase();
    final glyph = (catalogEntry?.nativeName.isNotEmpty ?? false)
        ? catalogEntry!.nativeName.substring(0, 1)
        : code.substring(0, 1);

    return GenericLanguageAdapter(
      romanizer: romanizer,
      courseId: courseId,
      displayName: language,
      nativeName: catalogEntry?.nativeName ?? language,
      emblemScript: glyph,
      emblemCode: code,
      locale: catalogEntry?.locale ?? 'en-US',
      isRtl: catalogEntry?.isRtl ?? false,
      accentColor: _parseHex(catalogEntry?.accentHex) ?? const Color(0xFFD46A43),
      plannedSummary: catalogEntry?.changelog ?? '',
    );
  }

  static Color? _parseHex(String? hex) {
    if (hex == null || hex.isEmpty) return null;
    final cleaned = hex.replaceFirst('#', '');
    final value = int.tryParse(cleaned, radix: 16);
    if (value == null) return null;
    return Color(cleaned.length == 6 ? (0xFF000000 | value) : value);
  }
}
