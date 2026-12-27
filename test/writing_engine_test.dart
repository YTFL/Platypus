import 'dart:convert';
import 'dart:io';

import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:platypus/core/theme/platypus_theme.dart';
import 'package:platypus/core/writing/stroke_evaluator.dart';
import 'package:platypus/core/writing/svg_stroke_parser.dart';
import 'package:platypus/core/storage/hive_boxes.dart';
import 'package:platypus/features/home/main_shell_screen.dart';
import 'package:platypus/features/writing/writing_exercise_generator.dart';
import 'package:platypus/features/writing/writing_practice_screen.dart';
import 'package:platypus/models/course_manifest.dart';
import 'package:platypus/models/user_progress.dart';
import 'package:platypus/models/writing_stroke.dart';
import 'package:platypus/providers/app_providers.dart';
import 'package:platypus/services/course_pack_service.dart';
import 'package:platypus/services/native_tts_service.dart';
import 'package:http/http.dart' as http;
import 'package:http/testing.dart';
import 'package:package_info_plus/package_info_plus.dart';

void main() {
  test('Japanese split writing packs parse 104 Hiragana, 104 Katakana, and 35 Kanji', () {
    final hiraFile = File('courses/japanese/writing_hiragana.json');
    final kataFile = File('courses/japanese/writing_katakana.json');
    final kanjiFile = File('courses/japanese/writing_kanji.json');
    expect(hiraFile.existsSync(), isTrue);
    expect(kataFile.existsSync(), isTrue);
    expect(kanjiFile.existsSync(), isTrue);

    final hiraPack = WritingPack.fromJson(
      jsonDecode(hiraFile.readAsStringSync()) as Map<String, dynamic>,
    );
    final kataPack = WritingPack.fromJson(
      jsonDecode(kataFile.readAsStringSync()) as Map<String, dynamic>,
    );
    final kanjiPack = WritingPack.fromJson(
      jsonDecode(kanjiFile.readAsStringSync()) as Map<String, dynamic>,
    );

    expect(hiraPack.characters, hasLength(104));
    expect(hiraPack.characters.containsKey('じ'), isTrue);
    expect(hiraPack.characters.containsKey('しゃ'), isTrue);

    expect(kataPack.characters, hasLength(104));
    expect(kataPack.characters.containsKey('ジ'), isTrue);
    expect(kataPack.characters.containsKey('シャ'), isTrue);

    expect(kanjiPack.characters, hasLength(35));
    expect(kanjiPack.characters.containsKey('僕'), isTrue);
    expect(kanjiPack.characters.containsKey('俺'), isTrue);

    for (final pack in [hiraPack, kataPack, kanjiPack]) {
      for (final c in pack.characters.values) {
        expect(c.strokes, isNotEmpty, reason: '${c.char} missing strokes');
        expect(c.pronunciationHint, isNotEmpty,
            reason: '${c.char} missing pronunciation_hint');
        expect(c.exampleWords, isNotEmpty,
            reason: '${c.char} missing example_words');
        for (final d in c.strokes) {
          final path = SvgStrokeParser.parseNormalizedPath(d);
          expect(path.computeMetrics().isNotEmpty, isTrue,
              reason: '${c.char} has empty metric');
        }
      }
    }
  });

  test('StrokeEvaluator accepts accurate strokes and rejects backwards or wrong strokes', () {
    final decoded = jsonDecode(
      File('courses/japanese/writing_hiragana.json').readAsStringSync(),
    ) as Map<String, dynamic>;
    final pack = WritingPack.fromJson(decoded);
    final aHiragana = pack.characters['あ']!;
    final firstStroke = aHiragana.strokes.first;

    // Sample the true normalized path and scale onto a 300x300 canvas.
    const canvasSize = Size(300, 300);
    final path = SvgStrokeParser.parseScaledPath(
      firstStroke,
      canvasSize: canvasSize,
      viewBox: pack.viewBox,
    );
    final metric = path.computeMetrics().first;
    final goodPoints = [
      for (var i = 0; i <= 24; i++)
        metric.getTangentForOffset(metric.length * i / 24)!.position,
    ];

    final passEval = StrokeEvaluator.evaluate(
      userPointsCanvas: goodPoints,
      referenceSvgPath: firstStroke,
      canvasSize: canvasSize,
      viewBox: pack.viewBox,
    );
    expect(passEval.accepted, isTrue);
    expect(passEval.accuracy, greaterThan(0.8));

    // Reversed stroke direction must be rejected.
    final backwardsEval = StrokeEvaluator.evaluate(
      userPointsCanvas: goodPoints.reversed.toList(),
      referenceSvgPath: firstStroke,
      canvasSize: canvasSize,
      viewBox: pack.viewBox,
    );
    expect(backwardsEval.accepted, isFalse);

    // Wrong stroke order (drawing stroke 3 instead of stroke 1) must be rejected.
    final stroke3 = SvgStrokeParser.parseScaledPath(
      aHiragana.strokes[2],
      canvasSize: canvasSize,
      viewBox: pack.viewBox,
    );
    final m3 = stroke3.computeMetrics().first;
    final wrongOrderPoints = [
      for (var i = 0; i <= 24; i++)
        m3.getTangentForOffset(m3.length * i / 24)!.position,
    ];
    final wrongOrderEval = StrokeEvaluator.evaluate(
      userPointsCanvas: wrongOrderPoints,
      referenceSvgPath: firstStroke,
      canvasSize: canvasSize,
      viewBox: pack.viewBox,
    );
    expect(wrongOrderEval.accepted, isFalse);

    // Tiny accidental tap must be rejected.
    final tapEval = StrokeEvaluator.evaluate(
      userPointsCanvas: const [Offset(50, 50), Offset(52, 51)],
      referenceSvgPath: firstStroke,
      canvasSize: canvasSize,
      viewBox: pack.viewBox,
    );
    expect(tapEval.accepted, isFalse);
  });

  test('WritingExerciseGenerator builds 15 writing-first exercises (1 intro, 5 recognition, 9 writing)', () {
    final decoded = jsonDecode(
      File('courses/japanese/writing_hiragana.json').readAsStringSync(),
    ) as Map<String, dynamic>;
    final pack = WritingPack.fromJson(decoded);
    final pool = pack.characters.values.toList();
    final aChar = pack.characters['あ']!;

    final lesson = WritingExerciseGenerator.buildCharacterLesson(
      target: aChar,
      pool: pool,
    );
    expect(lesson, hasLength(15));
    expect(lesson.first.kind, WritingExerciseKind.intro);
    expect(lesson.last.kind, WritingExerciseKind.recallWrite);

    final traceItems =
        lesson.where((e) => e.kind == WritingExerciseKind.traceWrite).toList();
    final recallItems =
        lesson.where((e) => e.kind == WritingExerciseKind.recallWrite).toList();
    final matchItems =
        lesson.where((e) => e.kind == WritingExerciseKind.matchPairs).toList();
    final mcItems = lesson
        .where((e) => e.kind == WritingExerciseKind.multipleChoice)
        .toList();

    expect(traceItems, hasLength(4));
    expect(recallItems, hasLength(5));
    expect(traceItems.length + recallItems.length, 9);
    expect(matchItems, hasLength(1));
    expect(mcItems, hasLength(4));

    // Writing neatness must NEVER count toward recognition accuracy.
    expect(lesson.first.countsTowardRecognition, isFalse);
    for (final w in [...traceItems, ...recallItems]) {
      expect(w.countsTowardRecognition, isFalse);
    }
    expect(lesson.where((e) => e.countsTowardRecognition), hasLength(5));

    // Verify TTS guard blocks English words & single Latin letters on non-Latin locales.
    expect(NativeTtsService.shouldSpeakForLocale('あ', 'ja-JP'), isTrue);
    expect(NativeTtsService.shouldSpeakForLocale('あさ', 'ja-JP'), isTrue);
    expect(NativeTtsService.shouldSpeakForLocale('a', 'ja-JP'), isFalse);
    expect(NativeTtsService.shouldSpeakForLocale('father', 'ja-JP'), isFalse);
    expect(NativeTtsService.shouldSpeakForLocale('Like "a" in "father"', 'ja-JP'), isFalse);
    expect(NativeTtsService.shouldSpeakForLocale('hola', 'es-ES'), isTrue);

    // Verify dynamic progress reflects recognition accuracy, not flat 100%.
    const highAcc = WritingProgress(
      courseId: 'japanese',
      char: 'あ',
      exercisesCompleted: 15,
      totalExercises: 15,
      recognitionCorrect: 9,
      recognitionTotal: 10,
    );
    expect(highAcc.recognitionAccuracy, closeTo(0.9, 0.001));
    expect(highAcc.completionRatio, closeTo(0.9, 0.001));
    expect(highAcc.isMastered, isTrue);

    const lowAcc = WritingProgress(
      courseId: 'japanese',
      char: 'あ',
      exercisesCompleted: 15,
      totalExercises: 15,
      recognitionCorrect: 6,
      recognitionTotal: 12,
    );
    expect(lowAcc.recognitionAccuracy, closeTo(0.5, 0.001));
    expect(lowAcc.completionRatio, closeTo(0.5, 0.001));
    expect(lowAcc.isMastered, isFalse);
  });

  testWidgets('WritingPracticeScreen opens with character intro, English cue, examples, and 15 steps', (tester) async {
    final decoded = jsonDecode(
      File('courses/japanese/writing_hiragana.json').readAsStringSync(),
    ) as Map<String, dynamic>;
    final pack = WritingPack.fromJson(decoded);
    final aChar = pack.characters['あ']!;

    await tester.pumpWidget(
      ProviderScope(
        child: MaterialApp(
          theme: PlatypusTheme.dark(),
          home: WritingPracticeScreen(
            characters: [aChar],
            allCharacters: pack.characters.values.toList(),
            locale: 'ja-JP',
          ),
        ),
      ),
    );
    await tester.pump();

    expect(find.text('1/15'), findsOneWidget);
    expect(find.text('あ'), findsOneWidget);
    expect(find.text('HOW IT SOUNDS'), findsOneWidget);
    expect(find.textContaining('father'), findsOneWidget);
    expect(find.text('EXAMPLE WORDS'), findsOneWidget);
    expect(find.text('あさ'), findsOneWidget);
    expect(find.text('Continue'), findsOneWidget);

    await tester.tap(find.text('Continue'));
    await tester.pump();
    expect(find.text('2/15'), findsOneWidget);
    expect(find.text('LISTEN & SPOT'), findsOneWidget);
  });

  testWidgets('Writing Studio increments Active Learning Days once/day & app restores last view', (tester) async {
    PackageInfo.setMockInitialValues(
      appName: 'Platypus',
      packageName: 'ytfl.platypus.app',
      version: '0.5.0',
      buildNumber: '5',
      buildSignature: '',
    );

    late Directory tempDir;
    late ProviderContainer container;
    await tester.runAsync(() async {
      tempDir = await Directory.systemTemp.createTemp('platypus_writing_days_');
      await HiveBoxes.init('${tempDir.path}/hive');
      await HiveBoxes.openCourseBoxes('japanese');

      final manifestMap = jsonDecode(
        File('courses/japanese/course.json').readAsStringSync(),
      ) as Map<String, dynamic>;
      final levelMap =
          (manifestMap['levels'] as List).first as Map<String, dynamic>;
      levelMap['nodes'] = [(levelMap['nodes'] as List).first];
      final node01 = jsonDecode(
        File('courses/japanese/n5/node_N5_01.json').readAsStringSync(),
      ) as Map<String, dynamic>;

      await HiveBoxes.courseNodesBox('japanese').put('N5-NODE-01', node01);
      await HiveBoxes.installedCoursesBox.put(
        'japanese',
        InstalledCourseState(
          courseId: 'japanese',
          courseVersion: '1.0.2',
          installedAtIso: '2026-12-27T00:00:00Z',
          manifestJson: manifestMap,
        ).toMap(),
      );
      await HiveBoxes.userProfileBox.put(
        HiveBoxes.profileDocKey,
        const UserProfile(
          displayName: 'Studio Tester',
          hasSetUsername: true,
          activeCourseId: 'japanese',
          lastActiveView: 'writing_studio',
          lastActiveLevelId: 'N5',
        ).toMap(),
      );

      final catalog = File('courses/catalog.json').readAsStringSync();
      final client = MockClient((_) async => http.Response.bytes(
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
        await Future<void>.delayed(const Duration(milliseconds: 25));
      }

      final day1 = DateTime(2026, 12, 27, 9, 0);
      final day1Later = DateTime(2026, 12, 27, 21, 0);
      final day2 = DateTime(2026, 12, 28, 10, 0);

      await container.read(platypusProvider.notifier).recordWritingSession(
            char: 'あ',
            exercisesCompleted: 15,
            totalExercises: 15,
            recognitionCorrect: 11,
            recognitionTotal: 12,
            traceCompleted: true,
            recallCompleted: true,
            now: day1,
          );
      expect(container.read(platypusProvider).activeCourseState!.activeLearningDays, 1);

      // Same day second writing session must NOT double-increment Active Days.
      await container.read(platypusProvider.notifier).recordWritingSession(
            char: 'い',
            exercisesCompleted: 15,
            totalExercises: 15,
            recognitionCorrect: 10,
            recognitionTotal: 12,
            traceCompleted: true,
            recallCompleted: true,
            now: day1Later,
          );
      expect(container.read(platypusProvider).activeCourseState!.activeLearningDays, 1);

      // Next day writing session increments Active Days to 2.
      await container.read(platypusProvider.notifier).recordWritingSession(
            char: 'う',
            exercisesCompleted: 15,
            totalExercises: 15,
            recognitionCorrect: 12,
            recognitionTotal: 12,
            traceCompleted: true,
            recallCompleted: true,
            now: day2,
          );
      expect(container.read(platypusProvider).activeCourseState!.activeLearningDays, 2);
      expect(container.read(platypusProvider).profile.totalActiveLearningDays, 2);

      // Verify manifest loaded cleanly
      expect(CourseManifest.fromJson(manifestMap).courseId, 'japanese');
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

      // Restored directly to Writing Studio because lastActiveView == 'writing_studio'
      expect(find.text('Overall Review'), findsOneWidget);
      expect(find.text('2'), findsWidgets);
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
