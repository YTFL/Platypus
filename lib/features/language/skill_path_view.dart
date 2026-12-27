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
  const SkillPathView({
    super.key,
    this.levelId,
  });

  final String? levelId;

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final state = ref.watch(platypusProvider);
    final allNodes = state.activeNodes;
    final nodes = levelId == null
        ? allNodes
        : allNodes
            .where((n) => n.jlptLevel.toUpperCase() == levelId!.toUpperCase())
            .toList(growable: false);
    final progressMap = state.activeProgress;

    if (nodes.isEmpty) {
      return Center(
        child: Padding(
          padding: const EdgeInsets.all(24),
          child: TactileCard(
            padding: const EdgeInsets.all(18),
            child: Text(
              levelId == null
                  ? 'No nodes found in this course pack.'
                  : '$levelId curriculum is coming soon in a future course update.',
              textAlign: TextAlign.center,
              style: const TextStyle(
                fontSize: 14,
                color: PlatypusTheme.textSecondary,
              ),
            ),
          ),
        ),
      );
    }

    // Group into units of 5 nodes.
    final clusters = <List<CourseNode>>[];
    for (var i = 0; i < nodes.length; i += 5) {
      clusters.add(nodes.sublist(i, math.min(i + 5, nodes.length)));
    }

    return ListView.builder(
      padding: const EdgeInsets.fromLTRB(16, 6, 16, 110),
      itemCount: clusters.length,
      itemBuilder: (context, clusterIndex) {
        final clusterNodes = clusters[clusterIndex];

        return Column(
          children: [
            TactileCard(
              padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 14),
              color: PlatypusTheme.surfaceCard,
              child: Row(
                children: [
                  Expanded(
                    child: Text(
                      _unitHeading(clusterIndex, clusterNodes),
                      style: const TextStyle(
                        fontSize: 16,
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
                onTap: () => _launchNodeLesson(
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

  void _launchNodeLesson(
    BuildContext context,
    CourseNode node,
    NodeProgress progress,
  ) {
    if (progress.status == NodeStatus.locked) {
      ScaffoldMessenger.of(context)
        ..clearSnackBars()
        ..showSnackBar(
          const SnackBar(
            content: Text('Complete the previous node to unlock this one.'),
          ),
        );
      return;
    }

    if (node.lessons.isEmpty) return;
    final nextLesson = node.lessons.firstWhere(
      (l) => !progress.completedLessons.contains(l.lessonNumber),
      orElse: () => node.lessons.first,
    );

    Navigator.of(context).push(
      MaterialPageRoute<void>(
        builder: (_) => LessonRunnerScreen(
          node: node,
          lesson: nextLesson,
        ),
      ),
    );
  }

  String _unitHeading(int clusterIndex, List<CourseNode> clusterNodes) {
    final unitNumber = clusterIndex + 1;
    if (clusterNodes.isEmpty) return 'Unit $unitNumber';
    final rawTitle = clusterNodes.last.title.trim();
    final cleaned = rawTitle
        .replaceFirst(
          RegExp(
            r'^(?:(?:Conversation|Capstone)\s+Milestone\s+Lab\s+\d+|Conversation\s+Lab)\s*:\s*',
            caseSensitive: false,
          ),
          '',
        )
        .trim();
    if (cleaned.isEmpty) return 'Unit $unitNumber';
    return 'Unit $unitNumber: $cleaned';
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
