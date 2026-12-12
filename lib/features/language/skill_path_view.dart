import 'dart:math' as math;

import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../../core/theme/platypus_theme.dart';
import '../../core/widgets/tactile_widgets.dart';
import '../../models/course_node.dart';
import '../../models/user_progress.dart';
import '../../providers/app_providers.dart';
import '../lesson/lesson_runner_screen.dart';

/// Duolingo-style winding node skill path grouped into 5-node clusters.
class SkillPathView extends ConsumerWidget {
  const SkillPathView({super.key});

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final state = ref.watch(platypusProvider);
    final nodes = state.activeNodes;
    final progressMap = state.activeProgress;
    final manifest = state.activeManifest;

    if (nodes.isEmpty) {
      return const Center(
        child: Text(
          'No nodes found in this course pack.',
          style: TextStyle(color: PlatypusTheme.textSecondary),
        ),
      );
    }

    // Group into clusters of 5 nodes (4 core grammar + 1 milestone lab).
    final clusters = <List<CourseNode>>[];
    for (var i = 0; i < nodes.length; i += 5) {
      clusters.add(nodes.sublist(i, math.min(i + 5, nodes.length)));
    }

    return ListView.builder(
      padding: const EdgeInsets.fromLTRB(16, 6, 16, 110),
      itemCount: clusters.length,
      itemBuilder: (context, clusterIndex) {
        final clusterNodes = clusters[clusterIndex];
        final completedInCluster = clusterNodes.where((n) {
          final p = progressMap[n.nodeId];
          return p != null && p.status == NodeStatus.mastered;
        }).length;

        return Column(
          children: [
            TactileCard(
              padding: const EdgeInsets.all(16),
              color: PlatypusTheme.surfaceCard,
              child: Row(
                children: [
                  Expanded(
                    child: Column(
                      crossAxisAlignment: CrossAxisAlignment.start,
                      children: [
                        Text(
                          '${manifest?.language.toUpperCase() ?? ''} • CLUSTER ${clusterIndex + 1}',
                          style: const TextStyle(
                            fontFamily: 'monospace',
                            fontSize: 10,
                            fontWeight: FontWeight.w700,
                            letterSpacing: 0.9,
                            color: PlatypusTheme.brandTeal,
                          ),
                        ),
                        const SizedBox(height: 4),
                        Text(
                          _clusterSubtitle(clusterNodes),
                          style: const TextStyle(
                            fontSize: 15,
                            fontWeight: FontWeight.w800,
                            color: PlatypusTheme.textPrimary,
                          ),
                        ),
                      ],
                    ),
                  ),
                  Container(
                    padding: const EdgeInsets.symmetric(
                      horizontal: 10,
                      vertical: 6,
                    ),
                    decoration: BoxDecoration(
                      color: PlatypusTheme.surfaceInset,
                      borderRadius: BorderRadius.circular(10),
                      border: Border.all(color: PlatypusTheme.borderCrisp),
                    ),
                    child: Text(
                      '$completedInCluster/${clusterNodes.length}',
                      style: const TextStyle(
                        fontFamily: 'monospace',
                        fontSize: 12,
                        fontWeight: FontWeight.w800,
                        color: PlatypusTheme.textPrimary,
                      ),
                    ),
                  ),
                ],
              ),
            ),
            const SizedBox(height: 20),
            for (var i = 0; i < clusterNodes.length; i++) ...[
              _WindingNodeRow(
                node: clusterNodes[i],
                progress: progressMap[clusterNodes[i].nodeId] ??
                    NodeProgress(
                      courseId: state.activeCourseId ?? '',
                      nodeId: clusterNodes[i].nodeId,
                    ),
                positionInCluster: i,
                onTap: () => _openNodeSheet(
                  context,
                  clusterNodes[i],
                  progressMap[clusterNodes[i].nodeId] ??
                      NodeProgress(
                        courseId: state.activeCourseId ?? '',
                        nodeId: clusterNodes[i].nodeId,
                      ),
                ),
              ),
              const SizedBox(height: 18),
            ],
            const SizedBox(height: 8),
          ],
        );
      },
    );
  }

  String _clusterSubtitle(List<CourseNode> cluster) {
    if (cluster.isEmpty) return '';
    final first = cluster.first.displayOrder;
    final last = cluster.last.displayOrder;
    final lab = cluster.last;
    if (lab.isConversationMilestoneLab) {
      return lab.title;
    }
    return 'Nodes $first-$last';
  }

  void _openNodeSheet(
    BuildContext context,
    CourseNode node,
    NodeProgress progress,
  ) {
    showModalBottomSheet<void>(
      context: context,
      isScrollControlled: true,
      builder: (ctx) => _NodeLauncherSheet(node: node, progress: progress),
    );
  }
}

class _WindingNodeRow extends StatelessWidget {
  const _WindingNodeRow({
    required this.node,
    required this.progress,
    required this.positionInCluster,
    required this.onTap,
  });

  final CourseNode node;
  final NodeProgress progress;
  final int positionInCluster;
  final VoidCallback onTap;

  @override
  Widget build(BuildContext context) {
    const offsets = <double>[0.0, -52.0, -68.0, -24.0, 0.0];
    final horizontalShift = offsets[positionInCluster % offsets.length];

    final isLocked = progress.status == NodeStatus.locked;
    final isMastered = progress.status == NodeStatus.mastered;
    final isAvailable = progress.status == NodeStatus.available;
    final isMilestone = node.isConversationMilestoneLab;

    final tileBg = isLocked
        ? PlatypusTheme.surfaceInset
        : isMastered
            ? PlatypusTheme.successSage
            : PlatypusTheme.brandTeal;
    final tileBevel = isLocked
        ? PlatypusTheme.bevelDark
        : isMastered
            ? PlatypusTheme.successBevel
            : PlatypusTheme.brandTealBevel;
    final tileBorder = isLocked
        ? PlatypusTheme.borderCrisp
        : PlatypusTheme.borderHighlight;

    return Transform.translate(
      offset: Offset(horizontalShift, 0),
      child: Column(
        children: [
          if (isAvailable && progress.completedLessons.isEmpty)
            Container(
              margin: const EdgeInsets.only(bottom: 6),
              padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 4),
              decoration: BoxDecoration(
                color: PlatypusTheme.surfaceElevated,
                borderRadius: BorderRadius.circular(8),
                border: Border.all(color: PlatypusTheme.brandTeal),
              ),
              child: const Text(
                'START',
                style: TextStyle(
                  fontFamily: 'monospace',
                  fontSize: 10,
                  fontWeight: FontWeight.w800,
                  letterSpacing: 0.8,
                  color: PlatypusTheme.textPrimary,
                ),
              ),
            ),
          GestureDetector(
            onTap: onTap,
            child: Stack(
              clipBehavior: Clip.none,
              alignment: Alignment.center,
              children: [
                Container(
                  width: isMilestone ? 82 : 76,
                  height: isMilestone ? 82 : 76,
                  decoration: BoxDecoration(
                    color: tileBevel,
                    borderRadius: BorderRadius.circular(isMilestone ? 24 : 20),
                    boxShadow: PlatypusTheme.floatingShadow,
                  ),
                  padding: const EdgeInsets.only(bottom: 5),
                  child: Container(
                    decoration: BoxDecoration(
                      color: tileBg,
                      borderRadius:
                          BorderRadius.circular(isMilestone ? 22 : 18),
                      border: Border.all(color: tileBorder, width: 1.3),
                    ),
                    child: Column(
                      mainAxisAlignment: MainAxisAlignment.center,
                      children: [
                        Icon(
                          isLocked
                              ? Icons.lock_outline_rounded
                              : isMilestone
                                  ? Icons.forum_rounded
                                  : isMastered
                                      ? Icons.check_rounded
                                      : Icons.menu_book_rounded,
                          size: 26,
                          color: isLocked
                              ? PlatypusTheme.textMuted
                              : PlatypusTheme.textPrimary,
                        ),
                        const SizedBox(height: 2),
                        Text(
                          node.displayOrder.toString().padLeft(2, '0'),
                          style: TextStyle(
                            fontFamily: 'monospace',
                            fontSize: 10,
                            fontWeight: FontWeight.w800,
                            color: isLocked
                                ? PlatypusTheme.textMuted
                                : PlatypusTheme.textPrimary,
                          ),
                        ),
                      ],
                    ),
                  ),
                ),
                if (progress.crownLevel > 0)
                  Positioned(
                    right: -6,
                    top: -6,
                    child: Container(
                      padding: const EdgeInsets.symmetric(
                        horizontal: 6,
                        vertical: 3,
                      ),
                      decoration: BoxDecoration(
                        color: PlatypusTheme.crownBg,
                        borderRadius: BorderRadius.circular(999),
                        border: Border.all(color: PlatypusTheme.crownBorder),
                      ),
                      child: Row(
                        mainAxisSize: MainAxisSize.min,
                        children: [
                          const Icon(
                            Icons.workspace_premium_rounded,
                            size: 12,
                            color: PlatypusTheme.crownAmber,
                          ),
                          const SizedBox(width: 2),
                          Text(
                            '${progress.crownLevel}',
                            style: const TextStyle(
                              fontFamily: 'monospace',
                              fontSize: 10,
                              fontWeight: FontWeight.w800,
                              color: PlatypusTheme.textPrimary,
                            ),
                          ),
                        ],
                      ),
                    ),
                  ),
              ],
            ),
          ),
          const SizedBox(height: 8),
          ConstrainedBox(
            constraints: const BoxConstraints(maxWidth: 210),
            child: Text(
              node.title,
              textAlign: TextAlign.center,
              maxLines: 2,
              overflow: TextOverflow.ellipsis,
              style: TextStyle(
                fontSize: 12,
                fontWeight: FontWeight.w700,
                color: isLocked
                    ? PlatypusTheme.textMuted
                    : PlatypusTheme.textPrimary,
              ),
            ),
          ),
          if (!isLocked) ...[
            const SizedBox(height: 5),
            Row(
              mainAxisSize: MainAxisSize.min,
              children: [
                for (var idx = 1; idx <= node.lessons.length; idx++)
                  Container(
                    width: 14,
                    height: 5,
                    margin: const EdgeInsets.symmetric(horizontal: 2),
                    decoration: BoxDecoration(
                      color: progress.completedLessons.contains(idx)
                          ? PlatypusTheme.successSage
                          : PlatypusTheme.surfaceElevated,
                      borderRadius: BorderRadius.circular(4),
                      border: Border.all(
                        color: progress.completedLessons.contains(idx)
                            ? PlatypusTheme.successBevel
                            : PlatypusTheme.borderCrisp,
                        width: 0.8,
                      ),
                    ),
                  ),
              ],
            ),
          ],
        ],
      ),
    );
  }
}

class _NodeLauncherSheet extends StatelessWidget {
  const _NodeLauncherSheet({
    required this.node,
    required this.progress,
  });

  final CourseNode node;
  final NodeProgress progress;

  @override
  Widget build(BuildContext context) {
    final isLocked = progress.status == NodeStatus.locked;
    final nextLesson = node.lessons.firstWhere(
      (l) => !progress.completedLessons.contains(l.lessonNumber),
      orElse: () => node.lessons.first,
    );

    return Padding(
      padding: const EdgeInsets.fromLTRB(16, 0, 16, 20),
      child: TactileCard(
        padding: const EdgeInsets.all(20),
        child: SingleChildScrollView(
          child: Column(
            mainAxisSize: MainAxisSize.min,
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              Row(
                children: [
                  Container(
                    padding: const EdgeInsets.symmetric(
                      horizontal: 9,
                      vertical: 4,
                    ),
                    decoration: BoxDecoration(
                      color: PlatypusTheme.brandTealSoft,
                      borderRadius: BorderRadius.circular(8),
                      border: Border.all(color: PlatypusTheme.brandTeal),
                    ),
                    child: Text(
                      node.nodeId,
                      style: const TextStyle(
                        fontFamily: 'monospace',
                        fontSize: 11,
                        fontWeight: FontWeight.w700,
                        color: PlatypusTheme.textPrimary,
                      ),
                    ),
                  ),
                  const SizedBox(width: 8),
                  if (node.isConversationMilestoneLab)
                    const Text(
                      'MILESTONE LAB',
                      style: TextStyle(
                        fontFamily: 'monospace',
                        fontSize: 10,
                        fontWeight: FontWeight.w700,
                        color: PlatypusTheme.xpMustard,
                      ),
                    ),
                  const Spacer(),
                  Text(
                    '~${node.pacing.estimatedCompletionMinutes} min',
                    style: const TextStyle(
                      fontFamily: 'monospace',
                      fontSize: 11,
                      color: PlatypusTheme.textSecondary,
                    ),
                  ),
                ],
              ),
              const SizedBox(height: 10),
              Text(
                node.title,
                style: const TextStyle(
                  fontSize: 18,
                  fontWeight: FontWeight.w800,
                  color: PlatypusTheme.textPrimary,
                ),
              ),
              const SizedBox(height: 10),
              if (node.grammarSummary.syntaxPattern.isNotEmpty)
                Container(
                  width: double.infinity,
                  padding: const EdgeInsets.all(12),
                  decoration: BoxDecoration(
                    color: PlatypusTheme.surfaceInset,
                    borderRadius: BorderRadius.circular(12),
                    border: Border.all(color: PlatypusTheme.borderCrisp),
                  ),
                  child: Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      Text(
                        node.grammarSummary.syntaxPattern,
                        style: const TextStyle(
                          fontFamily: 'monospace',
                          fontSize: 13,
                          fontWeight: FontWeight.w700,
                          color: PlatypusTheme.textPrimary,
                        ),
                      ),
                      const SizedBox(height: 4),
                      Text(
                        node.grammarSummary.explanation,
                        style: const TextStyle(
                          fontSize: 12,
                          height: 1.4,
                          color: PlatypusTheme.textSecondary,
                        ),
                      ),
                    ],
                  ),
                ),
              const SizedBox(height: 14),
              const Text(
                'LESSONS (5)',
                style: TextStyle(
                  fontFamily: 'monospace',
                  fontSize: 11,
                  fontWeight: FontWeight.w700,
                  letterSpacing: 0.8,
                  color: PlatypusTheme.textSecondary,
                ),
              ),
              const SizedBox(height: 8),
              for (final lesson in node.lessons)
                Padding(
                  padding: const EdgeInsets.only(bottom: 8),
                  child: _LessonOptionRow(
                    lesson: lesson,
                    completed:
                        progress.completedLessons.contains(lesson.lessonNumber),
                    locked: isLocked,
                    onTap: isLocked
                        ? null
                        : () {
                            Navigator.of(context).pop();
                            Navigator.of(context).push(
                              MaterialPageRoute<void>(
                                builder: (_) => LessonRunnerScreen(
                                  node: node,
                                  lesson: lesson,
                                ),
                              ),
                            );
                          },
                  ),
                ),
              const SizedBox(height: 8),
              TactileButton(
                label: isLocked
                    ? 'Complete Previous Nodes to Unlock'
                    : progress.completedLessons.contains(nextLesson.lessonNumber)
                        ? 'Practice Lesson ${nextLesson.lessonNumber}'
                        : 'Start Lesson ${nextLesson.lessonNumber} (+${nextLesson.xpReward} XP)',
                icon: isLocked ? Icons.lock_rounded : Icons.play_arrow_rounded,
                onPressed: isLocked
                    ? null
                    : () {
                        Navigator.of(context).pop();
                        Navigator.of(context).push(
                          MaterialPageRoute<void>(
                            builder: (_) => LessonRunnerScreen(
                              node: node,
                              lesson: nextLesson,
                            ),
                          ),
                        );
                      },
              ),
            ],
          ),
        ),
      ),
    );
  }
}

class _LessonOptionRow extends StatelessWidget {
  const _LessonOptionRow({
    required this.lesson,
    required this.completed,
    required this.locked,
    required this.onTap,
  });

  final CourseLesson lesson;
  final bool completed;
  final bool locked;
  final VoidCallback? onTap;

  @override
  Widget build(BuildContext context) {
    return InkWell(
      onTap: onTap,
      borderRadius: BorderRadius.circular(12),
      child: Container(
        padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 10),
        decoration: BoxDecoration(
          color: completed
              ? PlatypusTheme.successBg
              : PlatypusTheme.surfaceElevated,
          borderRadius: BorderRadius.circular(12),
          border: Border.all(
            color: completed
                ? PlatypusTheme.successSage.withValues(alpha: 0.6)
                : PlatypusTheme.borderCrisp,
          ),
        ),
        child: Row(
          children: [
            Icon(
              completed
                  ? Icons.check_circle_rounded
                  : locked
                      ? Icons.lock_outline_rounded
                      : Icons.radio_button_unchecked_rounded,
              size: 18,
              color: completed
                  ? PlatypusTheme.successSage
                  : PlatypusTheme.textSecondary,
            ),
            const SizedBox(width: 10),
            Expanded(
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Text(
                    'L${lesson.lessonNumber}: ${lesson.title}',
                    style: const TextStyle(
                      fontSize: 13,
                      fontWeight: FontWeight.w700,
                      color: PlatypusTheme.textPrimary,
                    ),
                  ),
                  Text(
                    '${lesson.screens.length} screens • +${lesson.xpReward} XP',
                    style: const TextStyle(
                      fontFamily: 'monospace',
                      fontSize: 11,
                      color: PlatypusTheme.textSecondary,
                    ),
                  ),
                ],
              ),
            ),
            if (!locked)
              const Icon(
                Icons.chevron_right_rounded,
                color: PlatypusTheme.textSecondary,
              ),
          ],
        ),
      ),
    );
  }
}
