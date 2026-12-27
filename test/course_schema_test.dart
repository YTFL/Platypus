import 'dart:convert';
import 'dart:io';

import 'package:flutter_test/flutter_test.dart';
import 'package:platypus/core/languages/language_registry.dart';
import 'package:platypus/models/course_manifest.dart';
import 'package:platypus/models/course_node.dart';

void main() {
  test('Parses courses/catalog.json with 12 languages (Japanese available)', () {
    final catalogFile = File('courses/catalog.json');
    expect(catalogFile.existsSync(), isTrue);

    final decoded =
        jsonDecode(catalogFile.readAsStringSync()) as Map<String, dynamic>;
    final rawCourses = decoded['courses'] as List<dynamic>;
    final catalog = rawCourses
        .map((e) => CourseCatalogEntry.fromJson(e as Map<String, dynamic>))
        .toList();

    expect(catalog, hasLength(12));
    final expectedIds = [
      'japanese',
      'chinese',
      'korean',
      'spanish',
      'german',
      'esperanto',
      'hindi',
      'telugu',
      'kannada',
      'tamil',
      'arabic',
      'urdu',
    ];
    expect(catalog.map((c) => c.courseId), expectedIds);

    final japanese = catalog.firstWhere((c) => c.courseId == 'japanese');
    expect(japanese.isAvailable, isTrue);
    expect(japanese.courseVersion, '0.2.0');
    expect(japanese.totalNodes, 15);

    final comingSoon = catalog.where((c) => !c.isAvailable).toList();
    expect(comingSoon, hasLength(11));

    expect(LanguageRegistry.adapterFor('arabic').isRtl, isTrue);
    expect(LanguageRegistry.adapterFor('urdu').isRtl, isTrue);
    expect(LanguageRegistry.adapterFor('japanese').isRtl, isFalse);
  });

  test('Parses Japanese course.json v0.2.0 and all 15 N5 nodes', () {
    final manifestFile = File('courses/japanese/course.json');
    expect(manifestFile.existsSync(), isTrue);

    final manifestJson =
        jsonDecode(manifestFile.readAsStringSync()) as Map<String, dynamic>;
    final manifest = CourseManifest.fromJson(manifestJson);

    expect(manifest.schemaVersion, '3.0.0-hive');
    expect(manifest.courseVersion, '0.2.0');
    expect(manifest.writingScripts.map((s) => s.scriptId), ['hiragana', 'katakana', 'kanji']);
    for (final ws in manifest.writingScripts) {
      expect(File('courses/japanese/${ws.file}').existsSync(), isTrue);
    }
    expect(manifest.courseId, 'japanese');
    expect(manifest.ttsEngineConfig.provider, 'ANDROID_NATIVE_TTS');
    expect(manifest.ttsEngineConfig.usesStaticAudioFiles, isFalse);
    expect(manifest.levels, hasLength(1));
    expect(manifest.levels.first.nodes, hasLength(15));

    var totalScreens = 0;
    var totalVocab = 0;
    var totalKanjiVariants = 0;
    for (final entry in manifest.levels.first.nodes) {
      expect(entry.contentVersion, '0.1.0');
      final nodeFile = File('courses/japanese/${entry.file}');
      expect(nodeFile.existsSync(), isTrue);

      final nodeJson =
          jsonDecode(nodeFile.readAsStringSync()) as Map<String, dynamic>;
      final node = CourseNode.fromJson(nodeJson);

      expect(node.nodeId, entry.nodeId);
      expect(node.lessons, hasLength(5));
      totalVocab += node.coreVocabulary.length;
      totalKanjiVariants += node.unlockedKanjiVariants.length;
      for (final lesson in node.lessons) {
        totalScreens += lesson.screens.length;
      }
    }

    expect(totalVocab, 59);
    expect(totalKanjiVariants, 39);
    expect(totalScreens, 1125);
  });
}
