import 'dart:convert';
import 'dart:io';

import 'package:flutter_test/flutter_test.dart';
import 'package:platypus/core/languages/language_adapter.dart';
import 'package:platypus/core/languages/romanizer.dart';
import 'package:platypus/features/lesson/lesson_evaluator.dart';
import 'package:platypus/models/course_node.dart';
import 'package:platypus/models/user_progress.dart';
import 'package:platypus/services/fsrs_service.dart';

void main() {
  test('LessonSessionEngine enforces 3-strike mistake loop & word-bank evaluation', () {
    final nodeJson = jsonDecode(
      File('courses/japanese/n5/node_N5_01.json').readAsStringSync(),
    ) as Map<String, dynamic>;
    final node = CourseNode.fromJson(nodeJson);

    final mcScreen = node.lessons[0].screens.firstWhere(
      (s) => s.screenType == 'EXERCISE_MULTIPLE_CHOICE',
    );
    final wrongOpt = mcScreen.options.firstWhere(
      (o) => o != mcScreen.correctAnswer,
    );
    final wbScreen = node.lessons[2].screens.firstWhere(
      (s) => s.screenType == 'EXERCISE_WORD_BANK',
    );

    final engine = LessonSessionEngine(
      screens: [mcScreen, wbScreen],
      mistakeConfig: node.mistakeLoopConfig,
    );

    // Wrong option requeues without a 3-strike hint or solution reveal.
    final eval1 = engine.submitOption(mcScreen, wrongOpt);
    expect(eval1.isCorrect, isFalse);
    expect(eval1.feedbackTitle, 'Incorrect');
    expect(eval1.shouldRequeue, isTrue);
    expect(eval1.hintText, isNull);
    expect(eval1.revealedSolution, isNull);
    engine.continueAfterEvaluation(eval1);
    expect(engine.totalCards, 3);

    // Word bank: match first acceptable token sequence.
    final acceptedIds = wbScreen.acceptableTokenSequences.first;
    final chosenTokens = [
      for (final id in acceptedIds)
        wbScreen.tokens.firstWhere((t) => t.id == id),
    ];
    final wbEval = engine.submitWordBank(wbScreen, chosenTokens);
    expect(wbEval.isCorrect, isTrue);
    engine.continueAfterEvaluation(wbEval);

    // Repeated wrong attempts still show Incorrect without revealing hints/solution.
    final eval2 = engine.submitOption(mcScreen, wrongOpt);
    expect(eval2.hintText, isNull);
    expect(eval2.revealedSolution, isNull);
    engine.continueAfterEvaluation(eval2);

    final eval3 = engine.submitOption(mcScreen, wrongOpt);
    expect(eval3.hintText, isNull);
    expect(eval3.revealedSolution, isNull);
  });

  test('LessonSessionEngine.submitWordBank accepts affirmative sentences with or without desu', () {
    const screen = ScreenItem(
      screenId: 'TEST-WB-DESU',
      screenType: 'EXERCISE_WORD_BANK',
      tokens: [
        WordBankToken(id: 't1', text: 'わたし'),
        WordBankToken(id: 't2', text: 'は'),
        WordBankToken(id: 't3', text: 'あめりかじん'),
        WordBankToken(id: 't4', text: 'です'),
      ],
      acceptableTokenSequences: [
        ['t1', 't2', 't3', 't4'],
      ],
      acceptableAnswers: ['わたしはあめりかじんです。'],
    );

    final engine = LessonSessionEngine(
      screens: [screen],
      mistakeConfig: const MistakeLoopConfig(
        solutionRevealStrikeThreshold: 3,
        showHintOnStrikes1And2: false,
        showDiagnosticOnStrikes1And2: false,
        requeueOnError: true,
        requeueAfterSolutionReveal: true,
        incrementWordAccuracyIfRevealed: false,
      ),
    );

    expect(
      engine.submitWordBank(screen, screen.tokens).isCorrect,
      isTrue,
    );
    expect(
      engine.submitWordBank(screen, screen.tokens.sublist(0, 3)).isCorrect,
      isTrue,
    );
  });

  test('FsrsService increments Active Learning Days once per day & awards 1 Course Crown per 5 Node Crowns', () {
    final fsrs = const FsrsService();
    final nodes = <CourseNode>[];
    for (var i = 1; i <= 6; i++) {
      final padded = i.toString().padLeft(2, '0');
      final decoded = jsonDecode(
        File('courses/japanese/n5/node_N5_$padded.json').readAsStringSync(),
      ) as Map<String, dynamic>;
      nodes.add(CourseNode.fromJson(decoded));
    }

    var profile = const UserProfile();
    var course = const InstalledCourseState(
      courseId: 'japanese',
      courseVersion: '0.1.0',
      installedAtIso: '2026-12-12T00:00:00Z',
    );
    var progress = fsrs.syncPrerequisites(
      courseId: 'japanese',
      nodes: nodes,
      existing: const {},
    );

    expect(progress['N5-NODE-01']!.status, NodeStatus.available);
    expect(progress['N5-NODE-02']!.status, NodeStatus.locked);

    final day1 = DateTime(2026, 12, 12, 9, 0);
    final day1Evening = DateTime(2026, 12, 12, 20, 0);
    // Skipped day 2 (2026-12-13) intentionally to prove Active Days never reset!
    final day3 = DateTime(2026, 12, 14, 10, 0);

    // Complete all 5 lessons of Node 1 on Day 1 -> activeLearningDays must stay 1.
    for (var lessonIdx = 0; lessonIdx < 5; lessonIdx++) {
      final outcome = fsrs.recordLessonCompletion(
        profile: profile,
        courseState: course,
        allNodes: nodes,
        currentProgress: progress,
        node: nodes[0],
        lesson: nodes[0].lessons[lessonIdx],
        accuracyRate: 1.0,
        durationSeconds: 45,
        now: lessonIdx == 0 ? day1 : day1Evening,
      );
      profile = outcome.updatedProfile;
      course = outcome.updatedCourse;
      progress = outcome.updatedProgressByNode;
    }

    expect(course.activeLearningDays, 1);
    expect(profile.totalActiveLearningDays, 1);
    expect(progress['N5-NODE-01']!.status, NodeStatus.mastered);
    expect(progress['N5-NODE-01']!.crownLevel, 1);
    expect(progress['N5-NODE-02']!.status, NodeStatus.available);

    // Complete Nodes 2..5 on Day 3 (after skipping a day) -> Active Days becomes 2, Course Crowns becomes 1.
    for (var nodeIdx = 1; nodeIdx < 5; nodeIdx++) {
      for (final lesson in nodes[nodeIdx].lessons) {
        final outcome = fsrs.recordLessonCompletion(
          profile: profile,
          courseState: course,
          allNodes: nodes,
          currentProgress: progress,
          node: nodes[nodeIdx],
          lesson: lesson,
          accuracyRate: 1.0,
          durationSeconds: 30,
          now: day3,
        );
        profile = outcome.updatedProfile;
        course = outcome.updatedCourse;
        progress = outcome.updatedProgressByNode;
      }
    }

    expect(course.activeLearningDays, 2);
    final crownSummary = fsrs.computeCourseCrowns(progress.values);
    expect(crownSummary.totalNodeCrowns, 5);
    expect(crownSummary.courseCrowns, 1);
    expect(crownSummary.progressTowardNext, 0);
    expect(progress['N5-NODE-06']!.status, NodeStatus.available);
  });

  test('JapaneseLanguageAdapter.optionSubtext resolves romaji via pack romanizer.json', () {
    final nodeJson = jsonDecode(
      File('courses/japanese/n5/node_N5_01.json').readAsStringSync(),
    ) as Map<String, dynamic>;
    final node = CourseNode.fromJson(nodeJson);
    final mcScreen = node.lessons[0].screens.firstWhere(
      (s) => s.screenType == 'EXERCISE_MULTIPLE_CHOICE',
    );
    final romanizer = Romanizer.fromJson(
      jsonDecode(File('courses/japanese/romanizer.json').readAsStringSync())
          as Map<String, dynamic>,
    );
    final adapter = JapaneseLanguageAdapter(romanizer: romanizer);

    for (final option in mcScreen.options) {
      final romaji = adapter.optionSubtext(
        option,
        screen: mcScreen,
        node: node,
        showSubtext: true,
      );
      expect(romaji, isNotNull);
      expect(romaji, isNotEmpty);
      expect(romaji, isNot(contains(RegExp(r'[\u3040-\u30ff]'))));
    }

    expect(
      adapter.optionSubtext(
        mcScreen.options.first,
        screen: mcScreen,
        node: node,
        showSubtext: false,
      ),
      isNull,
    );
  });

  test('General Romanizer segments Japanese from JSON and works for any other language', () {
    final jpRomanizer = Romanizer.fromJson(
      jsonDecode(File('courses/japanese/romanizer.json').readAsStringSync())
          as Map<String, dynamic>,
    );
    final segments = jpRomanizer.segmentForRuby('せんせいはがくせい [___] 。');
    expect(
      segments.map((s) => '${s.text}:${s.ruby ?? ''}').toList(),
      [
        'せ:se',
        'ん:n',
        'せ:se',
        'い:i',
        'は:wa',
        'が:ga',
        'く:ku',
        'せ:se',
        'い:i',
        ' :',
        '[___]:',
        ' :',
        '。:',
      ],
    );

    final haiSegments = jpRomanizer.segmentForRuby('はい');
    expect(
      haiSegments.map((s) => '${s.text}:${s.ruby ?? ''}').toList(),
      ['は:ha', 'い:i'],
    );
    expect(
      jpRomanizer.segmentForRuby('僕').map((s) => '${s.text}:${s.ruby ?? ''}').toList(),
      ['僕:boku'],
    );
    expect(
      jpRomanizer.segmentForRuby('俺').map((s) => '${s.text}:${s.ruby ?? ''}').toList(),
      ['俺:ore'],
    );

    // Same engine handles any non-Japanese script purely via JSON rules!
    final sampleGeneric = Romanizer.fromJson({
      'schema_version': '1.0.0',
      'course_id': 'korean',
      'char_map': {'한': 'han', '글': 'geul'},
      'word_overrides': {'안녕': 'annyeong'},
    });
    expect(
      sampleGeneric
          .segmentForRuby('안녕 한글')
          .map((s) => '${s.text}:${s.ruby ?? ''}')
          .toList(),
      ['안녕:annyeong', ' :', '한:han', '글:geul'],
    );
  });
}
