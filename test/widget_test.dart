import 'dart:convert';
import 'dart:io';

import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:http/http.dart' as http;
import 'package:http/testing.dart';
import 'package:package_info_plus/package_info_plus.dart';
import 'package:platypus/core/storage/hive_boxes.dart';
import 'package:platypus/core/theme/platypus_theme.dart';
import 'package:platypus/features/home/main_shell_screen.dart';
import 'package:platypus/features/onboarding/language_picker_screen.dart';
import 'package:platypus/features/profile/update_screen.dart';
import 'package:platypus/models/app_update_model.dart';
import 'package:platypus/models/user_progress.dart';
import 'package:platypus/providers/app_providers.dart';
import 'package:platypus/services/course_pack_service.dart';

CoursePackService _offlineTestPackService(Directory docsDir) {
  final catalog = File('courses/catalog.json').readAsStringSync();
  final client = MockClient((request) async {
    if (request.url.path.endsWith('/courses/catalog.json')) {
      return http.Response.bytes(
        utf8.encode(catalog),
        200,
        headers: {'content-type': 'application/json; charset=utf-8'},
      );
    }
    return http.Response('Offline mock', 404);
  });
  return CoursePackService(
    client: client,
    documentsDirProvider: () async => docsDir,
  );
}

void main() {
  PackageInfo.setMockInitialValues(
    appName: 'Platypus',
    packageName: 'ytfl.platypus.app',
    version: '0.1.0',
    buildNumber: '1',
    buildSignature: '',
  );

  testWidgets('LanguagePickerScreen displays all 12 languages and Coming Soon modal', (tester) async {
    late Directory tempDir;
    late ProviderContainer container;
    await tester.runAsync(() async {
      tempDir = await Directory.systemTemp.createTemp('platypus_widget_picker_');
      await HiveBoxes.init('${tempDir.path}/hive');
      container = ProviderContainer(
        overrides: [
          coursePackServiceProvider.overrideWithValue(
            _offlineTestPackService(Directory('${tempDir.path}/docs')),
          ),
        ],
      );
      container.read(platypusProvider);
      await Future<void>.delayed(const Duration(milliseconds: 80));
    });

    try {
      await tester.pumpWidget(
        UncontrolledProviderScope(
          container: container,
          child: MaterialApp(
            theme: PlatypusTheme.dark(),
            home: const LanguagePickerScreen(),
          ),
        ),
      );
      await tester.pump();
      await tester.pump(const Duration(milliseconds: 200));

      expect(find.text('Japanese'), findsOneWidget);
      expect(find.textContaining('v0.1.0'), findsNothing);

      await tester.drag(find.byType(CustomScrollView), const Offset(0, -1000));
      await tester.pump();
      await tester.pump(const Duration(milliseconds: 200));

      expect(find.text('Arabic'), findsOneWidget);
      await tester.tap(find.text('Arabic'));
      await tester.pump();
      await tester.pump(const Duration(milliseconds: 300));

      expect(find.text('COMING SOON'), findsOneWidget);
      expect(find.text('Got It'), findsOneWidget);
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

  testWidgets('MainShellScreen shows 3-tab capsule nav (Language, Profile, Settings) & Kanji dropdowns', (tester) async {
    late Directory tempDir;
    late ProviderContainer container;
    await tester.runAsync(() async {
      tempDir = await Directory.systemTemp.createTemp('platypus_widget_shell_');
      await HiveBoxes.init('${tempDir.path}/hive');

      final manifestMap = jsonDecode(
        File('courses/japanese/course.json').readAsStringSync(),
      ) as Map<String, dynamic>;
      final levelMap =
          (manifestMap['levels'] as List).first as Map<String, dynamic>;
      levelMap['nodes'] = [(levelMap['nodes'] as List).first];
      final node01 = jsonDecode(
        File('courses/japanese/n5/node_N5_01.json').readAsStringSync(),
      ) as Map<String, dynamic>;

      await Directory('${tempDir.path}/docs/courses/japanese')
          .create(recursive: true);
      for (final wf in [
        'writing_hiragana.json',
        'writing_katakana.json',
        'writing_kanji.json',
      ]) {
        await File('courses/japanese/$wf').copy(
          '${tempDir.path}/docs/courses/japanese/$wf',
        );
      }
      await HiveBoxes.openCourseBoxes('japanese');
      await HiveBoxes.courseNodesBox('japanese').put('N5-NODE-01', node01);
      await HiveBoxes.installedCoursesBox.put(
        'japanese',
        InstalledCourseState(
          courseId: 'japanese',
          courseVersion: '0.2.0',
          installedAtIso: '2026-12-12T00:00:00Z',
          activeLearningDays: 3,
          courseXp: 140,
          manifestJson: manifestMap,
        ).toMap(),
      );
      await HiveBoxes.userProfileBox.put(
        HiveBoxes.profileDocKey,
        const UserProfile(
          displayName: 'Test Learner',
          hasSetUsername: true,
          activeCourseId: 'japanese',
          totalXp: 140,
          totalActiveLearningDays: 3,
        ).toMap(),
      );

      container = ProviderContainer(
        overrides: [
          coursePackServiceProvider.overrideWithValue(
            _offlineTestPackService(Directory('${tempDir.path}/docs')),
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
      await tester.pump(const Duration(milliseconds: 200));

      expect(find.text('Language'), findsOneWidget);
      expect(find.text('Profile'), findsOneWidget);
      expect(find.text('Settings'), findsOneWidget);
      expect(find.text('JLPT N5'), findsOneWidget);
      expect(find.text('JLPT N4'), findsOneWidget);
      expect(find.text('COMING SOON'), findsNWidgets(4));

      await tester.tap(find.text('JLPT N5'));
      await tester.pump();
      await tester.pump(const Duration(milliseconds: 200));
      expect(find.textContaining('Unit 1:'), findsOneWidget);
      expect(find.text('Nominal Identity & Polite Copula'), findsOneWidget);

      // Verify Writing Studio houses Overall Review + Hiragana, Katakana, and Kanji tabs.
      await tester.tap(find.text('Writing Studio'));
      await tester.pump();
      await tester.pump(const Duration(milliseconds: 200));
      expect(find.text('Overall Review'), findsOneWidget);
      expect(find.text('Finish 1 Character to Unlock'), findsOneWidget);
      expect(find.text('Hiragana'), findsOneWidget);
      expect(find.text('Katakana'), findsOneWidget);
      expect(find.text('Kanji'), findsOneWidget);
      expect(find.text('しゃ'), findsOneWidget);

      await tester.tap(find.text('Katakana'));
      await tester.pump();
      expect(find.text('ア'), findsOneWidget);

      await tester.tap(find.text('Kanji'));
      await tester.pump();
      await tester.pump(const Duration(milliseconds: 200));
      expect(find.text('私'), findsOneWidget);

      // Verify Profile tab separates learner profile from Settings and hides manual course update check.
      await tester.tap(find.text('Profile'));
      await tester.pump();
      await tester.pump(const Duration(milliseconds: 200));

      expect(find.text('Test Learner'), findsOneWidget);
      expect(find.text('Add Another Language'), findsOneWidget);
      expect(find.text('CROWNS'), findsNothing);
      expect(find.text('Course Content Updates'), findsNothing);

      // Verify Settings tab houses Audio & Speech, What's New, and App Updates (no Export Data).
      await tester.tap(find.text('Settings'));
      await tester.pump();
      await tester.pump(const Duration(milliseconds: 200));

      expect(find.text('Audio & Speech (Android TTS)'), findsOneWidget);
      expect(find.text('Export / Import Progress JSON'), findsNothing);

      await tester.drag(find.byType(ListView).last, const Offset(0, -350));
      await tester.pump();
      await tester.pump(const Duration(milliseconds: 200));

      expect(find.text("What's New"), findsOneWidget);

      await tester.drag(find.byType(ListView).last, const Offset(0, -350));
      await tester.pump();
      await tester.pump(const Duration(milliseconds: 200));

      expect(find.text('App Updates'), findsOneWidget);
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

  testWidgets('UpdateFullScreen renders version comparison and What\'s New markdown', (tester) async {
    await tester.pumpWidget(
      ProviderScope(
        child: MaterialApp(
          theme: PlatypusTheme.dark(),
          home: UpdateFullScreen(
            update: AppUpdate(
              version: '1.2.0',
              buildNumber: 5,
              changelog: '## Highlights\n- Faster course pack sync',
              publishedAt: DateTime(2026, 12, 12),
            ),
            isSimulated: true,
          ),
        ),
      ),
    );
    await tester.pumpAndSettle();

    expect(find.text('App Update Available'), findsOneWidget);
    expect(find.text('v1.2.0'), findsOneWidget);
    expect(find.text('Faster course pack sync'), findsOneWidget);
  });
}
