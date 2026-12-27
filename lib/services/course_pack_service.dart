import 'dart:convert';
import 'dart:io';

import 'package:http/http.dart' as http;
import 'package:path_provider/path_provider.dart';

import '../core/languages/language_registry.dart';
import '../core/languages/romanizer.dart';
import '../core/storage/hive_boxes.dart';
import '../models/app_update_model.dart';
import '../models/course_manifest.dart';
import '../models/course_node.dart';
import '../models/user_progress.dart';
import '../models/writing_stroke.dart';
import 'fsrs_service.dart';

typedef DirectoryProvider = Future<Directory> Function();

/// Downloads, validates, caches, and removes modular GitHub course packs.
class CoursePackService {
  CoursePackService({
    http.Client? client,
    DirectoryProvider? documentsDirProvider,
    FsrsService? fsrsService,
  })  : _client = client ?? http.Client(),
        _documentsDirProvider =
            documentsDirProvider ?? getApplicationDocumentsDirectory,
        _fsrsService = fsrsService ?? const FsrsService();

  static const String repoOwner = 'YTFL';
  static const String repoName = 'Platypus';
  static const String branch = 'main';
  static const String baseCoursesUrl =
      'https://raw.githubusercontent.com/$repoOwner/$repoName/$branch/courses';
  static const String catalogUrl = '$baseCoursesUrl/catalog.json';
  static const String romanizerHiveKey = '__romanizer__';

  final http.Client _client;
  final DirectoryProvider _documentsDirProvider;
  final FsrsService _fsrsService;

  /// Appends a timestamp query param so GitHub's 5-min CDN cache never serves stale JSON.
  static Uri _freshUri(String url) {
    final uri = Uri.parse(url);
    final params = Map<String, String>.from(uri.queryParameters);
    params['_t'] = DateTime.now().millisecondsSinceEpoch.toString();
    return uri.replace(queryParameters: params);
  }

  /// GET with short exponential backoff retry for transient mobile Wi-Fi drops.
  Future<http.Response> _getWithRetry(
    String url, {
    Duration timeout = const Duration(seconds: 20),
    int maxAttempts = 3,
  }) async {
    Object? lastError;
    for (var attempt = 1; attempt <= maxAttempts; attempt++) {
      try {
        final res = await _client
            .get(_freshUri(url), headers: const {'Cache-Control': 'no-cache'})
            .timeout(timeout);
        if (res.statusCode == 200 || res.statusCode == 404) {
          return res;
        }
        lastError = HttpException('HTTP ${res.statusCode}', uri: Uri.parse(url));
      } catch (e) {
        lastError = e;
      }
      if (attempt < maxAttempts) {
        await Future<void>.delayed(Duration(milliseconds: 350 * attempt));
      }
    }
    throw lastError ?? HttpException('Request failed', uri: Uri.parse(url));
  }

  /// Fetches the remote 12-language catalog with offline built-in fallback.
  Future<List<CourseCatalogEntry>> fetchCatalog() async {
    try {
      final response = await _getWithRetry(
        catalogUrl,
        timeout: const Duration(seconds: 10),
        maxAttempts: 2,
      );
      if (response.statusCode == 200) {
        final decoded =
            jsonDecode(utf8.decode(response.bodyBytes)) as Map<String, dynamic>;
        final rawCourses = decoded['courses'] as List<dynamic>? ?? const [];
        if (rawCourses.isNotEmpty) {
          return rawCourses
              .map(
                (e) => CourseCatalogEntry.fromJson(e as Map<String, dynamic>),
              )
              .toList(growable: false);
        }
      }
    } catch (_) {}
    return LanguageRegistry.builtInCatalog;
  }

  /// Fetches remote `course.json` for [courseId] from GitHub `main`.
  Future<({CourseManifest manifest, Map<String, dynamic> rawJson})>
      fetchRemoteManifest(String courseId) async {
    final url = '$baseCoursesUrl/$courseId/course.json';
    final response = await _getWithRetry(
      url,
      timeout: const Duration(seconds: 15),
    );
    if (response.statusCode != 200) {
      throw HttpException(
        'Failed to fetch $courseId manifest (HTTP ${response.statusCode}).',
        uri: Uri.parse(url),
      );
    }
    final raw =
        jsonDecode(utf8.decode(response.bodyBytes)) as Map<String, dynamic>;
    return (manifest: CourseManifest.fromJson(raw), rawJson: raw);
  }

  /// Downloads or delta-updates [courseId] into sandboxed storage + scoped Hive boxes.
  Future<InstalledCourseState> downloadOrUpdateCourse(
    String courseId, {
    List<String>? onlyNodeIds,
    void Function(int completed, int total, String label)? onProgress,
  }) async {
    onProgress?.call(0, 1, 'Fetching $courseId manifest...');
    final remote = await fetchRemoteManifest(courseId);
    final manifest = remote.manifest;
    final allEntries = manifest.allNodes;
    final targetEntries = onlyNodeIds == null
        ? allEntries
        : allEntries
            .where((e) => onlyNodeIds.contains(e.nodeId))
            .toList(growable: false);

    final totalSteps = targetEntries.length + 1;
    onProgress?.call(1, totalSteps, 'Manifest ready (${manifest.courseVersion})');

    final courseDir = await _courseDirectory(courseId);
    // Unique per-call staging directory eliminates races between concurrent calls.
    final stagingDir = Directory(
      '${courseDir.path}/.staging_${DateTime.now().microsecondsSinceEpoch}',
    );
    await stagingDir.create(recursive: true);

    final stagedNodes = <String, Map<String, dynamic>>{};
    final nodeVersions = <String, String>{};
    var completedCount = 0;

    try {
      // Download in bounded parallel batches for fast, reliable mobile updates.
      const batchSize = 6;
      for (var start = 0; start < targetEntries.length; start += batchSize) {
        final end = (start + batchSize < targetEntries.length)
            ? start + batchSize
            : targetEntries.length;
        final chunk = targetEntries.sublist(start, end);

        await Future.wait(
          chunk.map((entry) async {
            final nodeUrl = '$baseCoursesUrl/$courseId/${entry.file}';
            final res = await _getWithRetry(nodeUrl);
            if (res.statusCode != 200) {
              throw HttpException(
                'Failed to download ${entry.file} (HTTP ${res.statusCode}).',
                uri: Uri.parse(nodeUrl),
              );
            }

            final bodyText = utf8.decode(res.bodyBytes);
            final decoded = jsonDecode(bodyText) as Map<String, dynamic>;
            // Validate schema integrity before committing.
            CourseNode.fromJson(decoded);

            final stagedFile = File('${stagingDir.path}/${entry.file}');
            await stagedFile.parent.create(recursive: true);
            await stagedFile.writeAsString(bodyText, flush: true);

            stagedNodes[entry.nodeId] = decoded;
            nodeVersions[entry.nodeId] = entry.contentVersion;
            completedCount++;
            onProgress?.call(
              completedCount + 1,
              totalSteps,
              'Downloading ${entry.nodeId} ($completedCount/${targetEntries.length})',
            );
          }),
        );
      }

      // Commit manifest and downloaded node files into sandboxed course directory.
      if (!await courseDir.exists()) {
        await courseDir.create(recursive: true);
      }
      final manifestFile = File('${courseDir.path}/course.json');
      await manifestFile.writeAsString(jsonEncode(remote.rawJson), flush: true);

      // Download modular writing script files when declared (or single writing_strokes.json).
      final scriptFiles = <String>{
        for (final s in manifest.writingScripts)
          if (s.file != null && s.file!.isNotEmpty) s.file!,
        if (manifest.writingScripts.isEmpty)
          manifest.writingStrokesFile ?? 'writing_strokes.json',
      };
      for (final writingFile in scriptFiles) {
        await _fetchAndSaveWritingFile(courseId, courseDir, writingFile);
      }

      for (final entry in targetEntries) {
        final src = File('${stagingDir.path}/${entry.file}');
        final dst = File('${courseDir.path}/${entry.file}');
        await dst.parent.create(recursive: true);
        if (await dst.exists()) {
          await dst.delete();
        }
        await src.rename(dst.path);
      }
    } finally {
      if (await stagingDir.exists()) {
        await stagingDir.delete(recursive: true);
      }
    }

    await HiveBoxes.openCourseBoxes(courseId);
    final nodesBox = HiveBoxes.courseNodesBox(courseId);
    for (final entry in stagedNodes.entries) {
      await nodesBox.put(entry.key, entry.value);
    }

    // Fetch optional pack-bundled romanizer table (e.g. romanizer.json).
    final romanizerFile = manifest.latinSubtextConfig.romanizerFile;
    if (romanizerFile != null && romanizerFile.isNotEmpty) {
      try {
        final romUrl = '$baseCoursesUrl/$courseId/$romanizerFile';
        final romRes = await _getWithRetry(
          romUrl,
          timeout: const Duration(seconds: 15),
          maxAttempts: 2,
        );
        if (romRes.statusCode == 200) {
          final romBody = utf8.decode(romRes.bodyBytes);
          final romJson = jsonDecode(romBody) as Map<String, dynamic>;
          // Validate JSON shape before committing.
          Romanizer.fromJson(romJson);
          final dstRom = File('${courseDir.path}/$romanizerFile');
          await dstRom.parent.create(recursive: true);
          await dstRom.writeAsString(romBody, flush: true);
          await nodesBox.put(romanizerHiveKey, romJson);
        }
      } catch (_) {
        // Non-fatal: course still works using per-screen subtext fields.
      }
    }

    final existingRaw = HiveBoxes.installedCoursesBox.get(courseId);
    final existingState = existingRaw is Map
        ? InstalledCourseState.fromMap(existingRaw)
        : null;

    final mergedNodeVersions = <String, String>{
      ...?existingState?.nodeVersions,
      ...nodeVersions,
    };
    for (final entry in allEntries) {
      mergedNodeVersions.putIfAbsent(entry.nodeId, () => entry.contentVersion);
    }

    final newState = InstalledCourseState(
      courseId: courseId,
      courseVersion: manifest.courseVersion,
      installedAtIso: DateTime.now().toIso8601String(),
      activeLearningDays: existingState?.activeLearningDays ?? 0,
      lastLearningDate: existingState?.lastLearningDate,
      courseXp: existingState?.courseXp ?? 0,
      nodeVersions: mergedNodeVersions,
      manifestJson: remote.rawJson,
    );
    await HiveBoxes.installedCoursesBox.put(courseId, newState.toMap());

    // Ensure prerequisite unlock state is initialized cleanly.
    final loadedNodes = await loadInstalledNodes(courseId, manifest);
    final existingProgress = loadCourseProgress(courseId);
    final synced = _fsrsService.syncPrerequisites(
      courseId: courseId,
      nodes: loadedNodes,
      existing: existingProgress,
    );
    await saveCourseProgress(courseId, synced);

    onProgress?.call(totalSteps, totalSteps, 'Ready');
    return newState;
  }

  /// Loads parsed nodes for an installed course from Hive (with disk fallback).
  Future<List<CourseNode>> loadInstalledNodes(
    String courseId,
    CourseManifest manifest,
  ) async {
    await HiveBoxes.openCourseBoxes(courseId);
    final nodesBox = HiveBoxes.courseNodesBox(courseId);
    final courseDir = await _courseDirectory(courseId);
    final nodes = <CourseNode>[];

    for (final entry in manifest.allNodes) {
      final rawFromBox = nodesBox.get(entry.nodeId);
      if (rawFromBox is Map) {
        nodes.add(CourseNode.fromJson(deepStringKeyedMap(rawFromBox)));
        continue;
      }

      final diskFile = File('${courseDir.path}/${entry.file}');
      if (await diskFile.exists()) {
        final decoded =
            jsonDecode(await diskFile.readAsString()) as Map<String, dynamic>;
        await nodesBox.put(entry.nodeId, decoded);
        nodes.add(CourseNode.fromJson(decoded));
      }
    }

    nodes.sort((a, b) => a.displayOrder.compareTo(b.displayOrder));
    return nodes;
  }

  /// Loads the optional pack-bundled [Romanizer] from Hive (with disk fallback).
  Future<Romanizer> loadInstalledRomanizer(
    String courseId,
    CourseManifest manifest,
  ) async {
    final romanizerFile = manifest.latinSubtextConfig.romanizerFile;
    if (romanizerFile == null || romanizerFile.isEmpty) {
      return Romanizer.empty;
    }

    await HiveBoxes.openCourseBoxes(courseId);
    final nodesBox = HiveBoxes.courseNodesBox(courseId);
    final rawFromBox = nodesBox.get(romanizerHiveKey);
    if (rawFromBox is Map) {
      return Romanizer.fromJson(deepStringKeyedMap(rawFromBox));
    }

    final courseDir = await _courseDirectory(courseId);
    final diskFile = File('${courseDir.path}/$romanizerFile');
    if (await diskFile.exists()) {
      final decoded =
          jsonDecode(await diskFile.readAsString()) as Map<String, dynamic>;
      await nodesBox.put(romanizerHiveKey, decoded);
      return Romanizer.fromJson(decoded);
    }
    return Romanizer.empty;
  }

  Map<String, NodeProgress> loadCourseProgress(String courseId) {
    final box = HiveBoxes.courseProgressBox(courseId);
    final result = <String, NodeProgress>{};
    for (final key in box.keys) {
      final val = box.get(key);
      if (key is String && val is Map) {
        result[key] = NodeProgress.fromMap(val);
      }
    }
    return result;
  }

  Future<void> saveCourseProgress(
    String courseId,
    Map<String, NodeProgress> progressByNode,
  ) async {
    final box = HiveBoxes.courseProgressBox(courseId);
    for (final entry in progressByNode.entries) {
      await box.put(entry.key, entry.value.toMap());
    }
  }

  /// Loads modular writing stroke pack(s) from disk, or fetches on demand if missing.
  Future<WritingPack?> loadWritingPack(
    String courseId,
    CourseManifest? manifest, {
    bool fetchIfMissing = true,
  }) async {
    final courseDir = await _courseDirectory(courseId);
    final sections = manifest?.writingScripts ?? const <WritingScriptSection>[];

    if (sections.isNotEmpty) {
      final parts = <WritingPack>[];
      for (final s in sections) {
        final fileName = s.file;
        if (fileName == null || fileName.isEmpty) continue;
        final part = await _loadSingleWritingFile(
          courseId,
          courseDir,
          fileName,
          fetchIfMissing: fetchIfMissing,
        );
        if (part != null) parts.add(part);
      }
      if (parts.isEmpty) return null;
      return WritingPack.merge(courseId, sections, parts);
    }

    final fileName = manifest?.writingStrokesFile ?? 'writing_strokes.json';
    return _loadSingleWritingFile(
      courseId,
      courseDir,
      fileName,
      fetchIfMissing: fetchIfMissing,
    );
  }

  Future<WritingPack?> _loadSingleWritingFile(
    String courseId,
    Directory courseDir,
    String fileName, {
    required bool fetchIfMissing,
  }) async {
    final localFile = File('${courseDir.path}/$fileName');
    if (await localFile.exists()) {
      try {
        final decoded =
            jsonDecode(await localFile.readAsString()) as Map<String, dynamic>;
        return WritingPack.fromJson(decoded);
      } catch (_) {}
    }

    if (!fetchIfMissing) return null;
    return _fetchAndSaveWritingFile(courseId, courseDir, fileName);
  }

  Future<WritingPack?> _fetchAndSaveWritingFile(
    String courseId,
    Directory courseDir,
    String fileName,
  ) async {
    try {
      final url = '$baseCoursesUrl/$courseId/$fileName';
      final res = await _getWithRetry(
        url,
        timeout: const Duration(seconds: 15),
        maxAttempts: 2,
      );
      if (res.statusCode == 200) {
        final bodyText = utf8.decode(res.bodyBytes);
        final decoded = jsonDecode(bodyText) as Map<String, dynamic>;
        final pack = WritingPack.fromJson(decoded);
        final localFile = File('${courseDir.path}/$fileName');
        await localFile.parent.create(recursive: true);
        await localFile.writeAsString(bodyText, flush: true);
        return pack;
      }
    } catch (_) {}
    return null;
  }

  Map<String, WritingProgress> loadWritingProgress(String courseId) {
    final box = HiveBoxes.courseWritingBox(courseId);
    final result = <String, WritingProgress>{};
    for (final key in box.keys) {
      final val = box.get(key);
      if (key is String && val is Map) {
        result[key] = WritingProgress.fromMap(val);
      }
    }
    return result;
  }

  Future<void> saveWritingProgress(
    String courseId,
    WritingProgress progress,
  ) async {
    final box = HiveBoxes.courseWritingBox(courseId);
    await box.put(progress.char, progress.toMap());
  }

  /// Deletes an installed language pack directory and its isolated Hive boxes.
  Future<void> uninstallCourse(
    String courseId, {
    bool deleteProgress = true,
  }) async {
    final dir = await _courseDirectory(courseId);
    if (await dir.exists()) {
      await dir.delete(recursive: true);
    }
    await HiveBoxes.deleteCourseBoxes(
      courseId,
      deleteProgress: deleteProgress,
    );
    await HiveBoxes.installedCoursesBox.delete(courseId);
  }

  Future<int> getCourseDiskBytes(String courseId) async {
    final dir = await _courseDirectory(courseId);
    if (!await dir.exists()) return 0;
    var total = 0;
    await for (final entity in dir.list(recursive: true, followLinks: false)) {
      if (entity is File) {
        total += await entity.length();
      }
    }
    return total;
  }

  /// Helper exposed for update comparison against remote node version lists.
  List<String> computeChangedNodeIds({
    required InstalledCourseState installed,
    required CourseManifest remoteManifest,
  }) {
    final changed = <String>[];
    final versionBump = AppUpdate.isVersionGreater(
      remoteManifest.courseVersion,
      installed.courseVersion,
    );

    for (final entry in remoteManifest.allNodes) {
      final localVer = installed.nodeVersions[entry.nodeId];
      if (localVer == null ||
          AppUpdate.isVersionGreater(entry.contentVersion, localVer)) {
        changed.add(entry.nodeId);
      }
    }
    // If only course_version bumped without per-node versions bumped, refresh all.
    if (changed.isEmpty && versionBump) {
      return remoteManifest.allNodes.map((e) => e.nodeId).toList();
    }
    return changed;
  }

  Future<Directory> _courseDirectory(String courseId) async {
    final docs = await _documentsDirProvider();
    return Directory('${docs.path}/courses/$courseId');
  }
}
