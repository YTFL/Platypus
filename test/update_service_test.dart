import 'dart:convert';
import 'dart:io';

import 'package:flutter_test/flutter_test.dart';
import 'package:http/http.dart' as http;
import 'package:http/testing.dart';
import 'package:platypus/core/storage/hive_boxes.dart';
import 'package:platypus/models/app_update_model.dart';
import 'package:platypus/models/course_manifest.dart';
import 'package:platypus/models/user_progress.dart';
import 'package:platypus/services/app_update_service.dart';
import 'package:platypus/services/course_pack_service.dart';
import 'package:platypus/services/course_update_service.dart';

void main() {
  test('AppUpdate.compareVersions handles semver & v-prefixes accurately', () {
    expect(AppUpdate.compareVersions('1.1.0', '1.0.0'), 1);
    expect(AppUpdate.compareVersions('v0.2.0', '0.1.0'), 1);
    expect(AppUpdate.compareVersions('0.1.10', '0.1.2'), 1);
    expect(AppUpdate.compareVersions('0.1.0', '0.1.0'), 0);
    expect(AppUpdate.compareVersions('0.1.0', '0.2.0'), -1);
  });

  test('AppUpdateService.sanitizeReleaseNotes strips header, installation, footer', () {
    const raw = '''
# Platypus v1.1.0
**Release Date:** 2026-12-20
---
## Highlights
- Improved TTS playback
## Installation
Download the APK from releases.
## Bug Fixes
- Fixed word bank tray wrap
---
For full history see CHANGELOG.md
''';

    final sanitized = AppUpdateService.sanitizeReleaseNotes(raw);
    expect(sanitized, contains('## Highlights'));
    expect(sanitized, contains('## Bug Fixes'));
    expect(sanitized, isNot(contains('# Platypus v1.1.0')));
    expect(sanitized, isNot(contains('## Installation')));
    expect(sanitized, isNot(contains('For full history')));
  });

  test('CoursePackService computes delta node updates without wiping progress', () {
    const installed = InstalledCourseState(
      courseId: 'japanese',
      courseVersion: '0.1.0',
      installedAtIso: '2026-12-12T00:00:00Z',
      nodeVersions: {
        'N5-NODE-01': '0.1.0',
        'N5-NODE-02': '0.1.0',
      },
    );

    final remoteManifest = CourseManifest.fromJson({
      'schema_version': '3.0.0-hive',
      'course_version': '0.2.0',
      'course_id': 'japanese',
      'language': 'Japanese',
      'native_name': '日本語',
      'locale': 'ja-JP',
      'levels': [
        {
          'level_id': 'N5',
          'slug': 'n5',
          'title': 'JLPT N5',
          'path': 'n5',
          'display_order': 1,
          'nodes': [
            {
              'node_id': 'N5-NODE-01',
              'slug': 'n1',
              'display_order': 1,
              'content_version': '0.1.0',
              'file': 'n5/node_N5_01.json',
            },
            {
              'node_id': 'N5-NODE-02',
              'slug': 'n2',
              'display_order': 2,
              'content_version': '0.2.0',
              'file': 'n5/node_N5_02.json',
            },
          ],
        },
      ],
    });

    final service = CoursePackService();
    final changed = service.computeChangedNodeIds(
      installed: installed,
      remoteManifest: remoteManifest,
    );
    expect(changed, ['N5-NODE-02']);
  });

  test('CoursePackService downloads Japanese pack from mock GitHub and updates cleanly', () async {
    final tempDir = await Directory.systemTemp.createTemp('platypus_pack_test_');
    addTearDown(() async {
      await HiveBoxes.resetForTesting();
      if (await tempDir.exists()) {
        await tempDir.delete(recursive: true);
      }
    });

    await HiveBoxes.init('${tempDir.path}/hive');

    final realCourseJson = File('courses/japanese/course.json').readAsStringSync();
    final realNode01 =
        File('courses/japanese/n5/node_N5_01.json').readAsStringSync();
    final realRomanizer =
        File('courses/japanese/romanizer.json').readAsStringSync();
    final realCatalog = File('courses/catalog.json').readAsStringSync();

    // Trim remote manifest in mock to 1 node for fast unit verification.
    final manifestMap = jsonDecode(realCourseJson) as Map<String, dynamic>;
    final levelMap = (manifestMap['levels'] as List).first as Map<String, dynamic>;
    levelMap['nodes'] = [(levelMap['nodes'] as List).first];

    var currentVersion = '0.1.0';
    final mockClient = MockClient((request) async {
      final path = request.url.path;
      final utf8Headers = {'content-type': 'application/json; charset=utf-8'};
      if (path.endsWith('/courses/catalog.json')) {
        final catMap = jsonDecode(realCatalog) as Map<String, dynamic>;
        ((catMap['courses'] as List).first as Map<String, dynamic>)['course_version'] =
            currentVersion;
        return http.Response.bytes(
          utf8.encode(jsonEncode(catMap)),
          200,
          headers: utf8Headers,
        );
      }
      if (path.endsWith('/courses/japanese/course.json')) {
        manifestMap['course_version'] = currentVersion;
        ((levelMap['nodes'] as List).first as Map<String, dynamic>)['content_version'] =
            currentVersion;
        return http.Response.bytes(
          utf8.encode(jsonEncode(manifestMap)),
          200,
          headers: utf8Headers,
        );
      }
      if (path.endsWith('/courses/japanese/n5/node_N5_01.json')) {
        return http.Response.bytes(
          utf8.encode(realNode01),
          200,
          headers: utf8Headers,
        );
      }
      if (path.endsWith('/courses/japanese/romanizer.json')) {
        return http.Response.bytes(
          utf8.encode(realRomanizer),
          200,
          headers: utf8Headers,
        );
      }
      return http.Response('Not Found', 404);
    });

    final packService = CoursePackService(
      client: mockClient,
      documentsDirProvider: () async => Directory('${tempDir.path}/docs'),
    );
    final updateService = CourseUpdateService(packService: packService);

    final installed = await packService.downloadOrUpdateCourse('japanese');
    expect(installed.courseVersion, '0.1.0');
    expect(
      File('${tempDir.path}/docs/courses/japanese/n5/node_N5_01.json').existsSync(),
      isTrue,
    );
    expect(
      File('${tempDir.path}/docs/courses/japanese/romanizer.json').existsSync(),
      isTrue,
    );
    final loadedRom = await packService.loadInstalledRomanizer(
      'japanese',
      CourseManifest.fromJson(installed.manifestJson),
    );
    expect(loadedRom.isEmpty, isFalse);

    // Simulate user progress before update.
    final seeded = installed.copyWith(activeLearningDays: 4, courseXp: 120);
    await HiveBoxes.installedCoursesBox.put('japanese', seeded.toMap());

    // Bump remote version to 0.2.0 and check course updater.
    currentVersion = '0.2.0';
    final updates =
        await updateService.checkInstalledCourseUpdates({'japanese': seeded});
    expect(updates.containsKey('japanese'), isTrue);
    expect(updates['japanese']!.remoteVersion, '0.2.0');

    final updated = await updateService.applyCourseUpdate(updates['japanese']!);
    expect(updated.courseVersion, '0.2.0');
    expect(updated.activeLearningDays, 4);
    expect(updated.courseXp, 120);
  });

  test('CoursePackService retries transient HTTP errors, busts CDN cache, and handles concurrent updates safely', () async {
    final tempDir = await Directory.systemTemp.createTemp('platypus_retry_test_');
    addTearDown(() async {
      await HiveBoxes.resetForTesting();
      if (await tempDir.exists()) {
        await tempDir.delete(recursive: true);
      }
    });
    await HiveBoxes.init('${tempDir.path}/hive');

    final realCourseJson = File('courses/japanese/course.json').readAsStringSync();
    final realNode01 = File('courses/japanese/n5/node_N5_01.json').readAsStringSync();
    final manifestMap = jsonDecode(realCourseJson) as Map<String, dynamic>;
    final levelMap = (manifestMap['levels'] as List).first as Map<String, dynamic>;
    levelMap['nodes'] = [(levelMap['nodes'] as List).first];

    var nodeHits = 0;
    final seenCacheBusters = <String>[];
    final mockClient = MockClient((request) async {
      final path = request.url.path;
      final tParam = request.url.queryParameters['_t'];
      if (tParam != null) seenCacheBusters.add(tParam);
      final headers = {'content-type': 'application/json; charset=utf-8'};
      if (path.endsWith('/courses/japanese/course.json')) {
        return http.Response.bytes(
          utf8.encode(jsonEncode(manifestMap)),
          200,
          headers: headers,
        );
      }
      if (path.endsWith('/courses/japanese/n5/node_N5_01.json')) {
        nodeHits++;
        // Fail the first attempt with transient 503 to verify retry logic.
        if (nodeHits == 1) {
          return http.Response('Service Unavailable', 503);
        }
        await Future<void>.delayed(const Duration(milliseconds: 20));
        return http.Response.bytes(
          utf8.encode(realNode01),
          200,
          headers: headers,
        );
      }
      return http.Response('Not Found', 404);
    });

    final packService = CoursePackService(
      client: mockClient,
      documentsDirProvider: () async => Directory('${tempDir.path}/docs'),
    );

    // Fire two concurrent updates for the same course (simulates silent + manual tap).
    final results = await Future.wait([
      packService.downloadOrUpdateCourse('japanese'),
      packService.downloadOrUpdateCourse('japanese'),
    ]);

    expect(results, hasLength(2));
    expect(seenCacheBusters, isNotEmpty);
    expect(nodeHits, greaterThanOrEqualTo(3));
    expect(
      File('${tempDir.path}/docs/courses/japanese/n5/node_N5_01.json').existsSync(),
      isTrue,
    );
  });
}
