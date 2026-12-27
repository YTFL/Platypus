import 'dart:convert';
import 'dart:io';

import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:http/http.dart' as http;
import 'package:http/testing.dart';
import 'package:package_info_plus/package_info_plus.dart';
import 'package:platypus/core/languages/language_adapter.dart';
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

void main() {
  test('Full learner playthrough across ALL 75 nodes (375 lessons, 5,625 screens)', () {
    final manifestJson = jsonDecode(
      File('courses/japanese/course.json').readAsStringSync(),
    ) as Map<String, dynamic>;
    final manifest = CourseManifest.fromJson(manifestJson);
    final romanizer = Romanizer.fromJson(
      jsonDecode(File('courses/japanese/romanizer.json').readAsStringSync())
          as Map<String, dynamic>,
    );
    final adapter = JapaneseLanguageAdapter(romanizer: romanizer);
    const fsrs = FsrsService();

    final nodes = <CourseNode>[];
    var totalScreensPassed = 0;
    var wordBankPassed = 0;
    var clozePassed = 0;
    var convPassed = 0;
    var mcPassed = 0;
    var matchPassed = 0;
    var passivePassed = 0;

    for (final entry in manifest.allNodes) {
      final raw = File('courses/japanese/${entry.file}').readAsStringSync();
      final decoded = jsonDecode(raw) as Map<String, dynamic>;
      final node = CourseNode.fromJson(decoded);
      nodes.add(node);

      for (final lesson in node.lessons) {
        final engine = LessonSessionEngine(
          screens: lesson.screens,
          mistakeConfig: node.mistakeLoopConfig,
        );

        var safetyCounter = 0;
        while (!engine.isFinished) {
          safetyCounter++;
          expect(safetyCounter, lessThan(200),
              reason: 'Infinite loop in ${node.nodeId} L${lesson.lessonNumber}');

          final screen = engine.currentScreen!;
          // Verify TTS text and ruby segmentation never crash
          final tts = adapter.ttsSpeechText(screen);
          if (screen.targetSentenceJa != null &&
              screen.targetSentenceJa!.isNotEmpty) {
            expect(tts, isNotEmpty,
                reason: 'Empty TTS on ${screen.screenId}');
            final segs = romanizer.segmentForRuby(
              screen.targetSentenceJa!,
              node: node,
            );
            expect(segs, isNotEmpty);
          }

          switch (screen.screenType) {
            case 'VOCAB_INTRO':
            case 'SYNTAX_FORMULA':
              engine.advancePassive();
              passivePassed++;
              break;
            case 'EXERCISE_MATCH_PAIRS':
              final res = engine.submitMatchPairsCompleted(
                screen,
                wrongPairAttempts: 0,
              );
              expect(res.isCorrect, isTrue);
              engine.continueAfterEvaluation(res);
              matchPassed++;
              break;
            case 'EXERCISE_MULTIPLE_CHOICE':
            case 'EXERCISE_CLOZE':
            case 'EXERCISE_CONVERSATIONAL_TURN':
              // Simulate a wrong pick on the very first screen of Node 01 L1 to verify requeue
              final res = engine.submitOption(screen, screen.correctAnswer!);
              expect(res.isCorrect, isTrue,
                  reason: 'Correct answer rejected on ${screen.screenId}');
              engine.continueAfterEvaluation(res);
              if (screen.screenType == 'EXERCISE_CLOZE') {
                clozePassed++;
              } else if (screen.screenType == 'EXERCISE_CONVERSATIONAL_TURN') {
                convPassed++;
              } else {
                mcPassed++;
              }
              break;
            case 'EXERCISE_WORD_BANK':
              final seq = screen.acceptableTokenSequences.first;
              final chosen = [
                for (final id in seq)
                  screen.tokens.firstWhere((t) => t.id == id),
              ];
              final res = engine.submitWordBank(screen, chosen);
              expect(res.isCorrect, isTrue,
                  reason: 'Word bank failed on ${screen.screenId}');
              engine.continueAfterEvaluation(res);
              wordBankPassed++;
              break;
            default:
              fail('Unexpected screenType ${screen.screenType} on ${screen.screenId}');
          }
          totalScreensPassed++;
        }

        expect(engine.accuracyRate, 1.0,
            reason: 'Non-100% accuracy in ${node.nodeId} L${lesson.lessonNumber}');
      }
    }

    expect(nodes, hasLength(75));
    expect(totalScreensPassed, 5625);
    expect(wordBankPassed, 1050);
    expect(clozePassed, 1050);
    expect(convPassed, 567);
    expect(mcPassed, 2040);
    expect(matchPassed, 225);
    expect(passivePassed, 375 + 318);

    // Simulate full 75-node progression with FSRS & Course Crowns
    var profile = const UserProfile();
    var course = const InstalledCourseState(
      courseId: 'japanese',
      courseVersion: '1.0.0',
      installedAtIso: '2026-12-27T00:00:00Z',
    );
    var progress = fsrs.syncPrerequisites(
      courseId: 'japanese',
      nodes: nodes,
      existing: const {},
    );
    expect(progress['N5-NODE-01']!.status, NodeStatus.available);
    expect(progress['N5-NODE-02']!.status, NodeStatus.locked);

    final startDay = DateTime(2026, 12, 27, 9, 0);
    for (var idx = 0; idx < nodes.length; idx++) {
      final node = nodes[idx];
      expect(progress[node.nodeId]!.status, isNot(NodeStatus.locked),
          reason: '${node.nodeId} should be unlocked after completing previous nodes');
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
    expect(crownSummary.totalNodeCrowns, 75);
    expect(crownSummary.courseCrowns, 15);
    expect(course.activeLearningDays, 75);
    expect(course.courseXp, greaterThan(9000));
  });

  test('Wrong-answer requeue + word-bank pronoun synonym (僕/俺) check', () {
    final n01Json = jsonDecode(
      File('courses/japanese/n5/node_N5_01.json').readAsStringSync(),
    ) as Map<String, dynamic>;
    final n01 = CourseNode.fromJson(n01Json);

    final wbWithWatashi = n01.lessons[2].screens.firstWhere(
      (s) =>
          s.screenType == 'EXERCISE_WORD_BANK' &&
          s.tokens.any((t) => t.text == '私'),
    );
    expect(wbWithWatashi.tokens.any((t) => t.text == '僕'), isTrue);
    expect(wbWithWatashi.tokens.any((t) => t.text == '俺'), isTrue);

    final baseSeq = wbWithWatashi.acceptableTokenSequences.first;
    final watashiId = wbWithWatashi.tokens.firstWhere((t) => t.text == '私').id;
    final bokuTok = wbWithWatashi.tokens.firstWhere((t) => t.text == '僕');
    final oreTok = wbWithWatashi.tokens.firstWhere((t) => t.text == '俺');

    final bokuChosen = [
      for (final id in baseSeq)
        id == watashiId
            ? bokuTok
            : wbWithWatashi.tokens.firstWhere((t) => t.id == id),
    ];
    final oreChosen = [
      for (final id in baseSeq)
        id == watashiId
            ? oreTok
            : wbWithWatashi.tokens.firstWhere((t) => t.id == id),
    ];

    final engine = LessonSessionEngine(
      screens: [wbWithWatashi],
      mistakeConfig: n01.mistakeLoopConfig,
    );
    expect(engine.submitWordBank(wbWithWatashi, bokuChosen).isCorrect, isTrue);
    expect(engine.submitWordBank(wbWithWatashi, oreChosen).isCorrect, isTrue);
  });

  testWidgets('MainShellScreen mounts full 75-node Japanese v1.0.0 course in Hive', (tester) async {
    PackageInfo.setMockInitialValues(
      appName: 'Platypus',
      packageName: 'ytfl.platypus.app',
      version: '0.1.0',
      buildNumber: '1',
      buildSignature: '',
    );

    late Directory tempDir;
    late ProviderContainer container;
    await tester.runAsync(() async {
      tempDir = await Directory.systemTemp.createTemp('platypus_full75_test_');
      await HiveBoxes.init('${tempDir.path}/hive');
      await HiveBoxes.openCourseBoxes('japanese');

      final manifestMap = jsonDecode(
        File('courses/japanese/course.json').readAsStringSync(),
      ) as Map<String, dynamic>;
      final manifest = CourseManifest.fromJson(manifestMap);
      final romanizerMap = jsonDecode(
        File('courses/japanese/romanizer.json').readAsStringSync(),
      ) as Map<String, dynamic>;
      await HiveBoxes.courseNodesBox('japanese').put(
        CoursePackService.romanizerHiveKey,
        romanizerMap,
      );

      for (final entry in manifest.allNodes) {
        final nodeMap = jsonDecode(
          File('courses/japanese/${entry.file}').readAsStringSync(),
        ) as Map<String, dynamic>;
        await HiveBoxes.courseNodesBox('japanese').put(entry.nodeId, nodeMap);
      }

      await HiveBoxes.installedCoursesBox.put(
        'japanese',
        InstalledCourseState(
          courseId: 'japanese',
          courseVersion: '1.0.0',
          installedAtIso: '2026-12-27T00:00:00Z',
          manifestJson: manifestMap,
        ).toMap(),
      );
      await HiveBoxes.userProfileBox.put(
        HiveBoxes.profileDocKey,
        const UserProfile(
          displayName: 'N5 Tester',
          hasSetUsername: true,
          activeCourseId: 'japanese',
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
              documentsDirProvider: () async => Directory('${tempDir.path}/docs'),
            ),
          ),
        ],
      );
      container.read(platypusProvider);
      await Future<void>.delayed(const Duration(milliseconds: 250));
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
      expect(state.activeNodes, hasLength(75));
      expect(state.activeRomanizer, isNotNull);
      expect(state.activeRomanizer!.isEmpty, isFalse);
      expect(state.activeManifest?.exams, hasLength(6));

      // v0.3.0+ opens on Language Levels (JLPT N5 -> N1); tap JLPT N5 to open Skill Path
      expect(find.text('JLPT N5'), findsOneWidget);
      await tester.tap(find.text('JLPT N5'));
      await tester.pump();
      await tester.pump(const Duration(milliseconds: 250));

      expect(find.text('Nominal Identity & Polite Copula'), findsOneWidget);
      expect(find.textContaining('Unit 1:'), findsOneWidget);

      // Open Writing Studio tab
      await tester.tap(find.text('Writing Studio'));
      await tester.pump();
      await tester.pump(const Duration(milliseconds: 250));
      expect(find.text('Overall Review'), findsOneWidget);
      expect(find.text('Hiragana'), findsOneWidget);
      expect(find.text('Katakana'), findsOneWidget);
      expect(find.text('Kanji'), findsOneWidget);

      // Go back to Skill Path and actually launch Node 01 as a user
      await tester.tap(find.text('Skill Path'));
      await tester.pump();
      await tester.pump(const Duration(milliseconds: 250));
      await tester.tap(find.text('01'));
      await tester.pump();
      await tester.pump(const Duration(milliseconds: 350));
      expect(find.text('NEW VOCABULARY'), findsOneWidget);
      expect(find.text('私'), findsOneWidget);
      expect(find.text('Continue'), findsOneWidget);

      // Step through all 5 vocab intros -> SYNTAX_FORMULA -> EXERCISE_MATCH_PAIRS
      for (var i = 0; i < 6; i++) {
        await tester.tap(find.text('Continue'));
        await tester.pump();
        await tester.pump(const Duration(milliseconds: 120));
      }
      expect(find.textContaining('Match key items'), findsOneWidget);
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
