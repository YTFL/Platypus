import 'dart:async';
import 'dart:convert';

import 'package:flutter/foundation.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:package_info_plus/package_info_plus.dart';

import '../core/languages/language_adapter.dart';
import '../core/languages/language_registry.dart';
import '../core/languages/romanizer.dart';
import '../core/storage/hive_boxes.dart';
import '../models/app_update_model.dart';
import '../models/course_manifest.dart';
import '../models/course_node.dart';
import '../models/user_progress.dart';
import '../models/writing_stroke.dart';
import '../services/app_update_service.dart';
import '../services/course_pack_service.dart';
import '../services/course_update_service.dart';
import '../services/fsrs_service.dart';
import '../services/native_tts_service.dart';

class PlatypusState {
  const PlatypusState({
    this.isLoading = true,
    this.profile = const UserProfile(),
    this.catalog = LanguageRegistry.builtInCatalog,
    this.installedCourses = const {},
    this.activeManifest,
    this.activeNodes = const [],
    this.activeRomanizer,
    this.activeProgress = const {},
    this.activeWritingPack,
    this.activeWritingProgress = const {},
    this.auditLogs = const [],
    this.availableCourseUpdates = const {},
    this.isCheckingCourseUpdates = false,
    this.isDownloadingCourse = false,
    this.downloadingCourseId,
    this.downloadProgress = 0.0,
    this.downloadStatusText = '',
    this.errorMessage,
  });

  final bool isLoading;
  final UserProfile profile;
  final List<CourseCatalogEntry> catalog;
  final Map<String, InstalledCourseState> installedCourses;
  final CourseManifest? activeManifest;
  final List<CourseNode> activeNodes;
  final Romanizer? activeRomanizer;
  final Map<String, NodeProgress> activeProgress;
  final WritingPack? activeWritingPack;
  final Map<String, WritingProgress> activeWritingProgress;
  final List<LessonAuditEntry> auditLogs;
  final Map<String, CourseUpdate> availableCourseUpdates;
  final bool isCheckingCourseUpdates;
  final bool isDownloadingCourse;
  final String? downloadingCourseId;
  final double downloadProgress;
  final String downloadStatusText;
  final String? errorMessage;

  bool get hasInstalledCourse => installedCourses.isNotEmpty;

  String? get activeCourseId =>
      profile.activeCourseId ??
      (installedCourses.isNotEmpty ? installedCourses.keys.first : null);

  InstalledCourseState? get activeCourseState =>
      activeCourseId == null ? null : installedCourses[activeCourseId];

  CourseCatalogEntry? catalogEntryFor(String courseId) {
    for (final entry in catalog) {
      if (entry.courseId == courseId) return entry;
    }
    return null;
  }

  LanguageAdapter? get activeAdapter {
    final id = activeCourseId;
    if (id == null) return null;
    return LanguageRegistry.adapterFor(
      id,
      catalogEntry: catalogEntryFor(id),
      romanizer: activeRomanizer,
    );
  }

  CourseCrownSummary get activeCrownSummary =>
      const FsrsService().computeCourseCrowns(activeProgress.values);

  CourseCrownSummary get totalCrownSummary {
    var totalNodeCrowns = 0;
    for (final id in installedCourses.keys) {
      if (id == activeCourseId) {
        totalNodeCrowns += activeCrownSummary.totalNodeCrowns;
      } else {
        final box = HiveBoxes.courseProgressBox(id);
        for (final v in box.values) {
          if (v is Map) {
            totalNodeCrowns += NodeProgress.fromMap(v).crownLevel;
          }
        }
      }
    }
    return CourseCrownSummary(
      totalNodeCrowns: totalNodeCrowns,
      courseCrowns: totalNodeCrowns ~/ FsrsService.nodeCrownsPerCourseCrown,
      progressTowardNext: totalNodeCrowns % FsrsService.nodeCrownsPerCourseCrown,
    );
  }

  CourseUpdate? get activeCourseUpdate =>
      activeCourseId == null ? null : availableCourseUpdates[activeCourseId];

  List<CourseNode> get dueReviewNodes {
    final nowEpoch = DateTime.now().millisecondsSinceEpoch ~/ 1000;
    return activeNodes.where((node) {
      final p = activeProgress[node.nodeId];
      return p != null && p.isReviewDueAt(nowEpoch);
    }).toList(growable: false);
  }

  /// Returns true if [levelId] is the entry level or unlocked via completion/gate test.
  bool isLevelUnlocked(String levelId) {
    final adapter = activeAdapter;
    if (adapter == null) return false;
    final levels = adapter.majorLevels;
    final idx = levels.indexWhere((l) => l.levelId == levelId);
    if (idx <= 0) return true;

    if (activeCourseState?.unlockedLevels.contains(levelId) ?? false) {
      return true;
    }

    final prevLevelId = levels[idx - 1].levelId;
    final prevNodes = activeNodes
        .where((n) => n.jlptLevel.toUpperCase() == prevLevelId.toUpperCase())
        .toList(growable: false);
    if (prevNodes.isEmpty) return false;
    return prevNodes.every(
      (n) => activeProgress[n.nodeId]?.status == NodeStatus.mastered,
    );
  }

  PlatypusState copyWith({
    bool? isLoading,
    UserProfile? profile,
    List<CourseCatalogEntry>? catalog,
    Map<String, InstalledCourseState>? installedCourses,
    CourseManifest? activeManifest,
    bool clearActiveManifest = false,
    List<CourseNode>? activeNodes,
    Romanizer? activeRomanizer,
    bool clearActiveRomanizer = false,
    Map<String, NodeProgress>? activeProgress,
    WritingPack? activeWritingPack,
    bool clearWritingPack = false,
    Map<String, WritingProgress>? activeWritingProgress,
    List<LessonAuditEntry>? auditLogs,
    Map<String, CourseUpdate>? availableCourseUpdates,
    bool? isCheckingCourseUpdates,
    bool? isDownloadingCourse,
    String? downloadingCourseId,
    bool clearDownloadingCourseId = false,
    double? downloadProgress,
    String? downloadStatusText,
    String? errorMessage,
    bool clearError = false,
  }) {
    return PlatypusState(
      isLoading: isLoading ?? this.isLoading,
      profile: profile ?? this.profile,
      catalog: catalog ?? this.catalog,
      installedCourses: installedCourses ?? this.installedCourses,
      activeManifest:
          clearActiveManifest ? null : (activeManifest ?? this.activeManifest),
      activeNodes: activeNodes ?? this.activeNodes,
      activeRomanizer: clearActiveRomanizer
          ? null
          : (activeRomanizer ?? this.activeRomanizer),
      activeProgress: activeProgress ?? this.activeProgress,
      activeWritingPack: clearWritingPack
          ? null
          : (activeWritingPack ?? this.activeWritingPack),
      activeWritingProgress:
          activeWritingProgress ?? this.activeWritingProgress,
      auditLogs: auditLogs ?? this.auditLogs,
      availableCourseUpdates:
          availableCourseUpdates ?? this.availableCourseUpdates,
      isCheckingCourseUpdates:
          isCheckingCourseUpdates ?? this.isCheckingCourseUpdates,
      isDownloadingCourse: isDownloadingCourse ?? this.isDownloadingCourse,
      downloadingCourseId: clearDownloadingCourseId
          ? null
          : (downloadingCourseId ?? this.downloadingCourseId),
      downloadProgress: downloadProgress ?? this.downloadProgress,
      downloadStatusText: downloadStatusText ?? this.downloadStatusText,
      errorMessage: clearError ? null : (errorMessage ?? this.errorMessage),
    );
  }
}

final coursePackServiceProvider = Provider<CoursePackService>((ref) {
  return CoursePackService();
});

final courseUpdateServiceProvider = Provider<CourseUpdateService>((ref) {
  return CourseUpdateService(packService: ref.watch(coursePackServiceProvider));
});

final fsrsServiceProvider = Provider<FsrsService>((ref) {
  return const FsrsService();
});

final platypusProvider =
    StateNotifierProvider<PlatypusController, PlatypusState>((ref) {
  return PlatypusController(
    ref.watch(coursePackServiceProvider),
    ref.watch(courseUpdateServiceProvider),
    ref.watch(fsrsServiceProvider),
  );
});

class PlatypusController extends StateNotifier<PlatypusState> {
  PlatypusController(
    this._packService,
    this._updateService,
    this._fsrsService,
  ) : super(const PlatypusState()) {
    initialize();
  }

  final CoursePackService _packService;
  final CourseUpdateService _updateService;
  final FsrsService _fsrsService;
  final Map<String, Future<bool>> _inFlightCourseUpdates = {};

  Future<void> initialize() async {
    state = state.copyWith(isLoading: true, clearError: true);
    try {
      await HiveBoxes.init();
      final profile = _loadProfile();
      final installed = _loadInstalledCourses();
      final logs = _loadAuditLogs();

      var activeId = profile.activeCourseId;
      if (activeId == null || !installed.containsKey(activeId)) {
        activeId = installed.isNotEmpty ? installed.keys.first : null;
      }

      CourseManifest? manifest;
      List<CourseNode> nodes = const [];
      Romanizer? romanizer;
      Map<String, NodeProgress> progress = const {};
      WritingPack? writingPack;
      Map<String, WritingProgress> writingProgress = const {};

      if (activeId != null && installed.containsKey(activeId)) {
        final course = installed[activeId]!;
        manifest = CourseManifest.fromJson(course.manifestJson);
        nodes = await _packService.loadInstalledNodes(activeId, manifest);
        romanizer =
            await _packService.loadInstalledRomanizer(activeId, manifest);
        progress = _fsrsService.syncPrerequisites(
          courseId: activeId,
          nodes: nodes,
          existing: _packService.loadCourseProgress(activeId),
        );
        await _packService.saveCourseProgress(activeId, progress);
        writingPack = await _packService.loadWritingPack(
          activeId,
          manifest,
          fetchIfMissing: false,
        );
        writingProgress = _packService.loadWritingProgress(activeId);
        await _configureTtsForManifest(manifest, profile);
      }

      if (!mounted) return;
      state = state.copyWith(
        isLoading: false,
        profile: profile.copyWith(
          activeCourseId: activeId,
          clearActiveCourse: activeId == null,
        ),
        installedCourses: installed,
        activeManifest: manifest,
        clearActiveManifest: manifest == null,
        activeNodes: nodes,
        activeRomanizer: romanizer,
        clearActiveRomanizer: romanizer == null,
        activeProgress: progress,
        activeWritingPack: writingPack,
        clearWritingPack: writingPack == null,
        activeWritingProgress: writingProgress,
        auditLogs: logs,
      );

      // Refresh remote catalog & check course updates silently without blocking UI.
      refreshCatalog();
      if (installed.isNotEmpty) {
        checkCourseUpdates(silent: true);
      }
    } catch (e) {
      if (!mounted) return;
      state = state.copyWith(
        isLoading: false,
        errorMessage: 'Failed to initialize local state: $e',
      );
    }
  }

  Future<void> refreshCatalog() async {
    final catalog = await _packService.fetchCatalog();
    if (mounted) {
      state = state.copyWith(catalog: catalog);
    }
  }

  Future<bool> downloadAndActivateCourse(String courseId) async {
    if (state.isDownloadingCourse) return false;
    state = state.copyWith(
      isDownloadingCourse: true,
      downloadingCourseId: courseId,
      downloadProgress: 0.0,
      downloadStatusText: 'Connecting to GitHub...',
      clearError: true,
    );

    try {
      final installedState = await _packService.downloadOrUpdateCourse(
        courseId,
        onProgress: (done, total, label) {
          if (!mounted) return;
          state = state.copyWith(
            downloadProgress: total > 0 ? done / total : 0,
            downloadStatusText: label,
          );
        },
      );

      final manifest = CourseManifest.fromJson(installedState.manifestJson);
      final nodes = await _packService.loadInstalledNodes(courseId, manifest);
      final romanizer =
          await _packService.loadInstalledRomanizer(courseId, manifest);
      final progress = _fsrsService.syncPrerequisites(
        courseId: courseId,
        nodes: nodes,
        existing: _packService.loadCourseProgress(courseId),
      );
      await _packService.saveCourseProgress(courseId, progress);

      final nextProfile = state.profile.copyWith(
        activeCourseId: courseId,
        showSubtext: manifest.latinSubtextConfig.defaultEnabled,
      );
      await _saveProfile(nextProfile);
      await _configureTtsForManifest(manifest, nextProfile);

      final nextInstalled =
          Map<String, InstalledCourseState>.from(state.installedCourses)
            ..[courseId] = installedState;
      final nextUpdates =
          Map<String, CourseUpdate>.from(state.availableCourseUpdates)
            ..remove(courseId);
      final writingPack = await _packService.loadWritingPack(
        courseId,
        manifest,
        fetchIfMissing: false,
      );
      final writingProgress = _packService.loadWritingProgress(courseId);

      state = state.copyWith(
        isDownloadingCourse: false,
        clearDownloadingCourseId: true,
        downloadProgress: 1.0,
        downloadStatusText: 'Installed ${manifest.language}',
        profile: nextProfile,
        installedCourses: nextInstalled,
        activeManifest: manifest,
        activeNodes: nodes,
        activeRomanizer: romanizer,
        activeProgress: progress,
        activeWritingPack: writingPack,
        clearWritingPack: writingPack == null,
        activeWritingProgress: writingProgress,
        availableCourseUpdates: nextUpdates,
      );
      return true;
    } catch (e) {
      state = state.copyWith(
        isDownloadingCourse: false,
        clearDownloadingCourseId: true,
        errorMessage: 'Download failed: $e',
      );
      return false;
    }
  }

  Future<void> switchActiveCourse(String courseId) async {
    final installed = state.installedCourses[courseId];
    if (installed == null) return;

    final manifest = CourseManifest.fromJson(installed.manifestJson);
    final nodes = await _packService.loadInstalledNodes(courseId, manifest);
    final romanizer =
        await _packService.loadInstalledRomanizer(courseId, manifest);
    final progress = _fsrsService.syncPrerequisites(
      courseId: courseId,
      nodes: nodes,
      existing: _packService.loadCourseProgress(courseId),
    );
    await _packService.saveCourseProgress(courseId, progress);

    final nextProfile = state.profile.copyWith(activeCourseId: courseId);
    await _saveProfile(nextProfile);
    await _configureTtsForManifest(manifest, nextProfile);
    final writingPack = await _packService.loadWritingPack(
      courseId,
      manifest,
      fetchIfMissing: false,
    );
    final writingProgress = _packService.loadWritingProgress(courseId);

    state = state.copyWith(
      profile: nextProfile,
      activeManifest: manifest,
      activeNodes: nodes,
      activeRomanizer: romanizer,
      activeProgress: progress,
      activeWritingPack: writingPack,
      clearWritingPack: writingPack == null,
      activeWritingProgress: writingProgress,
    );
  }

  Future<void> uninstallCourse(String courseId) async {
    await _packService.uninstallCourse(courseId, deleteProgress: true);
    final nextInstalled =
        Map<String, InstalledCourseState>.from(state.installedCourses)
          ..remove(courseId);
    final nextUpdates =
        Map<String, CourseUpdate>.from(state.availableCourseUpdates)
          ..remove(courseId);

    final nextActiveId =
        nextInstalled.isNotEmpty ? nextInstalled.keys.first : null;
    final nextProfile = state.profile.copyWith(
      activeCourseId: nextActiveId,
      clearActiveCourse: nextActiveId == null,
    );
    await _saveProfile(nextProfile);

    if (nextActiveId != null) {
      final course = nextInstalled[nextActiveId]!;
      final manifest = CourseManifest.fromJson(course.manifestJson);
      final nodes =
          await _packService.loadInstalledNodes(nextActiveId, manifest);
      final romanizer =
          await _packService.loadInstalledRomanizer(nextActiveId, manifest);
      final progress = _fsrsService.syncPrerequisites(
        courseId: nextActiveId,
        nodes: nodes,
        existing: _packService.loadCourseProgress(nextActiveId),
      );
      state = state.copyWith(
        profile: nextProfile,
        installedCourses: nextInstalled,
        activeManifest: manifest,
        activeNodes: nodes,
        activeRomanizer: romanizer,
        activeProgress: progress,
        availableCourseUpdates: nextUpdates,
      );
    } else {
      state = state.copyWith(
        profile: nextProfile,
        installedCourses: nextInstalled,
        clearActiveManifest: true,
        activeNodes: const [],
        clearActiveRomanizer: true,
        activeProgress: const {},
        availableCourseUpdates: nextUpdates,
      );
    }
  }

  Future<Map<String, CourseUpdate>> checkCourseUpdates({
    bool silent = false,
  }) async {
    if (!silent) {
      state = state.copyWith(isCheckingCourseUpdates: true);
    }
    try {
      final updates = await _updateService.checkInstalledCourseUpdates(
        state.installedCourses,
      );
      if (!mounted) return const {};
      state = state.copyWith(
        isCheckingCourseUpdates: false,
        availableCourseUpdates: updates,
      );

      // Automatically apply language updates in the background.
      if (silent && updates.isNotEmpty) {
        for (final update in updates.values) {
          await applyCourseUpdate(update, background: true);
        }
      }
      return updates;
    } catch (_) {
      if (mounted) {
        state = state.copyWith(isCheckingCourseUpdates: false);
      }
      return const {};
    }
  }

  Future<bool> applyCourseUpdate(
    CourseUpdate update, {
    bool background = false,
  }) async {
    // Deduplicate concurrent background & manual updates for the same course.
    final existingFuture = _inFlightCourseUpdates[update.courseId];
    if (existingFuture != null) {
      if (!background) {
        state = state.copyWith(
          isDownloadingCourse: true,
          downloadingCourseId: update.courseId,
          downloadStatusText: 'Finishing ${update.languageName} update...',
          clearError: true,
        );
      }
      final ok = await existingFuture;
      if (!background && mounted) {
        state = state.copyWith(
          isDownloadingCourse: false,
          clearDownloadingCourseId: true,
        );
      }
      return ok;
    }

    if (!background && state.isDownloadingCourse) return false;
    final future = _runCourseUpdate(update, background: background);
    _inFlightCourseUpdates[update.courseId] = future;
    try {
      return await future;
    } finally {
      _inFlightCourseUpdates.remove(update.courseId);
    }
  }

  Future<bool> _runCourseUpdate(
    CourseUpdate update, {
    required bool background,
  }) async {
    if (!background) {
      state = state.copyWith(
        isDownloadingCourse: true,
        downloadingCourseId: update.courseId,
        downloadProgress: 0.0,
        downloadStatusText: 'Updating ${update.languageName}...',
        clearError: true,
      );
    }

    try {
      final updatedState = await _updateService.applyCourseUpdate(
        update,
        onProgress: background
            ? null
            : (done, total, label) {
                if (!mounted) return;
                state = state.copyWith(
                  downloadProgress: total > 0 ? done / total : 0,
                  downloadStatusText: label,
                );
              },
      );

      final nextInstalled =
          Map<String, InstalledCourseState>.from(state.installedCourses)
            ..[update.courseId] = updatedState;
      final nextUpdates =
          Map<String, CourseUpdate>.from(state.availableCourseUpdates)
            ..remove(update.courseId);

      CourseManifest? manifest = state.activeManifest;
      List<CourseNode> nodes = state.activeNodes;
      Romanizer? romanizer = state.activeRomanizer;
      Map<String, NodeProgress> progress = state.activeProgress;
      WritingPack? writingPack = state.activeWritingPack;
      if (state.activeCourseId == update.courseId) {
        manifest = CourseManifest.fromJson(updatedState.manifestJson);
        nodes = await _packService.loadInstalledNodes(update.courseId, manifest);
        romanizer = await _packService.loadInstalledRomanizer(
          update.courseId,
          manifest,
        );
        progress = _fsrsService.syncPrerequisites(
          courseId: update.courseId,
          nodes: nodes,
          existing: _packService.loadCourseProgress(update.courseId),
        );
        await _packService.saveCourseProgress(update.courseId, progress);
        writingPack = await _packService.loadWritingPack(
          update.courseId,
          manifest,
          fetchIfMissing: true,
        );
      }

      if (!mounted) return true;
      state = state.copyWith(
        isDownloadingCourse: background ? null : false,
        clearDownloadingCourseId: !background,
        installedCourses: nextInstalled,
        availableCourseUpdates: nextUpdates,
        activeManifest: manifest,
        activeNodes: nodes,
        activeRomanizer: romanizer,
        activeProgress: progress,
        activeWritingPack: writingPack,
      );
      return true;
    } catch (e, st) {
      debugPrint('[CourseUpdate] FAILED for ${update.courseId}: $e\n$st');
      if (!mounted) return false;
      state = state.copyWith(
        isDownloadingCourse: background ? null : false,
        clearDownloadingCourseId: !background,
        errorMessage: background ? null : 'Course update failed: $e',
      );
      return false;
    }
  }

  CourseUpdate? simulateCourseUpdate() {
    final active = state.activeCourseState;
    if (active == null) return null;
    final sim = _updateService.buildSimulatedUpdate(
      installed: active,
      manifest: state.activeManifest,
    );
    final nextUpdates =
        Map<String, CourseUpdate>.from(state.availableCourseUpdates)
          ..[active.courseId] = sim;
    state = state.copyWith(availableCourseUpdates: nextUpdates);
    return sim;
  }

  Future<LessonCompletionOutcome?> completeLesson({
    required CourseNode node,
    required CourseLesson lesson,
    required double accuracyRate,
    required int durationSeconds,
  }) async {
    final activeCourse = state.activeCourseState;
    if (activeCourse == null) return null;

    final outcome = _fsrsService.recordLessonCompletion(
      profile: state.profile,
      courseState: activeCourse,
      allNodes: state.activeNodes,
      currentProgress: state.activeProgress,
      node: node,
      lesson: lesson,
      accuracyRate: accuracyRate,
      durationSeconds: durationSeconds,
    );

    await _saveProfile(outcome.updatedProfile);
    await Zone.root.run(() async {
      await HiveBoxes.installedCoursesBox
          .put(activeCourse.courseId, outcome.updatedCourse.toMap());
      await _packService.saveCourseProgress(
        activeCourse.courseId,
        outcome.updatedProgressByNode,
      );
      await HiveBoxes.lessonAuditLogBox
          .put(outcome.auditEntry.logId, outcome.auditEntry.toMap());
    });

    final nextInstalled =
        Map<String, InstalledCourseState>.from(state.installedCourses)
          ..[activeCourse.courseId] = outcome.updatedCourse;
    final nextLogs = [outcome.auditEntry, ...state.auditLogs];

    state = state.copyWith(
      profile: outcome.updatedProfile,
      installedCourses: nextInstalled,
      activeProgress: outcome.updatedProgressByNode,
      auditLogs: nextLogs,
    );
    return outcome;
  }

  Future<void> completeReviewForNode({
    required CourseNode node,
    required double accuracyRate,
  }) async {
    final courseId = state.activeCourseId;
    if (courseId == null) return;
    final current = state.activeProgress[node.nodeId];
    if (current == null) return;

    final updated = _fsrsService.recordReviewCompletion(
      current: current,
      accuracyRate: accuracyRate,
      reviewIntervalsHours: node.pacing.reviewIntervalsHours,
    );
    final nextProgress = Map<String, NodeProgress>.from(state.activeProgress)
      ..[node.nodeId] = updated;
    await _packService.saveCourseProgress(courseId, nextProgress);
    state = state.copyWith(activeProgress: nextProgress);
  }

  Future<void> updatePreferences({
    String? displayName,
    bool? showSubtext,
    bool? autoPlayTts,
    double? ttsSpeedMultiplier,
  }) async {
    final next = state.profile.copyWith(
      displayName: displayName,
      hasSetUsername: displayName != null && displayName.trim().isNotEmpty
          ? true
          : null,
      showSubtext: showSubtext,
      autoPlayTts: autoPlayTts,
      ttsSpeedMultiplier: ttsSpeedMultiplier,
    );
    await _saveProfile(next);
    state = state.copyWith(profile: next);
  }

  Future<void> unlockAllActiveNodesForDebug() async {
    final courseId = state.activeCourseId;
    if (courseId == null) return;
    final nextProgress = Map<String, NodeProgress>.from(state.activeProgress);
    for (final node in state.activeNodes) {
      final existing = nextProgress[node.nodeId] ??
          NodeProgress(courseId: courseId, nodeId: node.nodeId);
      if (existing.status == NodeStatus.locked) {
        nextProgress[node.nodeId] =
            existing.copyWith(status: NodeStatus.available);
      }
    }
    await _packService.saveCourseProgress(courseId, nextProgress);
    state = state.copyWith(activeProgress: nextProgress);
  }

  Future<void> resetActiveCourseProgress() async {
    final active = state.activeCourseState;
    if (active == null) return;
    await HiveBoxes.courseProgressBox(active.courseId).clear();
    await HiveBoxes.courseWritingBox(active.courseId).clear();

    final resetCourse = active.copyWith(
      activeLearningDays: 0,
      clearLastLearningDate: true,
      courseXp: 0,
    );
    await HiveBoxes.installedCoursesBox.put(active.courseId, resetCourse.toMap());
    final nextInstalled =
        Map<String, InstalledCourseState>.from(state.installedCourses)
          ..[active.courseId] = resetCourse;

    final synced = _fsrsService.syncPrerequisites(
      courseId: active.courseId,
      nodes: state.activeNodes,
      existing: const {},
    );
    await _packService.saveCourseProgress(active.courseId, synced);

    state = state.copyWith(
      installedCourses: nextInstalled,
      activeProgress: synced,
      activeWritingProgress: const {},
    );
  }

  /// Lazily downloads `writing_strokes.json` for an installed pack if not yet cached on disk.
  Future<WritingPack?> ensureWritingPackLoaded() async {
    if (state.activeWritingPack != null) return state.activeWritingPack;
    final courseId = state.activeCourseId;
    if (courseId == null) return null;
    final pack = await _packService.loadWritingPack(
      courseId,
      state.activeManifest,
      fetchIfMissing: true,
    );
    if (pack != null && mounted) {
      state = state.copyWith(
        activeWritingPack: pack,
        activeWritingProgress: _packService.loadWritingProgress(courseId),
      );
    }
    return pack;
  }

  /// Persists the learner's last active hub view (`levels`, `skill_path`, `writing_studio`).
  Future<void> setLastActiveView({
    required String view,
    String? levelId,
    bool clearLevel = false,
  }) async {
    final nextProfile = state.profile.copyWith(
      lastActiveView: view,
      lastActiveLevelId: levelId,
      clearLastActiveLevel: clearLevel,
    );
    if (mounted) {
      state = state.copyWith(profile: nextProfile);
    }
    try {
      await _saveProfile(nextProfile);
    } catch (_) {}
  }

  /// Persists character mastery from the 15-exercise recognition + writing studio
  /// and increments Active Learning Days once per calendar day (non-punitive).
  ///
  /// Accuracy is computed purely from **recognition exercises** — writing neatness
  /// is never counted or penalized.
  Future<void> recordWritingSession({
    required String char,
    required int exercisesCompleted,
    required int totalExercises,
    required int recognitionCorrect,
    required int recognitionTotal,
    required bool traceCompleted,
    required bool recallCompleted,
    int xpEarned = 25,
    DateTime? now,
  }) async {
    final course = state.activeCourseState;
    if (course == null) return;
    final courseId = course.courseId;
    final clock = now ?? DateTime.now();
    final todayYmd = FsrsService.formatYmd(clock);

    final existing = state.activeWritingProgress[char] ??
        WritingProgress(courseId: courseId, char: char);
    final sessionAcc = recognitionTotal > 0
        ? (recognitionCorrect / recognitionTotal).clamp(0.0, 1.0)
        : existing.recognitionAccuracy;

    final updated = existing.copyWith(
      practiceCount: existing.practiceCount + 1,
      exercisesCompleted: exercisesCompleted > existing.exercisesCompleted
          ? exercisesCompleted
          : existing.exercisesCompleted,
      totalExercises: totalExercises,
      recognitionCorrect: recognitionCorrect,
      recognitionTotal: recognitionTotal,
      traceCompleted: existing.traceCompleted || traceCompleted,
      recallCompleted: existing.recallCompleted || recallCompleted,
      bestAccuracy:
          sessionAcc > existing.bestAccuracy ? sessionAcc : existing.bestAccuracy,
      lastPracticedEpoch: clock.millisecondsSinceEpoch ~/ 1000,
    );
    await _packService.saveWritingProgress(courseId, updated);

    final nextWritingMap =
        Map<String, WritingProgress>.from(state.activeWritingProgress)
          ..[char] = updated;

    final courseDayIncrement = course.lastLearningDate == todayYmd ? 0 : 1;
    final globalDayIncrement =
        state.profile.lastGlobalLearningDate == todayYmd ? 0 : 1;

    final nextCourse = course.copyWith(
      courseXp: course.courseXp + xpEarned,
      activeLearningDays: course.activeLearningDays + courseDayIncrement,
      lastLearningDate: todayYmd,
    );
    final nextProfile = state.profile.copyWith(
      totalXp: state.profile.totalXp + xpEarned,
      totalActiveLearningDays:
          state.profile.totalActiveLearningDays + globalDayIncrement,
      lastGlobalLearningDate: todayYmd,
    );
    await HiveBoxes.installedCoursesBox.put(courseId, nextCourse.toMap());
    await _saveProfile(nextProfile);

    final nextInstalled =
        Map<String, InstalledCourseState>.from(state.installedCourses)
          ..[courseId] = nextCourse;

    if (mounted) {
      state = state.copyWith(
        profile: nextProfile,
        installedCourses: nextInstalled,
        activeWritingProgress: nextWritingMap,
      );
    }
  }

  /// Legacy single-stroke helper retained for backward compatibility.
  Future<void> recordWritingPractice({
    required String char,
    required bool isRecallMode,
    required double accuracy,
    int xpEarned = 5,
    DateTime? now,
  }) async {
    final course = state.activeCourseState;
    if (course == null) return;
    final courseId = course.courseId;
    final clock = now ?? DateTime.now();
    final todayYmd = FsrsService.formatYmd(clock);

    final existing = state.activeWritingProgress[char] ??
        WritingProgress(courseId: courseId, char: char);
    final updated = existing.copyWith(
      practiceCount: existing.practiceCount + 1,
      traceCompleted: existing.traceCompleted || !isRecallMode,
      recallCompleted: existing.recallCompleted || isRecallMode,
      bestAccuracy: accuracy > existing.bestAccuracy ? accuracy : existing.bestAccuracy,
      lastPracticedEpoch: clock.millisecondsSinceEpoch ~/ 1000,
    );
    await _packService.saveWritingProgress(courseId, updated);

    final nextWritingMap =
        Map<String, WritingProgress>.from(state.activeWritingProgress)
          ..[char] = updated;

    final courseDayIncrement = course.lastLearningDate == todayYmd ? 0 : 1;
    final globalDayIncrement =
        state.profile.lastGlobalLearningDate == todayYmd ? 0 : 1;

    final nextCourse = course.copyWith(
      courseXp: course.courseXp + xpEarned,
      activeLearningDays: course.activeLearningDays + courseDayIncrement,
      lastLearningDate: todayYmd,
    );
    final nextProfile = state.profile.copyWith(
      totalXp: state.profile.totalXp + xpEarned,
      totalActiveLearningDays:
          state.profile.totalActiveLearningDays + globalDayIncrement,
      lastGlobalLearningDate: todayYmd,
    );
    await HiveBoxes.installedCoursesBox.put(courseId, nextCourse.toMap());
    await _saveProfile(nextProfile);

    final nextInstalled =
        Map<String, InstalledCourseState>.from(state.installedCourses)
          ..[courseId] = nextCourse;

    if (mounted) {
      state = state.copyWith(
        profile: nextProfile,
        installedCourses: nextInstalled,
        activeWritingProgress: nextWritingMap,
      );
    }
  }

  /// Persists a passed level gate test unlock for the active course.
  Future<void> unlockCourseLevel(String levelId) async {
    final course = state.activeCourseState;
    if (course == null) return;
    if (course.unlockedLevels.contains(levelId)) return;

    final updated = course.copyWith(
      unlockedLevels: [...course.unlockedLevels, levelId],
    );
    await HiveBoxes.installedCoursesBox.put(course.courseId, updated.toMap());
    final nextInstalled =
        Map<String, InstalledCourseState>.from(state.installedCourses)
          ..[course.courseId] = updated;
    if (mounted) {
      state = state.copyWith(installedCourses: nextInstalled);
    }
  }

  Future<void> wipeAllAppData() async {
    await HiveBoxes.clearAllData();
    state = const PlatypusState(isLoading: false);
  }

  String exportProgressBackupJson() {
    final courseProgressExport = <String, dynamic>{};
    for (final id in state.installedCourses.keys) {
      final map = _packService.loadCourseProgress(id);
      courseProgressExport[id] = {
        for (final e in map.entries) e.key: e.value.toMap(),
      };
    }

    return const JsonEncoder.withIndent('  ').convert({
      'backup_schema': 1,
      'exported_at': DateTime.now().toIso8601String(),
      'profile': state.profile.toMap(),
      'courses': {
        for (final e in state.installedCourses.entries)
          e.key: {
            'course_version': e.value.courseVersion,
            'active_learning_days': e.value.activeLearningDays,
            'last_learning_date': e.value.lastLearningDate,
            'course_xp': e.value.courseXp,
          },
      },
      'node_progress': courseProgressExport,
      'audit_logs': state.auditLogs.map((e) => e.toMap()).toList(),
    });
  }

  Future<int> importProgressBackupJson(String jsonString) async {
    final decoded = jsonDecode(jsonString) as Map<String, dynamic>;
    final rawProfile = decoded['profile'] as Map<String, dynamic>?;
    if (rawProfile != null) {
      final restoredProfile = UserProfile.fromMap(rawProfile);
      await _saveProfile(restoredProfile);
    }

    var restoredNodesCount = 0;
    final rawNodeProgress =
        decoded['node_progress'] as Map<String, dynamic>? ?? const {};
    for (final courseEntry in rawNodeProgress.entries) {
      final courseId = courseEntry.key;
      if (!state.installedCourses.containsKey(courseId)) continue;
      final nodesMap = courseEntry.value as Map<String, dynamic>? ?? const {};
      final parsed = <String, NodeProgress>{};
      for (final nodeEntry in nodesMap.entries) {
        parsed[nodeEntry.key] =
            NodeProgress.fromMap(nodeEntry.value as Map<String, dynamic>);
        restoredNodesCount++;
      }
      await _packService.saveCourseProgress(courseId, parsed);
    }

    final rawCourses = decoded['courses'] as Map<String, dynamic>? ?? const {};
    for (final entry in rawCourses.entries) {
      final existing = state.installedCourses[entry.key];
      if (existing != null && entry.value is Map<String, dynamic>) {
        final data = entry.value as Map<String, dynamic>;
        final updated = existing.copyWith(
          activeLearningDays:
              (data['active_learning_days'] as num?)?.toInt() ??
                  existing.activeLearningDays,
          lastLearningDate: data['last_learning_date'] as String?,
          courseXp: (data['course_xp'] as num?)?.toInt() ?? existing.courseXp,
        );
        await HiveBoxes.installedCoursesBox.put(entry.key, updated.toMap());
      }
    }

    final rawLogs = decoded['audit_logs'] as List<dynamic>? ?? const [];
    for (final rawLog in rawLogs) {
      if (rawLog is Map<String, dynamic>) {
        final entry = LessonAuditEntry.fromMap(rawLog);
        await HiveBoxes.lessonAuditLogBox.put(entry.logId, entry.toMap());
      }
    }

    await initialize();
    return restoredNodesCount;
  }

  Future<void> _configureTtsForManifest(
    CourseManifest manifest,
    UserProfile profile,
  ) async {
    final tts = manifest.ttsEngineConfig;
    await NativeTtsService.instance.configure(
      locale: tts.locale,
      speechRate: tts.speechRate * profile.ttsSpeedMultiplier,
      pitch: tts.pitch,
    );
  }

  UserProfile _loadProfile() {
    final raw = HiveBoxes.userProfileBox.get(HiveBoxes.profileDocKey);
    if (raw is Map) return UserProfile.fromMap(raw);
    return const UserProfile();
  }

  Future<void> _saveProfile(UserProfile profile) {
    final map = profile.toMap();
    return Zone.root.run(
      () => HiveBoxes.userProfileBox.put(HiveBoxes.profileDocKey, map),
    );
  }

  Map<String, InstalledCourseState> _loadInstalledCourses() {
    final result = <String, InstalledCourseState>{};
    for (final key in HiveBoxes.installedCoursesBox.keys) {
      final raw = HiveBoxes.installedCoursesBox.get(key);
      if (key is String && raw is Map) {
        result[key] = InstalledCourseState.fromMap(raw);
      }
    }
    return result;
  }

  List<LessonAuditEntry> _loadAuditLogs() {
    final logs = <LessonAuditEntry>[];
    for (final raw in HiveBoxes.lessonAuditLogBox.values) {
      if (raw is Map) {
        logs.add(LessonAuditEntry.fromMap(raw));
      }
    }
    logs.sort((a, b) => b.completedAtEpoch.compareTo(a.completedAtEpoch));
    return logs;
  }
}

// ---------------------------------------------------------------------------
// App Binary Update Riverpod Controller (Lycoris / AttendMate / Canele pattern)
// ---------------------------------------------------------------------------

class AppUpdateState {
  const AppUpdateState({
    this.isChecking = false,
    this.isDownloading = false,
    this.downloadProgress = 0.0,
    this.availableUpdate,
    this.currentVersion = '0.1.0',
    this.currentBuildNumber = 1,
    this.hasChecked = false,
    this.errorMessage,
  });

  final bool isChecking;
  final bool isDownloading;
  final double downloadProgress;
  final AppUpdate? availableUpdate;
  final String currentVersion;
  final int currentBuildNumber;
  final bool hasChecked;
  final String? errorMessage;

  AppUpdateState copyWith({
    bool? isChecking,
    bool? isDownloading,
    double? downloadProgress,
    AppUpdate? availableUpdate,
    bool clearAvailableUpdate = false,
    String? currentVersion,
    int? currentBuildNumber,
    bool? hasChecked,
    String? errorMessage,
    bool clearError = false,
  }) {
    return AppUpdateState(
      isChecking: isChecking ?? this.isChecking,
      isDownloading: isDownloading ?? this.isDownloading,
      downloadProgress: downloadProgress ?? this.downloadProgress,
      availableUpdate: clearAvailableUpdate
          ? null
          : (availableUpdate ?? this.availableUpdate),
      currentVersion: currentVersion ?? this.currentVersion,
      currentBuildNumber: currentBuildNumber ?? this.currentBuildNumber,
      hasChecked: hasChecked ?? this.hasChecked,
      errorMessage: clearError ? null : (errorMessage ?? this.errorMessage),
    );
  }
}

final appUpdateServiceProvider = Provider<AppUpdateService>((ref) {
  return AppUpdateService();
});

final appUpdateProvider =
    StateNotifierProvider<AppUpdateController, AppUpdateState>((ref) {
  return AppUpdateController(ref.watch(appUpdateServiceProvider));
});

class AppUpdateController extends StateNotifier<AppUpdateState> {
  AppUpdateController(this._service) : super(const AppUpdateState()) {
    _loadPackageInfo();
  }

  final AppUpdateService _service;

  Future<void> _loadPackageInfo() async {
    try {
      final info = await PackageInfo.fromPlatform();
      state = state.copyWith(
        currentVersion: info.version,
        currentBuildNumber: int.tryParse(info.buildNumber) ?? 1,
      );
    } catch (_) {}
  }

  Future<AppUpdate?> checkSilentlyOnLaunch() async {
    if (kDebugMode) return null;
    await _loadPackageInfo();
    final update = await _service.checkForUpdate(respectDeferral: true);
    if (mounted && update != null) {
      state = state.copyWith(availableUpdate: update, hasChecked: true);
    }
    return update;
  }

  Future<AppUpdate?> checkForUpdatesManual() async {
    state = state.copyWith(isChecking: true, clearError: true);
    try {
      await _loadPackageInfo();
      final update = await _service.checkForUpdate(respectDeferral: false);
      state = state.copyWith(
        isChecking: false,
        hasChecked: true,
        availableUpdate: update,
        clearAvailableUpdate: update == null,
      );
      return update;
    } catch (e) {
      state = state.copyWith(
        isChecking: false,
        hasChecked: true,
        errorMessage: e.toString(),
      );
      return null;
    }
  }

  Future<AppUpdate> prepareSimulatedUpdate() async {
    await _loadPackageInfo();
    return _service.fetchLatestReleaseForSimulation();
  }

  Future<InstallResult> downloadAndInstall(AppUpdate update) async {
    state = state.copyWith(
      isDownloading: true,
      downloadProgress: 0.0,
      clearError: true,
    );
    try {
      final file = await _service.downloadAPK(
        update.version,
        downloadUrl: update.downloadUrl,
        onProgress: (p) {
          if (mounted) state = state.copyWith(downloadProgress: p);
        },
      );
      if (file == null) {
        state = state.copyWith(
          isDownloading: false,
          errorMessage: 'Failed to download APK package.',
        );
        return InstallResult.failed;
      }
      state = state.copyWith(isDownloading: false, downloadProgress: 1.0);
      return await _service.installAPK(file);
    } catch (e) {
      state = state.copyWith(isDownloading: false, errorMessage: e.toString());
      return InstallResult.failed;
    }
  }

  Future<void> openInstallPermissionSettings() =>
      _service.openInstallPermissionSettings();

  Future<void> deferUpdate() => _service.deferUpdate();
}
