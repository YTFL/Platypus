import 'package:flutter/material.dart';

import '../../models/course_manifest.dart';
import '../../models/course_node.dart';
import '../../models/writing_stroke.dart';
import 'japanese_romaji.dart';

/// Language-specific presentation & pedagogy configuration decoupled from the core engine.
abstract class LanguageAdapter {
  const LanguageAdapter();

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

  /// Formats optional subtext for an individual answer option when enabled.
  String? optionSubtext(
    String option, {
    required ScreenItem screen,
    required CourseNode node,
    required bool showSubtext,
  }) =>
      null;

  /// Splits [text] into per-character/unit ruby segments when [showSubtext] is on.
  List<RubySegment> rubySegments(
    String text, {
    CourseNode? node,
    required bool showSubtext,
  }) {
    if (!showSubtext || text.isEmpty) {
      return [RubySegment(text)];
    }
    return [RubySegment(text)];
  }
}

/// Japanese-specific adapter implementing kana-first TTS & Kanji Studio support.
class JapaneseLanguageAdapter extends LanguageAdapter {
  const JapaneseLanguageAdapter();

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
      'JLPT N5 Clusters 1-3: 15 nodes covering nominal copula, demonstratives, particles, prices, schedules, and spatial existence.';

  @override
  String get subtextToggleLabel => 'Romaji';

  @override
  String get scriptStudioTitle => 'Writing Studio';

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
  String? optionSubtext(
    String option, {
    required ScreenItem screen,
    required CourseNode node,
    required bool showSubtext,
  }) {
    if (!showSubtext) return null;
    return JapaneseRomaji.optionToRomaji(option, screen: screen, node: node);
  }

  @override
  List<RubySegment> rubySegments(
    String text, {
    CourseNode? node,
    required bool showSubtext,
  }) {
    if (!showSubtext) return [RubySegment(text)];
    return JapaneseRomaji.segmentForRuby(text, node: node);
  }
}

/// Generic adapter used for any non-Japanese pack or Coming Soon language preview.
class GenericLanguageAdapter extends LanguageAdapter {
  const GenericLanguageAdapter({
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
}
