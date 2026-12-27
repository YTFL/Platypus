/// Local learner profile, installed pack tracking, FSRS node state, and audit logs.
class UserProfile {
  const UserProfile({
    this.displayName = 'Platypus Learner',
    this.hasSetUsername = false,
    this.activeCourseId,
    this.totalXp = 0,
    this.totalActiveLearningDays = 0,
    this.lastGlobalLearningDate,
    this.showSubtext = true,
    this.autoPlayTts = true,
    this.ttsSpeedMultiplier = 1.0,
    this.updateDeferredUntilIso,
    this.lastUpdateCheckAtIso,
    this.lastActiveView,
    this.lastActiveLevelId,
  });

  factory UserProfile.fromMap(Map<dynamic, dynamic> map) {
    final name = map['display_name'] as String? ?? 'Platypus Learner';
    return UserProfile(
      displayName: name,
      hasSetUsername: map['has_set_username'] as bool? ??
          (name.trim().isNotEmpty && name != 'Platypus Learner'),
      activeCourseId: map['active_course_id'] as String?,
      totalXp: (map['total_xp'] as num?)?.toInt() ?? 0,
      totalActiveLearningDays:
          (map['total_active_learning_days'] as num?)?.toInt() ?? 0,
      lastGlobalLearningDate: map['last_global_learning_date'] as String?,
      showSubtext: map['show_subtext'] as bool? ?? true,
      autoPlayTts: map['auto_play_tts'] as bool? ?? true,
      ttsSpeedMultiplier:
          (map['tts_speed_multiplier'] as num?)?.toDouble() ?? 1.0,
      updateDeferredUntilIso: map['update_deferred_until'] as String?,
      lastUpdateCheckAtIso: map['last_update_check_at'] as String?,
      lastActiveView: map['last_active_view'] as String?,
      lastActiveLevelId: map['last_active_level_id'] as String?,
    );
  }

  final String displayName;
  final bool hasSetUsername;
  final String? activeCourseId;
  final int totalXp;
  final int totalActiveLearningDays;
  final String? lastGlobalLearningDate;
  final bool showSubtext;
  final bool autoPlayTts;
  final double ttsSpeedMultiplier;
  final String? updateDeferredUntilIso;
  final String? lastUpdateCheckAtIso;

  /// Persisted landing view: `'levels'`, `'skill_path'`, or `'writing_studio'`.
  final String? lastActiveView;

  /// Persisted level ID when restoring `'skill_path'` (e.g. `'N5'`).
  final String? lastActiveLevelId;

  DateTime? get updateDeferredUntil => updateDeferredUntilIso == null
      ? null
      : DateTime.tryParse(updateDeferredUntilIso!);

  DateTime? get lastUpdateCheckAt => lastUpdateCheckAtIso == null
      ? null
      : DateTime.tryParse(lastUpdateCheckAtIso!);

  Map<String, dynamic> toMap() => {
        'display_name': displayName,
        'has_set_username': hasSetUsername,
        'active_course_id': activeCourseId,
        'total_xp': totalXp,
        'total_active_learning_days': totalActiveLearningDays,
        'last_global_learning_date': lastGlobalLearningDate,
        'show_subtext': showSubtext,
        'auto_play_tts': autoPlayTts,
        'tts_speed_multiplier': ttsSpeedMultiplier,
        'update_deferred_until': updateDeferredUntilIso,
        'last_update_check_at': lastUpdateCheckAtIso,
        'last_active_view': lastActiveView,
        'last_active_level_id': lastActiveLevelId,
      };

  UserProfile copyWith({
    String? displayName,
    bool? hasSetUsername,
    String? activeCourseId,
    bool clearActiveCourse = false,
    int? totalXp,
    int? totalActiveLearningDays,
    String? lastGlobalLearningDate,
    bool? showSubtext,
    bool? autoPlayTts,
    double? ttsSpeedMultiplier,
    String? updateDeferredUntilIso,
    bool clearUpdateDeferral = false,
    String? lastUpdateCheckAtIso,
    String? lastActiveView,
    String? lastActiveLevelId,
    bool clearLastActiveLevel = false,
  }) {
    return UserProfile(
      displayName: displayName ?? this.displayName,
      hasSetUsername: hasSetUsername ?? this.hasSetUsername,
      activeCourseId:
          clearActiveCourse ? null : (activeCourseId ?? this.activeCourseId),
      totalXp: totalXp ?? this.totalXp,
      totalActiveLearningDays:
          totalActiveLearningDays ?? this.totalActiveLearningDays,
      lastGlobalLearningDate:
          lastGlobalLearningDate ?? this.lastGlobalLearningDate,
      showSubtext: showSubtext ?? this.showSubtext,
      autoPlayTts: autoPlayTts ?? this.autoPlayTts,
      ttsSpeedMultiplier: ttsSpeedMultiplier ?? this.ttsSpeedMultiplier,
      updateDeferredUntilIso: clearUpdateDeferral
          ? null
          : (updateDeferredUntilIso ?? this.updateDeferredUntilIso),
      lastUpdateCheckAtIso: lastUpdateCheckAtIso ?? this.lastUpdateCheckAtIso,
      lastActiveView: lastActiveView ?? this.lastActiveView,
      lastActiveLevelId: clearLastActiveLevel
          ? null
          : (lastActiveLevelId ?? this.lastActiveLevelId),
    );
  }
}

/// Tracks an installed language pack's version, local path, and active-days counter.
class InstalledCourseState {
  const InstalledCourseState({
    required this.courseId,
    required this.courseVersion,
    required this.installedAtIso,
    this.activeLearningDays = 0,
    this.lastLearningDate,
    this.courseXp = 0,
    this.nodeVersions = const {},
    this.manifestJson = const {},
    this.unlockedLevels = const [],
  });

  factory InstalledCourseState.fromMap(Map<dynamic, dynamic> map) {
    final rawVersions = map['node_versions'] as Map<dynamic, dynamic>? ?? {};
    final rawManifest = map['manifest_json'] as Map<dynamic, dynamic>? ?? {};
    final rawUnlocked = map['unlocked_levels'] as List<dynamic>? ?? const [];
    return InstalledCourseState(
      courseId: map['course_id'] as String,
      courseVersion: map['course_version'] as String? ?? '0.1.0',
      installedAtIso: map['installed_at'] as String? ?? '',
      activeLearningDays: (map['active_learning_days'] as num?)?.toInt() ?? 0,
      lastLearningDate: map['last_learning_date'] as String?,
      courseXp: (map['course_xp'] as num?)?.toInt() ?? 0,
      nodeVersions: rawVersions
          .map((k, v) => MapEntry(k.toString(), v.toString())),
      manifestJson: _deepStringKeyedMap(rawManifest),
      unlockedLevels: rawUnlocked.map((e) => e.toString()).toList(),
    );
  }

  final String courseId;
  final String courseVersion;
  final String installedAtIso;
  final int activeLearningDays;
  final String? lastLearningDate;
  final int courseXp;
  final Map<String, String> nodeVersions;
  final Map<String, dynamic> manifestJson;
  final List<String> unlockedLevels;

  Map<String, dynamic> toMap() => {
        'course_id': courseId,
        'course_version': courseVersion,
        'installed_at': installedAtIso,
        'active_learning_days': activeLearningDays,
        'last_learning_date': lastLearningDate,
        'course_xp': courseXp,
        'node_versions': nodeVersions,
        'manifest_json': manifestJson,
        'unlocked_levels': unlockedLevels,
      };

  InstalledCourseState copyWith({
    String? courseVersion,
    String? installedAtIso,
    int? activeLearningDays,
    String? lastLearningDate,
    bool clearLastLearningDate = false,
    int? courseXp,
    Map<String, String>? nodeVersions,
    Map<String, dynamic>? manifestJson,
    List<String>? unlockedLevels,
  }) {
    return InstalledCourseState(
      courseId: courseId,
      courseVersion: courseVersion ?? this.courseVersion,
      installedAtIso: installedAtIso ?? this.installedAtIso,
      activeLearningDays: activeLearningDays ?? this.activeLearningDays,
      lastLearningDate: clearLastLearningDate
          ? null
          : (lastLearningDate ?? this.lastLearningDate),
      courseXp: courseXp ?? this.courseXp,
      nodeVersions: nodeVersions ?? this.nodeVersions,
      manifestJson: manifestJson ?? this.manifestJson,
      unlockedLevels: unlockedLevels ?? this.unlockedLevels,
    );
  }
}

enum NodeStatus {
  locked('LOCKED'),
  available('AVAILABLE'),
  inProgress('IN_PROGRESS'),
  mastered('MASTERED');

  const NodeStatus(this.wireValue);
  final String wireValue;

  static NodeStatus fromWire(String? value) {
    return NodeStatus.values.firstWhere(
      (s) => s.wireValue == value,
      orElse: () => NodeStatus.locked,
    );
  }
}

/// Per-node mastery, lesson completion checklist, and FSRS memory parameters.
class NodeProgress {
  const NodeProgress({
    required this.courseId,
    required this.nodeId,
    this.status = NodeStatus.locked,
    this.crownLevel = 0,
    this.completedLessons = const [],
    this.fsrsStability = 0.40,
    this.fsrsDifficulty = 5.00,
    this.lastReviewedEpoch,
    this.nextReviewEpoch,
  });

  factory NodeProgress.fromMap(Map<dynamic, dynamic> map) {
    final rawLessons = map['completed_lessons'] as List<dynamic>? ?? const [];
    return NodeProgress(
      courseId: map['course_id'] as String,
      nodeId: map['node_id'] as String,
      status: NodeStatus.fromWire(map['status'] as String?),
      crownLevel: (map['crown_level'] as num?)?.toInt() ?? 0,
      completedLessons:
          rawLessons.map((e) => (e as num).toInt()).toList(growable: false),
      fsrsStability: (map['fsrs_stability'] as num?)?.toDouble() ?? 0.40,
      fsrsDifficulty: (map['fsrs_difficulty'] as num?)?.toDouble() ?? 5.00,
      lastReviewedEpoch: (map['last_reviewed_epoch'] as num?)?.toInt(),
      nextReviewEpoch: (map['next_review_epoch'] as num?)?.toInt(),
    );
  }

  final String courseId;
  final String nodeId;
  final NodeStatus status;
  final int crownLevel;
  final List<int> completedLessons;
  final double fsrsStability;
  final double fsrsDifficulty;
  final int? lastReviewedEpoch;
  final int? nextReviewEpoch;

  bool isReviewDueAt(int epochSeconds) {
    if (status != NodeStatus.inProgress && status != NodeStatus.mastered) {
      return false;
    }
    return nextReviewEpoch != null && nextReviewEpoch! <= epochSeconds;
  }

  Map<String, dynamic> toMap() => {
        'course_id': courseId,
        'node_id': nodeId,
        'status': status.wireValue,
        'crown_level': crownLevel,
        'completed_lessons': completedLessons,
        'fsrs_stability': fsrsStability,
        'fsrs_difficulty': fsrsDifficulty,
        'last_reviewed_epoch': lastReviewedEpoch,
        'next_review_epoch': nextReviewEpoch,
      };

  NodeProgress copyWith({
    NodeStatus? status,
    int? crownLevel,
    List<int>? completedLessons,
    double? fsrsStability,
    double? fsrsDifficulty,
    int? lastReviewedEpoch,
    int? nextReviewEpoch,
  }) {
    return NodeProgress(
      courseId: courseId,
      nodeId: nodeId,
      status: status ?? this.status,
      crownLevel: crownLevel ?? this.crownLevel,
      completedLessons: completedLessons ?? this.completedLessons,
      fsrsStability: fsrsStability ?? this.fsrsStability,
      fsrsDifficulty: fsrsDifficulty ?? this.fsrsDifficulty,
      lastReviewedEpoch: lastReviewedEpoch ?? this.lastReviewedEpoch,
      nextReviewEpoch: nextReviewEpoch ?? this.nextReviewEpoch,
    );
  }
}

/// Summary of Course Crowns earned at 1 Course Crown per 5 Node Crowns.
class CourseCrownSummary {
  const CourseCrownSummary({
    required this.totalNodeCrowns,
    required this.courseCrowns,
    required this.progressTowardNext,
  });

  final int totalNodeCrowns;
  final int courseCrowns;
  final int progressTowardNext;
}

/// Audit log row recorded after every completed lesson or review.
class LessonAuditEntry {
  const LessonAuditEntry({
    required this.logId,
    required this.courseId,
    required this.nodeId,
    required this.lessonNumber,
    required this.lessonTitle,
    required this.accuracyRate,
    required this.durationSeconds,
    required this.xpEarned,
    required this.completedAtEpoch,
  });

  factory LessonAuditEntry.fromMap(Map<dynamic, dynamic> map) {
    return LessonAuditEntry(
      logId: map['log_id'] as String,
      courseId: map['course_id'] as String,
      nodeId: map['node_id'] as String,
      lessonNumber: (map['lesson_number'] as num).toInt(),
      lessonTitle: map['lesson_title'] as String? ?? '',
      accuracyRate: (map['accuracy_rate'] as num).toDouble(),
      durationSeconds: (map['duration_seconds'] as num).toInt(),
      xpEarned: (map['xp_earned'] as num).toInt(),
      completedAtEpoch: (map['completed_at'] as num).toInt(),
    );
  }

  final String logId;
  final String courseId;
  final String nodeId;
  final int lessonNumber;
  final String lessonTitle;
  final double accuracyRate;
  final int durationSeconds;
  final int xpEarned;
  final int completedAtEpoch;

  Map<String, dynamic> toMap() => {
        'log_id': logId,
        'course_id': courseId,
        'node_id': nodeId,
        'lesson_number': lessonNumber,
        'lesson_title': lessonTitle,
        'accuracy_rate': accuracyRate,
        'duration_seconds': durationSeconds,
        'xp_earned': xpEarned,
        'completed_at': completedAtEpoch,
      };
}

/// Recursively converts Hive dynamic maps into `Map<String, dynamic>` for JSON decoding.
Map<String, dynamic> deepStringKeyedMap(Map<dynamic, dynamic> raw) =>
    _deepStringKeyedMap(raw);

Map<String, dynamic> _deepStringKeyedMap(Map<dynamic, dynamic> raw) {
  return raw.map((key, value) => MapEntry(key.toString(), _normalizeValue(value)));
}

dynamic _normalizeValue(dynamic value) {
  if (value is Map) return _deepStringKeyedMap(value);
  if (value is List) return value.map(_normalizeValue).toList();
  return value;
}
