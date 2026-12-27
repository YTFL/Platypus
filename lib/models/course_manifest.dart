import 'writing_stroke.dart';

/// Availability state of a language course in the global catalog.
enum CourseAvailability { available, comingSoon }

/// Entry in `courses/catalog.json` representing a selectable language option.
class CourseCatalogEntry {
  const CourseCatalogEntry({
    required this.courseId,
    required this.language,
    required this.nativeName,
    required this.locale,
    required this.scriptCode,
    required this.isRtl,
    required this.status,
    required this.courseVersion,
    required this.totalNodes,
    required this.manifestPath,
    required this.changelog,
    required this.accentHex,
  });

  factory CourseCatalogEntry.fromJson(Map<String, dynamic> json) {
    final statusRaw = json['status'] as String? ?? 'coming_soon';
    return CourseCatalogEntry(
      courseId: json['course_id'] as String,
      language: json['language'] as String,
      nativeName: json['native_name'] as String? ?? '',
      locale: json['locale'] as String? ?? 'en-US',
      scriptCode: json['script_code'] as String? ?? 'Latn',
      isRtl: json['is_rtl'] as bool? ?? false,
      status: statusRaw == 'available'
          ? CourseAvailability.available
          : CourseAvailability.comingSoon,
      courseVersion: json['course_version'] as String? ?? '0.1.0',
      totalNodes: (json['total_nodes'] as num?)?.toInt() ?? 0,
      manifestPath: json['manifest_path'] as String? ?? '',
      changelog: json['changelog'] as String? ?? '',
      accentHex: json['accent_hex'] as String? ?? '#23879E',
    );
  }

  final String courseId;
  final String language;
  final String nativeName;
  final String locale;
  final String scriptCode;
  final bool isRtl;
  final CourseAvailability status;
  final String courseVersion;
  final int totalNodes;
  final String manifestPath;
  final String changelog;
  final String accentHex;

  bool get isAvailable => status == CourseAvailability.available;
}

/// Models for `course.json` (`3.0.0-hive` modular course pack manifest).
class TtsEngineConfig {
  const TtsEngineConfig({
    required this.provider,
    required this.locale,
    required this.speechRate,
    required this.pitch,
    required this.usesStaticAudioFiles,
  });

  factory TtsEngineConfig.fromJson(Map<String, dynamic> json) {
    return TtsEngineConfig(
      provider: json['provider'] as String? ?? 'ANDROID_NATIVE_TTS',
      locale: json['locale'] as String? ?? 'en-US',
      speechRate: (json['speech_rate'] as num?)?.toDouble() ?? 1.0,
      pitch: (json['pitch'] as num?)?.toDouble() ?? 1.0,
      usesStaticAudioFiles: json['uses_static_audio_files'] as bool? ?? false,
    );
  }

  final String provider;
  final String locale;
  final double speechRate;
  final double pitch;
  final bool usesStaticAudioFiles;
}

class LatinSubtextConfig {
  const LatinSubtextConfig({
    required this.supportsRomajiRubyOverlay,
    required this.alphabetStandard,
    required this.defaultEnabled,
  });

  factory LatinSubtextConfig.fromJson(Map<String, dynamic> json) {
    return LatinSubtextConfig(
      supportsRomajiRubyOverlay:
          json['supports_romaji_ruby_overlay'] as bool? ?? false,
      alphabetStandard: json['alphabet_standard'] as String? ?? '',
      defaultEnabled: json['default_enabled'] as bool? ?? true,
    );
  }

  final bool supportsRomajiRubyOverlay;
  final String alphabetStandard;
  final bool defaultEnabled;
}

class CourseNodeIndexEntry {
  const CourseNodeIndexEntry({
    required this.nodeId,
    required this.slug,
    required this.displayOrder,
    required this.file,
    this.contentVersion = '0.1.0',
  });

  factory CourseNodeIndexEntry.fromJson(Map<String, dynamic> json) {
    return CourseNodeIndexEntry(
      nodeId: json['node_id'] as String,
      slug: json['slug'] as String,
      displayOrder: (json['display_order'] as num).toInt(),
      file: json['file'] as String,
      contentVersion: json['content_version'] as String? ?? '0.1.0',
    );
  }

  final String nodeId;
  final String slug;
  final int displayOrder;
  final String file;
  final String contentVersion;
}

class CourseLevel {
  const CourseLevel({
    required this.levelId,
    required this.slug,
    required this.title,
    required this.path,
    required this.displayOrder,
    required this.nodes,
  });

  factory CourseLevel.fromJson(Map<String, dynamic> json) {
    final rawNodes = json['nodes'] as List<dynamic>? ?? const [];
    return CourseLevel(
      levelId: json['level_id'] as String,
      slug: json['slug'] as String,
      title: json['title'] as String,
      path: json['path'] as String,
      displayOrder: (json['display_order'] as num).toInt(),
      nodes: rawNodes
          .map((e) => CourseNodeIndexEntry.fromJson(e as Map<String, dynamic>))
          .toList(growable: false),
    );
  }

  final String levelId;
  final String slug;
  final String title;
  final String path;
  final int displayOrder;
  final List<CourseNodeIndexEntry> nodes;
}

class CourseManifest {
  const CourseManifest({
    required this.schemaVersion,
    required this.courseVersion,
    required this.changelog,
    required this.courseId,
    required this.language,
    required this.nativeName,
    required this.locale,
    required this.ttsEngineConfig,
    required this.latinSubtextConfig,
    required this.levels,
    this.writingStrokesFile,
    this.writingScripts = const [],
  });

  factory CourseManifest.fromJson(Map<String, dynamic> json) {
    final rawLevels = json['levels'] as List<dynamic>? ?? const [];
    final rawWritingScripts =
        json['writing_scripts'] as List<dynamic>? ?? const [];
    return CourseManifest(
      schemaVersion: json['schema_version'] as String,
      courseVersion: json['course_version'] as String? ?? '0.1.0',
      changelog: json['changelog'] as String? ?? '',
      courseId: json['course_id'] as String,
      language: json['language'] as String,
      nativeName: json['native_name'] as String,
      locale: json['locale'] as String,
      ttsEngineConfig: TtsEngineConfig.fromJson(
        json['tts_engine_config'] as Map<String, dynamic>? ?? const {},
      ),
      latinSubtextConfig: LatinSubtextConfig.fromJson(
        json['latin_subtext_config'] as Map<String, dynamic>? ?? const {},
      ),
      levels: rawLevels
          .map((e) => CourseLevel.fromJson(e as Map<String, dynamic>))
          .toList(growable: false),
      writingStrokesFile: json['writing_strokes_file'] as String?,
      writingScripts: rawWritingScripts
          .whereType<Map<String, dynamic>>()
          .map(WritingScriptSection.fromJson)
          .toList(growable: false),
    );
  }

  final String schemaVersion;
  final String courseVersion;
  final String changelog;
  final String courseId;
  final String language;
  final String nativeName;
  final String locale;
  final TtsEngineConfig ttsEngineConfig;
  final LatinSubtextConfig latinSubtextConfig;
  final List<CourseLevel> levels;
  final String? writingStrokesFile;
  final List<WritingScriptSection> writingScripts;

  List<CourseNodeIndexEntry> get allNodes => [
        for (final level in levels) ...level.nodes,
      ];
}
