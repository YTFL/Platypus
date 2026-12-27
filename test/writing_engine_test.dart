import 'dart:convert';
import 'dart:io';

import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:platypus/core/theme/platypus_theme.dart';
import 'package:platypus/core/writing/stroke_evaluator.dart';
import 'package:platypus/core/writing/svg_stroke_parser.dart';
import 'package:platypus/features/writing/stroke_canvas.dart';
import 'package:platypus/features/writing/writing_practice_screen.dart';
import 'package:platypus/models/writing_stroke.dart';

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

  testWidgets('WritingPracticeScreen renders StrokeCanvas and Trace/Recall controls', (tester) async {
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
            locale: 'ja-JP',
          ),
        ),
      ),
    );
    await tester.pump();

    expect(find.byType(StrokeCanvas), findsOneWidget);
    expect(find.text('Trace'), findsOneWidget);
    expect(find.text('Recall'), findsOneWidget);
    expect(find.text('Animate'), findsOneWidget);
    expect(find.text('Clear'), findsOneWidget);

    // Switching to Recall reveals the Hint button.
    await tester.tap(find.text('Recall'));
    await tester.pump();
    expect(find.text('Hint'), findsOneWidget);
  });
}
