import 'dart:convert';
import 'dart:io';

import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:hive/hive.dart';
import 'package:http/http.dart' as http;
import 'package:http/testing.dart';
import 'package:package_info_plus/package_info_plus.dart';
import 'package:platypus/core/storage/hive_boxes.dart';
import 'package:platypus/core/theme/platypus_theme.dart';
import 'package:platypus/features/lesson/chat_conversation_screen.dart';
import 'package:platypus/models/course_node.dart';
import 'package:platypus/models/user_progress.dart';
import 'package:platypus/providers/app_providers.dart';
import 'package:platypus/services/course_pack_service.dart';

void main() {
  testWidgets(
      'ChatConversationScreen supports wrong feedback, branching replies, translation toggle, completion, and Active Learning Days',
      (tester) async {
    PackageInfo.setMockInitialValues(
      appName: 'Platypus',
      packageName: 'ytfl.platypus.app',
      version: '0.5.0',
      buildNumber: '5',
      buildSignature: '',
    );

    const courseId = 'japanese';
    late Directory tempDir;
    late CourseNode labNode;
    late ProviderContainer container;

    await tester.runAsync(() async {
      tempDir = await Directory.systemTemp.createTemp('platypus_chat_test_');
      await HiveBoxes.init('${tempDir.path}/hive');
      await HiveBoxes.openCourseBoxes(courseId);

      final manifestMap = jsonDecode(
        File('courses/japanese/course.json').readAsStringSync(),
      ) as Map<String, dynamic>;
      final romMap = jsonDecode(
        File('courses/japanese/romanizer.json').readAsStringSync(),
      ) as Map<String, dynamic>;
      final nodeMap = jsonDecode(
        File('courses/japanese/n5/node_N5_05.json').readAsStringSync(),
      ) as Map<String, dynamic>;
      labNode = CourseNode.fromJson(nodeMap);

      await HiveBoxes.courseNodesBox(courseId).put(
        CoursePackService.romanizerHiveKey,
        romMap,
      );
      await HiveBoxes.courseNodesBox(courseId).put(labNode.nodeId, nodeMap);
      await HiveBoxes.installedCoursesBox.put(
        courseId,
        InstalledCourseState(
          courseId: courseId,
          courseVersion: '2.0.0',
          installedAtIso: '2026-12-27T00:00:00Z',
          manifestJson: manifestMap,
        ).toMap(),
      );
      await HiveBoxes.userProfileBox.put(
        HiveBoxes.profileDocKey,
        const UserProfile(
          displayName: 'Chat Tester',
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

    addTearDown(() async {
      container.dispose();
      await Hive.close();
      if (tempDir.existsSync()) {
        tempDir.deleteSync(recursive: true);
      }
    });

    final firstChatLesson = labNode.lessons.first;
    final chat = firstChatLesson.conversationChat!;
    final startTurn = chat.turns[chat.startTurnId]!;
    final wrongOpt = startTurn.options.firstWhere((o) => !o.isCorrect);
    final correctOpt = startTurn.options.firstWhere((o) => o.isCorrect);

    await tester.pumpWidget(
      UncontrolledProviderScope(
        container: container,
        child: MaterialApp(
          theme: PlatypusTheme.dark(),
          home: ChatConversationScreen(
            node: labNode,
            lesson: firstChatLesson,
          ),
        ),
      ),
    );
    await tester.pump();

    // Partner name & prompt shown
    expect(find.text(chat.partnerName), findsOneWidget);
    expect(find.text(startTurn.prompt!), findsOneWidget);

    // Toggle translation on first partner message
    final translateBtn = find.byKey(const Key('chat_translate_0'));
    await tester.ensureVisible(translateBtn);
    await tester.pump();
    await tester.tap(translateBtn);
    await tester.pump();
    expect(find.text(startTurn.messages.first.translation!), findsOneWidget);

    // Tap a wrong reply -> diagnostic feedback shows, conversation does NOT finish
    final wrongTile = find.byKey(Key('chat_opt_${wrongOpt.id}'));
    await tester.ensureVisible(wrongTile);
    await tester.pump();
    await tester.tap(wrongTile);
    await tester.pump();
    expect(find.text(wrongOpt.feedback!), findsOneWidget);
    expect(find.text('Conversation Complete'), findsNothing);

    // Tap a valid reply -> advances into its branch
    final correctTile = find.byKey(Key('chat_opt_${correctOpt.id}'));
    await tester.ensureVisible(correctTile);
    await tester.pump();
    await tester.tap(correctTile);
    await tester.pump(const Duration(milliseconds: 500));

    // Walk remaining turns via valid options until summary appears
    var nextId = correctOpt.nextTurnId!;
    var guard = 0;
    while (!chat.turns[nextId]!.isEnd && guard < 10) {
      guard++;
      final t = chat.turns[nextId]!;
      final opt = t.options.firstWhere((o) => o.isCorrect);
      final tile = find.byKey(Key('chat_opt_${opt.id}'));
      await tester.ensureVisible(tile);
      await tester.pump();
      await tester.tap(tile);
      await tester.pump(const Duration(milliseconds: 500));
      nextId = opt.nextTurnId!;
    }

    // Let async Hive save inside completeLesson finish in real async zone
    await tester.runAsync(() => Future<void>.delayed(const Duration(milliseconds: 120)));
    for (var i = 0; i < 8; i++) {
      await tester.pump(const Duration(milliseconds: 100));
    }
    expect(find.text('Conversation Complete', skipOffstage: false), findsOneWidget);
    await tester.ensureVisible(find.text('Conversation Complete', skipOffstage: false));
    await tester.pump();
    expect(find.text('Conversation Complete'), findsOneWidget);
    // First turn had 1 wrong attempt -> accuracy < 100%
    expect(find.text('100%'), findsNothing);
    expect(find.text('Next Conversation', skipOffstage: false), findsOneWidget);
    expect(find.text('Try Another Branch', skipOffstage: false), findsOneWidget);

    // Verify Active Learning Days incremented & lesson 1 marked completed
    final state = container.read(platypusProvider);
    expect(state.installedCourses[courseId]?.activeLearningDays, 1);
    expect(
      state.activeProgress[labNode.nodeId]?.completedLessons,
      contains(1),
    );
  });
}
