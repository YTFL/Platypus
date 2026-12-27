import 'dart:convert';
import 'dart:io';

import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:http/http.dart' as http;
import 'package:http/testing.dart';
import 'package:package_info_plus/package_info_plus.dart';
import 'package:platypus/core/languages/language_registry.dart';
import 'package:platypus/core/languages/romanizer.dart';
import 'package:platypus/core/storage/hive_boxes.dart';
import 'package:platypus/core/theme/platypus_theme.dart';
import 'package:platypus/features/home/main_shell_screen.dart';
import 'package:platypus/features/lesson/lesson_evaluator.dart';
import 'package:platypus/models/course_manifest.dart';
import 'package:platypus/models/course_node.dart';
import 'package:platypus/models/user_progress.dart';
import 'package:platypus/providers/app_providers.dart';
import 'package:platypus/services/course_pack_service.dart';
import 'package:platypus/services/fsrs_service.dart';

/// Loads every `available` course listed in `courses/catalog.json`.
List<CourseCatalogEntry> _availableCatalogCourses() {
  final raw = jsonDecode(File('courses/catalog.json').readAsStringSync())
      as Map<String, dynamic>;
  return (raw['courses'] as List<dynamic>)
      .map((e) => CourseCatalogEntry.fromJson(e as Map<String, dynamic>))
      .where((c) => c.isAvailable)
      .toList(growable: false);
}

Romanizer _loadPackRomanizer(CourseCatalogEntry entry, CourseManifest manifest) {
  final romFile = manifest.latinSubtextConfig.romanizerFile;
  if (romFile == null || romFile.isEmpty) return Romanizer.empty;
  final file = File('courses/${entry.courseId}/$romFile');
  if (!file.existsSync()) return Romanizer.empty;
  return Romanizer.fromJson(
    jsonDecode(file.readAsStringSync()) as Map<String, dynamic>,
  );
}

void main() {
  test('Full learner playthrough across every available course pack in catalog.json', () {
    final availableCourses = _availableCatalogCourses();
    expect(availableCourses, isNotEmpty);

    const fsrs = FsrsService();

    for (final catEntry in availableCourses) {
      final courseId = catEntry.courseId;
      final manifestJson = jsonDecode(
        File('courses/${catEntry.manifestPath}').readAsStringSync(),
      ) as Map<String, dynamic>;
      final manifest = CourseManifest.fromJson(manifestJson);
      final romanizer = _loadPackRomanizer(catEntry, manifest);
      final adapter = LanguageRegistry.adapterFor(
        courseId,
        catalogEntry: catEntry,
        romanizer: romanizer,
      );

      expect(manifest.allNodes, hasLength(catEntry.totalNodes));

      final nodes = <CourseNode>[];
      var totalScreens = 0;

      for (final nodeEntry in manifest.allNodes) {
        final raw =
            File('courses/$courseId/${nodeEntry.file}').readAsStringSync();
        final node =
            CourseNode.fromJson(jsonDecode(raw) as Map<String, dynamic>);
        nodes.add(node);

        for (final lesson in node.lessons) {
          final engine = LessonSessionEngine(
            screens: lesson.screens,
            mistakeConfig: node.mistakeLoopConfig,
          );

          var safetyCounter = 0;
          while (!engine.isFinished) {
            safetyCounter++;
            expect(
              safetyCounter,
              lessThan(200),
              reason: 'Infinite loop in $courseId ${node.nodeId} L${lesson.lessonNumber}',
            );

            final screen = engine.currentScreen!;
            final tts = adapter.ttsSpeechText(screen);
            if (screen.targetSentenceJa != null &&
                screen.targetSentenceJa!.isNotEmpty) {
              expect(
                tts,
                isNotEmpty,
                reason: 'Empty TTS on $courseId ${screen.screenId}',
              );
              final segs = adapter.rubySegments(
                screen.targetSentenceJa!,
                node: node,
                showSubtext: true,
              );
              expect(segs, isNotEmpty);
            }

            switch (screen.screenType) {
              case 'VOCAB_INTRO':
              case 'SYNTAX_FORMULA':
              case 'SYNTAX_CARD':
                engine.advancePassive();
                break;
              case 'EXERCISE_MATCH_PAIRS':
                final res = engine.submitMatchPairsCompleted(
                  screen,
                  wrongPairAttempts: 0,
                );
                expect(res.isCorrect, isTrue);
                engine.continueAfterEvaluation(res);
                break;
              case 'EXERCISE_MULTIPLE_CHOICE':
              case 'EXERCISE_CLOZE':
              case 'EXERCISE_CONVERSATIONAL_TURN':
                final res = engine.submitOption(screen, screen.correctAnswer!);
                expect(
                  res.isCorrect,
                  isTrue,
                  reason: 'Correct answer rejected on $courseId ${screen.screenId}',
                );
                engine.continueAfterEvaluation(res);
                break;
              case 'EXERCISE_WORD_BANK':
                final seq = screen.acceptableTokenSequences.first;
                final chosen = [
                  for (final id in seq)
                    screen.tokens.firstWhere((t) => t.id == id),
                ];
                final res = engine.submitWordBank(screen, chosen);
                expect(
                  res.isCorrect,
                  isTrue,
                  reason: 'Word bank failed on $courseId ${screen.screenId}',
                );
                engine.continueAfterEvaluation(res);
                break;
              case 'CONVERSATION_CHAT':
                final chat = screen.conversationChat!;
                var turnId = chat.startTurnId;
                var hops = 0;
                while (hops < 20) {
                  hops++;
                  final turn = chat.turns[turnId];
                  expect(turn, isNotNull, reason: 'Missing turn $turnId in ${chat.chatId}');
                  if (turn!.isEnd) break;
                  final correctOpts = turn.options.where((o) => o.isCorrect).toList();
                  expect(correctOpts, isNotEmpty, reason: 'No correct opt in ${chat.chatId}.$turnId');
                  expect(turn.options.where((o) => !o.isCorrect), isNotEmpty,
                      reason: 'No wrong opt in ${chat.chatId}.$turnId');
                  turnId = correctOpts.first.nextTurnId!;
                }
                expect(chat.turns[turnId]!.isEnd, isTrue,
                    reason: 'Chat ${chat.chatId} did not reach end');
                engine.advancePassive();
                break;
              default:
                fail('Unexpected screenType ${screen.screenType} on $courseId ${screen.screenId}');
            }
            totalScreens++;
          }

          expect(
            engine.accuracyRate,
            1.0,
            reason: 'Non-100% accuracy in $courseId ${node.nodeId} L${lesson.lessonNumber}',
          );
        }
      }

      expect(totalScreens, greaterThan(0));

      // Verify full FSRS unlock progression, Active Learning Days, and Course Crowns
      var profile = const UserProfile();
      var course = InstalledCourseState(
        courseId: courseId,
        courseVersion: manifest.courseVersion,
        installedAtIso: '2026-12-27T00:00:00Z',
      );
      var progress = fsrs.syncPrerequisites(
        courseId: courseId,
        nodes: nodes,
        existing: const {},
      );

      final rootNodes = nodes.where((n) => n.prerequisites.isEmpty).toList();
      expect(rootNodes, isNotEmpty);
      for (final root in rootNodes) {
        expect(progress[root.nodeId]!.status, NodeStatus.available);
      }
      for (final dependent in nodes.where((n) => n.prerequisites.isNotEmpty)) {
        expect(progress[dependent.nodeId]!.status, NodeStatus.locked);
      }

      final startDay = DateTime(2026, 12, 27, 9, 0);
      for (var idx = 0; idx < nodes.length; idx++) {
        final node = nodes[idx];
        expect(
          progress[node.nodeId]!.status,
          isNot(NodeStatus.locked),
          reason: '$courseId ${node.nodeId} should be unlocked after prerequisites',
        );
        final day = startDay.add(Duration(days: idx));
        for (final lesson in node.lessons) {
          final outcome = fsrs.recordLessonCompletion(
            profile: profile,
            courseState: course,
            allNodes: nodes,
            currentProgress: progress,
            node: node,
            lesson: lesson,
            accuracyRate: 1.0,
            durationSeconds: 40,
            now: day,
          );
          profile = outcome.updatedProfile;
          course = outcome.updatedCourse;
          progress = outcome.updatedProgressByNode;
        }
        expect(progress[node.nodeId]!.status, NodeStatus.mastered);
        expect(progress[node.nodeId]!.crownLevel, 1);
      }

      final crownSummary = fsrs.computeCourseCrowns(progress.values);
      expect(crownSummary.totalNodeCrowns, nodes.length);
      expect(
        crownSummary.courseCrowns,
        nodes.length ~/ FsrsService.nodeCrownsPerCourseCrown,
      );
      expect(course.activeLearningDays, nodes.length);
      expect(course.courseXp, greaterThan(0));
    }
  });

  test('Word-bank accepts every declared alternate token sequence across all courses', () {
    for (final catEntry in _availableCatalogCourses()) {
      final manifest = CourseManifest.fromJson(
        jsonDecode(File('courses/${catEntry.manifestPath}').readAsStringSync())
            as Map<String, dynamic>,
      );

      var checkedAlternateSequences = 0;
      for (final nodeEntry in manifest.allNodes) {
        final node = CourseNode.fromJson(
          jsonDecode(
            File('courses/${catEntry.courseId}/${nodeEntry.file}')
                .readAsStringSync(),
          ) as Map<String, dynamic>,
        );
        for (final lesson in node.lessons) {
          for (final screen in lesson.screens) {
            if (screen.screenType != 'EXERCISE_WORD_BANK' ||
                screen.acceptableTokenSequences.length < 2) {
              continue;
            }
            final engine = LessonSessionEngine(
              screens: [screen],
              mistakeConfig: node.mistakeLoopConfig,
            );
            for (final seq in screen.acceptableTokenSequences) {
              final tokens = [
                for (final id in seq)
                  screen.tokens.firstWhere((t) => t.id == id),
              ];
              expect(
                engine.submitWordBank(screen, tokens).isCorrect,
                isTrue,
                reason: 'Alternate token sequence failed on ${screen.screenId}',
              );
              checkedAlternateSequences++;
            }
          }
        }
      }
      expect(checkedAlternateSequences, greaterThan(0));
    }
  });

  testWidgets('MainShellScreen mounts the first available course pack in Hive and launches lesson 01', (tester) async {
    PackageInfo.setMockInitialValues(
      appName: 'Platypus',
      packageName: 'ytfl.platypus.app',
      version: '0.4.0',
      buildNumber: '4',
      buildSignature: '',
    );

    final catEntry = _availableCatalogCourses().first;
    final courseId = catEntry.courseId;
    late CourseManifest manifest;
    late CourseNode firstNode;
    late Directory tempDir;
    late ProviderContainer container;

    await tester.runAsync(() async {
      tempDir = await Directory.systemTemp.createTemp('platypus_journey_test_');
      await HiveBoxes.init('${tempDir.path}/hive');
      await HiveBoxes.openCourseBoxes(courseId);

      final manifestMap = jsonDecode(
        File('courses/${catEntry.manifestPath}').readAsStringSync(),
      ) as Map<String, dynamic>;
      manifest = CourseManifest.fromJson(manifestMap);

      final romFile = manifest.latinSubtextConfig.romanizerFile;
      if (romFile != null && romFile.isNotEmpty) {
        final f = File('courses/$courseId/$romFile');
        if (f.existsSync()) {
          await HiveBoxes.courseNodesBox(courseId).put(
            CoursePackService.romanizerHiveKey,
            jsonDecode(f.readAsStringSync()) as Map<String, dynamic>,
          );
        }
      }

      for (var i = 0; i < manifest.allNodes.length; i++) {
        final nodeEntry = manifest.allNodes[i];
        final nodeMap = jsonDecode(
          File('courses/$courseId/${nodeEntry.file}').readAsStringSync(),
        ) as Map<String, dynamic>;
        await HiveBoxes.courseNodesBox(courseId).put(nodeEntry.nodeId, nodeMap);
        if (i == 0) {
          firstNode = CourseNode.fromJson(nodeMap);
        }
      }

      await HiveBoxes.installedCoursesBox.put(
        courseId,
        InstalledCourseState(
          courseId: courseId,
          courseVersion: manifest.courseVersion,
          installedAtIso: '2026-12-27T00:00:00Z',
          manifestJson: manifestMap,
        ).toMap(),
      );
      await HiveBoxes.userProfileBox.put(
        HiveBoxes.profileDocKey,
        UserProfile(
          displayName: 'Course Tester',
          hasSetUsername: true,
          activeCourseId: courseId,
        ).toMap(),
      );

      final catalog = File('courses/catalog.json').readAsStringSync();
      final client = MockClient((req) async => http.Response.bytes(
            utf8.encode(catalog),
            200,
            headers: {'content-type': 'application/json; charset=utf-8'},
          ));
      container = ProviderContainer(
        overrides: [
          coursePackServiceProvider.overrideWithValue(
            CoursePackService(
              client: client,
              documentsDirProvider: () async =>
                  Directory('${tempDir.path}/docs'),
            ),
          ),
        ],
      );
      container.read(platypusProvider);
      while (container.read(platypusProvider).isLoading) {
        await Future<void>.delayed(const Duration(milliseconds: 30));
      }
    });

    try {
      await tester.pumpWidget(
        UncontrolledProviderScope(
          container: container,
          child: MaterialApp(
            theme: PlatypusTheme.dark(),
            home: const MainShellScreen(),
          ),
        ),
      );
      await tester.pump();
      await tester.pump(const Duration(milliseconds: 250));

      final state = container.read(platypusProvider);
      expect(state.activeNodes, hasLength(catEntry.totalNodes));
      if (manifest.latinSubtextConfig.romanizerFile != null) {
        expect(state.activeRomanizer, isNotNull);
        expect(state.activeRomanizer!.isEmpty, isFalse);
      }

      // Open the first level defined in the course manifest
      final firstLevelTitle = manifest.levels.first.title;
      expect(find.text(firstLevelTitle), findsOneWidget);
      await tester.tap(find.text(firstLevelTitle));
      await tester.pump();
      await tester.pump(const Duration(milliseconds: 250));

      expect(find.text(firstNode.title), findsOneWidget);
      expect(find.textContaining('Unit 1:'), findsOneWidget);

      // Launch node 01 dynamically and step through passive screens to the first exercise
      await tester.tap(find.text('01'));
      await tester.pump();
      await tester.pump(const Duration(milliseconds: 350));

      final firstLesson = firstNode.lessons.first;
      final firstPassiveCount = firstLesson.screens
          .takeWhile((s) =>
              s.screenType == 'VOCAB_INTRO' ||
              s.screenType == 'SYNTAX_FORMULA' ||
              s.screenType == 'SYNTAX_CARD')
          .length;
      for (var i = 0; i < firstPassiveCount; i++) {
        expect(find.text('Continue'), findsOneWidget);
        await tester.tap(find.text('Continue'));
        await tester.pump();
        await tester.pump(const Duration(milliseconds: 100));
      }
      final firstExercise = firstLesson.screens[firstPassiveCount];
      if (firstExercise.prompt != null) {
        expect(find.text(firstExercise.prompt!), findsOneWidget);
      }
    } finally {
      container.dispose();
      await tester.runAsync(() async {
        await HiveBoxes.resetForTesting();
        if (await tempDir.exists()) {
          await tempDir.delete(recursive: true);
        }
      });
    }
  });
}
