import 'package:flutter/material.dart';

import '../../models/course_manifest.dart';
import '../../models/course_node.dart';
import '../../models/writing_stroke.dart';
import 'romanizer.dart';

/// Major proficiency level gate (e.g. JLPT N5-N1, CEFR A1-C2, HSK 1-6, Indian exams).
class LanguageLevelDefinition {
  const LanguageLevelDefinition({
    required this.levelId,
    required this.title,
    required this.subtitle,
    required this.displayOrder,
  });

  final String levelId;
  final String title;
  final String subtitle;
  final int displayOrder;
}

const List<LanguageLevelDefinition> cefrLevels = [
  LanguageLevelDefinition(levelId: 'A1', title: 'CEFR A1', subtitle: 'Breakthrough & Foundations', displayOrder: 1),
  LanguageLevelDefinition(levelId: 'A2', title: 'CEFR A2', subtitle: 'Elementary Everyday Usage', displayOrder: 2),
  LanguageLevelDefinition(levelId: 'B1', title: 'CEFR B1', subtitle: 'Intermediate Independence', displayOrder: 3),
  LanguageLevelDefinition(levelId: 'B2', title: 'CEFR B2', subtitle: 'Upper-Intermediate Fluency', displayOrder: 4),
  LanguageLevelDefinition(levelId: 'C1', title: 'CEFR C1', subtitle: 'Effective Operational Proficiency', displayOrder: 5),
  LanguageLevelDefinition(levelId: 'C2', title: 'CEFR C2', subtitle: 'Mastery', displayOrder: 6),
];

const List<LanguageLevelDefinition> indianDakshinLevels = [
  LanguageLevelDefinition(levelId: 'L1', title: 'Prathamic', subtitle: 'Foundations & Script', displayOrder: 1),
  LanguageLevelDefinition(levelId: 'L2', title: 'Madhyama', subtitle: 'Elementary Grammar', displayOrder: 2),
  LanguageLevelDefinition(levelId: 'L3', title: 'Rashtrabhasha', subtitle: 'Intermediate Fluency', displayOrder: 3),
  LanguageLevelDefinition(levelId: 'L4', title: 'Praveshika', subtitle: 'Advanced Expression', displayOrder: 4),
  LanguageLevelDefinition(levelId: 'L5', title: 'Visharad', subtitle: 'Literary & Native Mastery', displayOrder: 5),
];

const List<LanguageLevelDefinition> jlptLevels = [
  LanguageLevelDefinition(levelId: 'N5', title: 'JLPT N5', subtitle: 'Foundations & Daily Survival', displayOrder: 1),
  LanguageLevelDefinition(levelId: 'N4', title: 'JLPT N4', subtitle: 'Elementary Grammar & Conversation', displayOrder: 2),
  LanguageLevelDefinition(levelId: 'N3', title: 'JLPT N3', subtitle: 'Intermediate Bridging', displayOrder: 3),
  LanguageLevelDefinition(levelId: 'N2', title: 'JLPT N2', subtitle: 'Upper-Intermediate Fluency', displayOrder: 4),
  LanguageLevelDefinition(levelId: 'N1', title: 'JLPT N1', subtitle: 'Advanced & Native Literacy', displayOrder: 5),
];

/// Language-specific presentation & pedagogy configuration decoupled from the core engine.
abstract class LanguageAdapter {
  const LanguageAdapter({this.romanizer});

  /// Optional pack-bundled [Romanizer] loaded from `romanizer.json`.
  final Romanizer? romanizer;

  String get courseId;
  String get displayName;
  String get nativeName;
  String get emblemScript;
  String get emblemCode;
  String get locale;
  bool get isRtl;
  Color get accentColor;
  String get plannedSummary;
  String get subtextToggleLabel;
  String get scriptStudioTitle;

  TextDirection get textDirection =>
      isRtl ? TextDirection.rtl : TextDirection.ltr;

  /// Ordered major proficiency levels for this language (e.g. N5-N1, CEFR A1-C2).
  List<LanguageLevelDefinition> get majorLevels => cefrLevels;

  /// Returns true when the active course provides script/writing practice or character variants.
  bool hasScriptStudio(
    CourseManifest? manifest,
    List<CourseNode> nodes, {
    WritingPack? writingPack,
  }) {
    return (writingPack?.scripts.isNotEmpty ?? false) ||
        (manifest?.writingStrokesFile?.isNotEmpty ?? false) ||
        nodes.any((n) => n.unlockedKanjiVariants.isNotEmpty);
  }

  /// Resolves the clearest string to speak via ANDROID_NATIVE_TTS.
  String ttsSpeechText(ScreenItem screen);

  /// Formats the optional Latin/transliteration subtext line when enabled.
  String? secondarySubtext(ScreenItem screen, {required bool showSubtext}) {
    if (!showSubtext) return null;
    final romaji = screen.targetSentenceRomaji?.trim();
    if (romaji == null || romaji.isEmpty) return null;
    return romaji;
  }

  /// Formats optional subtext for an individual answer option using the pack [Romanizer].
  String? optionSubtext(
    String option, {
    required ScreenItem screen,
    required CourseNode node,
    required bool showSubtext,
  }) {
    if (!showSubtext) return null;
    final r = romanizer;
    if (r == null || r.isEmpty) return null;
    return r.optionToSubtext(option, screen: screen, node: node);
  }

  /// Splits [text] into per-character/unit ruby segments using the pack [Romanizer].
  List<RubySegment> rubySegments(
    String text, {
    CourseNode? node,
    required bool showSubtext,
  }) {
    if (!showSubtext || text.isEmpty) {
      return [RubySegment(text)];
    }
    final r = romanizer;
    if (r == null || r.isEmpty) {
      return [RubySegment(text)];
    }
    return r.segmentForRuby(text, node: node);
  }

  /// Returns a copy of this adapter bound to [romanizer].
  LanguageAdapter withRomanizer(Romanizer romanizer);
}

/// Japanese-specific adapter configuration (all romanization lives in `courses/japanese/romanizer.json`).
class JapaneseLanguageAdapter extends LanguageAdapter {
  const JapaneseLanguageAdapter({super.romanizer});

  @override
  String get courseId => 'japanese';

  @override
  String get displayName => 'Japanese';

  @override
  String get nativeName => '日本語';

  @override
  String get emblemScript => 'あ';

  @override
  String get emblemCode => 'JA';

  @override
  String get locale => 'ja-JP';

  @override
  bool get isRtl => false;

  @override
  Color get accentColor => const Color(0xFFD46A43);

  @override
  String get plannedSummary =>
      'Full JLPT N5 curriculum: 75 nodes across 15 batches (375 lessons, 5,625 screens), 5 Gateway Checkpoint Exams, and 1 Full JLPT N5 Mock Exam.';

  @override
  String get subtextToggleLabel => 'Romaji';

  @override
  String get scriptStudioTitle => 'Writing Studio';

  @override
  List<LanguageLevelDefinition> get majorLevels => jlptLevels;

  @override
  String ttsSpeechText(ScreenItem screen) {
    final chat = screen.conversationChat;
    if (chat != null) {
      final start = chat.turns[chat.startTurnId];
      if (start != null && start.messages.isNotEmpty) {
        return start.messages.first.speechText;
      }
    }
    final dialogue = screen.conversationalDialogue;
    if (dialogue != null && dialogue.partnerSpeechSurface.isNotEmpty) {
      return dialogue.partnerSpeechSurface;
    }
    // Prefer kana surface text so Android TTS reads words with unambiguous readings.
    final kana = screen.targetSentenceKana?.trim();
    if (kana != null && kana.isNotEmpty) return kana;
    return screen.targetSentenceJa?.trim() ?? '';
  }

  @override
  LanguageAdapter withRomanizer(Romanizer romanizer) =>
      JapaneseLanguageAdapter(romanizer: romanizer);
}

/// Generic adapter used for any non-Japanese pack or Coming Soon language preview.
class GenericLanguageAdapter extends LanguageAdapter {
  const GenericLanguageAdapter({
    super.romanizer,
    required this.courseId,
    required this.displayName,
    required this.nativeName,
    required this.emblemScript,
    required this.emblemCode,
    required this.locale,
    required this.accentColor,
    required this.plannedSummary,
    this.isRtl = false,
    this.subtextToggleLabel = 'Transliteration',
    this.scriptStudioTitle = 'Script Studio',
    this.majorLevels = cefrLevels,
  });

  @override
  final String courseId;
  @override
  final String displayName;
  @override
  final String nativeName;
  @override
  final String emblemScript;
  @override
  final String emblemCode;
  @override
  final String locale;
  @override
  final bool isRtl;
  @override
  final Color accentColor;
  @override
  final String plannedSummary;
  @override
  final String subtextToggleLabel;
  @override
  final String scriptStudioTitle;
  @override
  final List<LanguageLevelDefinition> majorLevels;

  @override
  String ttsSpeechText(ScreenItem screen) {
    final chat = screen.conversationChat;
    if (chat != null) {
      final start = chat.turns[chat.startTurnId];
      if (start != null && start.messages.isNotEmpty) {
        return start.messages.first.text;
      }
    }
    final dialogue = screen.conversationalDialogue;
    if (dialogue != null && dialogue.partnerSpeechSurface.isNotEmpty) {
      return dialogue.partnerSpeechSurface;
    }
    return screen.targetSentenceJa?.trim() ??
        screen.targetSentenceKana?.trim() ??
        '';
  }

  @override
  LanguageAdapter withRomanizer(Romanizer romanizer) => GenericLanguageAdapter(
        romanizer: romanizer,
        courseId: courseId,
        displayName: displayName,
        nativeName: nativeName,
        emblemScript: emblemScript,
        emblemCode: emblemCode,
        locale: locale,
        accentColor: accentColor,
        plannedSummary: plannedSummary,
        isRtl: isRtl,
        subtextToggleLabel: subtextToggleLabel,
        scriptStudioTitle: scriptStudioTitle,
        majorLevels: majorLevels,
      );
}
