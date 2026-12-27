import 'dart:convert';
import 'dart:io';

import 'package:flutter_test/flutter_test.dart';
import 'package:platypus/core/languages/language_registry.dart';
import 'package:platypus/models/course_manifest.dart';
import 'package:platypus/models/course_node.dart';

void main() {
  test('Parses courses/catalog.json with 12 languages (Japanese v1.0.0, 75 nodes)', () {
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
    expect(japanese.courseVersion, '3.0.2');
    expect(japanese.totalNodes, 75);

    final comingSoon = catalog.where((c) => !c.isAvailable).toList();
    expect(comingSoon, hasLength(11));

    expect(LanguageRegistry.adapterFor('arabic').isRtl, isTrue);
    expect(LanguageRegistry.adapterFor('urdu').isRtl, isTrue);
    expect(LanguageRegistry.adapterFor('japanese').isRtl, isFalse);
  });

  test('Parses Japanese course.json v3.0.0, 60 grammar nodes (4,500 screens), 15 deep branching Conversation Labs (75 chats), writing pack, and 6 exams', () {
    final manifestFile = File('courses/japanese/course.json');
    expect(manifestFile.existsSync(), isTrue);

    final manifestJson =
        jsonDecode(manifestFile.readAsStringSync()) as Map<String, dynamic>;
    final manifest = CourseManifest.fromJson(manifestJson);

    expect(manifest.schemaVersion, '3.0.0-hive');
    expect(manifest.courseVersion, '3.0.2');
    expect(manifest.writingScripts.map((s) => s.scriptId), ['hiragana', 'katakana', 'kanji']);
    for (final ws in manifest.writingScripts) {
      expect(File('courses/japanese/${ws.file}').existsSync(), isTrue);
    }
    expect(manifest.courseId, 'japanese');
    expect(manifest.ttsEngineConfig.provider, 'ANDROID_NATIVE_TTS');
    expect(manifest.ttsEngineConfig.usesStaticAudioFiles, isFalse);
    expect(manifest.latinSubtextConfig.romanizerFile, 'romanizer.json');
    expect(
      File('courses/japanese/${manifest.latinSubtextConfig.romanizerFile}')
          .existsSync(),
      isTrue,
    );
    expect(manifest.levels, hasLength(1));
    expect(manifest.levels.first.nodes, hasLength(75));
    expect(manifest.exams, hasLength(6));

    var totalScreens = 0;
    var totalVocab = 0;
    var totalKanjiVariants = 0;
    var totalLabs = 0;
    final seenNodeIds = <String>{};
    final seenVocabIds = <String>{};
    final seenKanjiVariantIds = <String>{};

    for (final entry in manifest.levels.first.nodes) {
      expect(entry.contentVersion, '3.0.0');
      final nodeFile = File('courses/japanese/${entry.file}');
      expect(nodeFile.existsSync(), isTrue, reason: 'Missing ${entry.file}');

      final nodeJson =
          jsonDecode(nodeFile.readAsStringSync()) as Map<String, dynamic>;
      final node = CourseNode.fromJson(nodeJson);

      expect(node.nodeId, entry.nodeId);
      expect(seenNodeIds.add(node.nodeId), isTrue);
      expect(node.lessons, hasLength(5));
      if (node.isConversationMilestoneLab) {
        totalLabs++;
        expect(node.coreVocabulary, isEmpty);
        expect(node.unlockedKanjiVariants, isEmpty);
      }

      for (final v in node.coreVocabulary) {
        expect(seenVocabIds.add(v.vocabId), isTrue,
            reason: 'Duplicate vocabId ${v.vocabId}');
      }
      for (final kv in node.unlockedKanjiVariants) {
        expect(seenKanjiVariantIds.add(kv.variantId), isTrue,
            reason: 'Duplicate variantId ${kv.variantId}');
      }

      totalVocab += node.coreVocabulary.length;
      totalKanjiVariants += node.unlockedKanjiVariants.length;
      for (final lesson in node.lessons) {
        if (node.isConversationMilestoneLab) {
          expect(lesson.isConversationChat, isTrue);
          expect(lesson.screens, hasLength(1));
          final chat = lesson.conversationChat!;
          expect(chat.turns, isNotEmpty);
          expect(chat.turns.containsKey(chat.startTurnId), isTrue);
          expect(chat.totalEndings, greaterThanOrEqualTo(2));
          // Verify every valid path is at least 10 interactive user turns deep.
          int minDepth(String id) {
            final t = chat.turns[id]!;
            if (t.isEnd) return 0;
            final children = t.options
                .where((o) => o.isCorrect && o.nextTurnId != null)
                .map((o) => minDepth(o.nextTurnId!))
                .toList();
            return 1 + children.reduce((a, b) => a < b ? a : b);
          }
          expect(minDepth(chat.startTurnId), greaterThanOrEqualTo(10),
              reason: '${chat.chatId} shorter than 10 user turns');
          totalScreens += lesson.screens.length;
        } else {
          expect(lesson.screens, hasLength(15));
          totalScreens += lesson.screens.length;
        }
      }
    }

    expect(totalLabs, 15);
    expect(totalScreens, 4500 + 75);
    expect(totalVocab, greaterThan(280));
    expect(totalKanjiVariants, greaterThan(150));

    var totalExamQuestions = 0;
    for (final exam in manifest.exams) {
      final examFile = File('courses/japanese/${exam.file}');
      expect(examFile.existsSync(), isTrue, reason: 'Missing ${exam.file}');
      final examJson =
          jsonDecode(examFile.readAsStringSync()) as Map<String, dynamic>;
      expect(examJson['exam_id'], exam.examId);
      expect(examJson['hive_box_target'], 'exams_box');
      expect(examJson['total_questions'], exam.totalQuestions);
      totalExamQuestions += exam.totalQuestions;
    }
    expect(totalExamQuestions, 30 + 35 + 40 + 40 + 45 + 91);
  });
}
