import 'dart:math' as math;

import '../models/course_node.dart';
import '../models/user_progress.dart';

/// Outcome returned after finishing a lesson or spaced-repetition review.
class LessonCompletionOutcome {
  const LessonCompletionOutcome({
    required this.updatedProfile,
    required this.updatedCourse,
    required this.updatedProgressByNode,
    required this.auditEntry,
    required this.earnedActiveDayToday,
    required this.earnedNewCourseCrown,
    required this.courseCrownSummary,
  });

  final UserProfile updatedProfile;
  final InstalledCourseState updatedCourse;
  final Map<String, NodeProgress> updatedProgressByNode;
  final LessonAuditEntry auditEntry;
  final bool earnedActiveDayToday;
  final bool earnedNewCourseCrown;
  final CourseCrownSummary courseCrownSummary;
}

/// Pure domain engine for Active Learning Days, Course Crowns (1 per 5 Node Crowns),
/// prerequisite node unlocking, and FSRS spaced-repetition intervals.
class FsrsService {
  const FsrsService();

  static const int nodeCrownsPerCourseCrown = 5;

  /// Formats [date] as `YYYY-MM-DD` in local calendar time.
  static String formatYmd(DateTime date) {
    final y = date.year.toString().padLeft(4, '0');
    final m = date.month.toString().padLeft(2, '0');
    final d = date.day.toString().padLeft(2, '0');
    return '$y-$m-$d';
  }

  /// Computes Course Crowns from all node crowns in the active course:
  /// 1 Course Crown is awarded for every 5 Node Crowns earned.
  CourseCrownSummary computeCourseCrowns(Iterable<NodeProgress> entries) {
    var totalNodeCrowns = 0;
    for (final entry in entries) {
      totalNodeCrowns += entry.crownLevel;
    }
    return CourseCrownSummary(
      totalNodeCrowns: totalNodeCrowns,
      courseCrowns: totalNodeCrowns ~/ nodeCrownsPerCourseCrown,
      progressTowardNext: totalNodeCrowns % nodeCrownsPerCourseCrown,
    );
  }

  /// Synchronizes node lock/unlock states based on prerequisites across [nodes].
  Map<String, NodeProgress> syncPrerequisites({
    required String courseId,
    required List<CourseNode> nodes,
    required Map<String, NodeProgress> existing,
  }) {
    final result = <String, NodeProgress>{};
    for (final node in nodes) {
      final current = existing[node.nodeId] ??
          NodeProgress(courseId: courseId, nodeId: node.nodeId);
      result[node.nodeId] = current;
    }

    for (final node in nodes) {
      final current = result[node.nodeId]!;
      if (current.status == NodeStatus.inProgress ||
          current.status == NodeStatus.mastered) {
        continue;
      }

      final allPrereqsDone = node.prerequisites.every((prereqId) {
        final prereq = result[prereqId];
        if (prereq == null) return false;
        return prereq.status == NodeStatus.mastered ||
            prereq.completedLessons.length >= 5;
      });

      if (allPrereqsDone) {
        result[node.nodeId] = current.copyWith(status: NodeStatus.available);
      }
    }
    return result;
  }

  /// Updates FSRS parameters, Node/Course Crowns, XP, and once-per-day Active Learning Days.
  LessonCompletionOutcome recordLessonCompletion({
    required UserProfile profile,
    required InstalledCourseState courseState,
    required List<CourseNode> allNodes,
    required Map<String, NodeProgress> currentProgress,
    required CourseNode node,
    required CourseLesson lesson,
    required double accuracyRate,
    required int durationSeconds,
    DateTime? now,
  }) {
    final clock = now ?? DateTime.now();
    final todayYmd = formatYmd(clock);
    final nowEpoch = clock.millisecondsSinceEpoch ~/ 1000;

    final prevCrowns = computeCourseCrowns(currentProgress.values).courseCrowns;
    final prevNode = currentProgress[node.nodeId] ??
        NodeProgress(
          courseId: courseState.courseId,
          nodeId: node.nodeId,
          status: NodeStatus.available,
        );

    final updatedLessons = <int>{
      ...prevNode.completedLessons,
      lesson.lessonNumber,
    }.toList()
      ..sort();

    final isMasteredNow = updatedLessons.length >= node.lessons.length;
    final fsrsNext = _nextFsrsState(
      stability: prevNode.fsrsStability,
      difficulty: prevNode.fsrsDifficulty,
      accuracyRate: accuracyRate,
      reviewIntervalsHours: node.pacing.reviewIntervalsHours,
      completedCount: updatedLessons.length,
    );

    final nextCrownLevel = isMasteredNow
        ? (prevNode.crownLevel == 0
            ? 1
            : (accuracyRate >= 0.85
                ? math.min(5, prevNode.crownLevel + 1)
                : prevNode.crownLevel))
        : prevNode.crownLevel;

    final updatedNode = prevNode.copyWith(
      status: isMasteredNow ? NodeStatus.mastered : NodeStatus.inProgress,
      crownLevel: nextCrownLevel,
      completedLessons: updatedLessons,
      fsrsStability: fsrsNext.stability,
      fsrsDifficulty: fsrsNext.difficulty,
      lastReviewedEpoch: nowEpoch,
      nextReviewEpoch: nowEpoch + fsrsNext.intervalHours * 3600,
    );

    final nextProgress = Map<String, NodeProgress>.from(currentProgress)
      ..[node.nodeId] = updatedNode;
    final unlockedProgress = syncPrerequisites(
      courseId: courseState.courseId,
      nodes: allNodes,
      existing: nextProgress,
    );

    final courseDayIncrement =
        courseState.lastLearningDate == todayYmd ? 0 : 1;
    final globalDayIncrement =
        profile.lastGlobalLearningDate == todayYmd ? 0 : 1;

    final xpEarned = lesson.xpReward;
    final updatedCourse = courseState.copyWith(
      activeLearningDays: courseState.activeLearningDays + courseDayIncrement,
      lastLearningDate: todayYmd,
      courseXp: courseState.courseXp + xpEarned,
    );
    final updatedProfile = profile.copyWith(
      totalXp: profile.totalXp + xpEarned,
      totalActiveLearningDays:
          profile.totalActiveLearningDays + globalDayIncrement,
      lastGlobalLearningDate: todayYmd,
    );

    final crownSummary = computeCourseCrowns(unlockedProgress.values);
    final auditEntry = LessonAuditEntry(
      logId:
          '${courseState.courseId}_${node.nodeId}_L${lesson.lessonNumber}_$nowEpoch',
      courseId: courseState.courseId,
      nodeId: node.nodeId,
      lessonNumber: lesson.lessonNumber,
      lessonTitle: lesson.title,
      accuracyRate: accuracyRate,
      durationSeconds: durationSeconds,
      xpEarned: xpEarned,
      completedAtEpoch: nowEpoch,
    );

    return LessonCompletionOutcome(
      updatedProfile: updatedProfile,
      updatedCourse: updatedCourse,
      updatedProgressByNode: unlockedProgress,
      auditEntry: auditEntry,
      earnedActiveDayToday: courseDayIncrement > 0,
      earnedNewCourseCrown: crownSummary.courseCrowns > prevCrowns,
      courseCrownSummary: crownSummary,
    );
  }

  /// Updates FSRS state for a standalone spaced-repetition review session.
  NodeProgress recordReviewCompletion({
    required NodeProgress current,
    required double accuracyRate,
    required List<int> reviewIntervalsHours,
    DateTime? now,
  }) {
    final clock = now ?? DateTime.now();
    final nowEpoch = clock.millisecondsSinceEpoch ~/ 1000;
    final fsrsNext = _nextFsrsState(
      stability: current.fsrsStability,
      difficulty: current.fsrsDifficulty,
      accuracyRate: accuracyRate,
      reviewIntervalsHours: reviewIntervalsHours,
      completedCount: current.completedLessons.length,
    );
    final nextCrown = accuracyRate >= 0.85 && current.crownLevel > 0
        ? math.min(5, current.crownLevel + 1)
        : current.crownLevel;

    return current.copyWith(
      crownLevel: nextCrown,
      fsrsStability: fsrsNext.stability,
      fsrsDifficulty: fsrsNext.difficulty,
      lastReviewedEpoch: nowEpoch,
      nextReviewEpoch: nowEpoch + fsrsNext.intervalHours * 3600,
    );
  }

  ({double stability, double difficulty, int intervalHours}) _nextFsrsState({
    required double stability,
    required double difficulty,
    required double accuracyRate,
    required List<int> reviewIntervalsHours,
    required int completedCount,
  }) {
    final clampedAcc = accuracyRate.clamp(0.0, 1.0);
    final nextDifficulty = (difficulty + (0.8 - clampedAcc) * 1.4).clamp(1.0, 10.0);
    final factor = clampedAcc >= 0.8
        ? 1.55
        : (clampedAcc >= 0.6 ? 1.15 : 0.7);
    final nextStability = (stability * factor + 0.35).clamp(0.4, 365.0);

    final schedule = reviewIntervalsHours.isNotEmpty
        ? reviewIntervalsHours
        : const [4, 12, 24, 72, 168];
    final idx = math.min(math.max(0, completedCount - 1), schedule.length - 1);
    final baseHours = schedule[idx];
    final intervalHours = clampedAcc < 0.6
        ? math.max(1, baseHours ~/ 2)
        : math.max(baseHours, (nextStability * 12).round());

    return (
      stability: nextStability,
      difficulty: nextDifficulty,
      intervalHours: intervalHours,
    );
  }
}
