import 'package:flutter/material.dart';

import '../../models/course_manifest.dart';
import '../../models/course_node.dart';
import 'romanizer.dart';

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

  /// Returns true when the active course provides script/character variants (e.g. Kanji).
  bool hasScriptStudio(CourseManifest? manifest, List<CourseNode> nodes) {
    return nodes.any((n) => n.unlockedKanjiVariants.isNotEmpty);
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
  String get scriptStudioTitle => 'Kanji Studio';

  @override
  String ttsSpeechText(ScreenItem screen) {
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
  String ttsSpeechText(ScreenItem screen) {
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
      );
}
