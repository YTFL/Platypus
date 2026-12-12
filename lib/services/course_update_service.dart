import '../models/app_update_model.dart';
import '../models/course_manifest.dart';
import '../models/user_progress.dart';
import 'course_pack_service.dart';

/// Checks GitHub `main` for per-language content updates independently of app updates.
class CourseUpdateService {
  CourseUpdateService({CoursePackService? packService})
      : _packService = packService ?? CoursePackService();

  final CoursePackService _packService;

  /// Checks all installed language packs for remote content updates.
  Future<Map<String, CourseUpdate>> checkInstalledCourseUpdates(
    Map<String, InstalledCourseState> installedCourses,
  ) async {
    if (installedCourses.isEmpty) return const {};

    final catalog = await _packService.fetchCatalog();
    final catalogById = {
      for (final item in catalog) item.courseId: item,
    };

    final updates = <String, CourseUpdate>{};
    for (final installed in installedCourses.values) {
      final entry = catalogById[installed.courseId];
      final catalogHasNewer = entry != null &&
          entry.isAvailable &&
          AppUpdate.isVersionGreater(
            entry.courseVersion,
            installed.courseVersion,
          );

      // Query remote course.json directly when catalog hints an update or
      // as fallback when catalog entry lacks version bump details.
      try {
        final remote = await _packService.fetchRemoteManifest(installed.courseId);
        final remoteManifest = remote.manifest;
        if (AppUpdate.isVersionGreater(
          remoteManifest.courseVersion,
          installed.courseVersion,
        )) {
          final changedIds = _packService.computeChangedNodeIds(
            installed: installed,
            remoteManifest: remoteManifest,
          );
          updates[installed.courseId] = CourseUpdate(
            courseId: installed.courseId,
            languageName: remoteManifest.language,
            currentVersion: installed.courseVersion,
            remoteVersion: remoteManifest.courseVersion,
            changelog: remoteManifest.changelog.isNotEmpty
                ? remoteManifest.changelog
                : (entry?.changelog ?? 'Updated curriculum nodes and exercises.'),
            changedNodeIds: changedIds,
            totalNodes: remoteManifest.allNodes.length,
          );
        } else if (catalogHasNewer) {
          updates[installed.courseId] = CourseUpdate(
            courseId: installed.courseId,
            languageName: entry.language,
            currentVersion: installed.courseVersion,
            remoteVersion: entry.courseVersion,
            changelog: entry.changelog,
            changedNodeIds: const [],
            totalNodes: entry.totalNodes,
          );
        }
      } catch (_) {
        // Offline or unreachable; skip quietly without blocking user study.
      }
    }
    return updates;
  }

  /// Applies a [CourseUpdate] without overwriting learner progress, XP, or Active Days.
  Future<InstalledCourseState> applyCourseUpdate(
    CourseUpdate update, {
    void Function(int completed, int total, String label)? onProgress,
  }) {
    final targetNodes =
        update.changedNodeIds.isEmpty ? null : update.changedNodeIds;
    return _packService.downloadOrUpdateCourse(
      update.courseId,
      onlyNodeIds: targetNodes,
      onProgress: onProgress,
    );
  }

  /// Creates a deterministic mock update for QA simulation in debug mode.
  CourseUpdate buildSimulatedUpdate({
    required InstalledCourseState installed,
    required CourseManifest? manifest,
  }) {
    final parts = installed.courseVersion.split('.');
    final minor = parts.length > 1 ? (int.tryParse(parts[1]) ?? 1) + 1 : 2;
    final nextVersion = '${parts.isNotEmpty ? parts[0] : '0'}.$minor.0';
    final nodeIds = manifest?.allNodes.take(3).map((e) => e.nodeId).toList() ??
        const ['N5-NODE-01', 'N5-NODE-02'];

    return CourseUpdate(
      courseId: installed.courseId,
      languageName: manifest?.language ?? installed.courseId,
      currentVersion: installed.courseVersion,
      remoteVersion: nextVersion,
      changelog:
          '- Refined grammar diagnostic notes and hints across updated nodes.\n'
          '- Added alternate accepted answers for word-bank assembly.\n'
          '- Updated ${nodeIds.length} node files while keeping your Active Learning Days, XP, and Crowns intact.',
      changedNodeIds: nodeIds,
      totalNodes: manifest?.allNodes.length ?? nodeIds.length,
    );
  }
}
