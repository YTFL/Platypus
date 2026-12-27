import 'dart:math' as math;

import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../../core/languages/language_adapter.dart';
import '../../core/theme/platypus_theme.dart';
import '../../core/widgets/tactile_widgets.dart';
import '../../models/course_node.dart';
import '../../models/user_progress.dart';
import '../../providers/app_providers.dart';
import '../lesson/lesson_runner_screen.dart';

/// Displays major proficiency levels (e.g. JLPT N5-N1, CEFR A1-C2) with gate-test unlocking.
class LanguageLevelsView extends ConsumerWidget {
  const LanguageLevelsView({
    super.key,
    required this.onSelectLevel,
  });

  final ValueChanged<LanguageLevelDefinition> onSelectLevel;

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final state = ref.watch(platypusProvider);
    final adapter = state.activeAdapter;
    if (adapter == null) return const SizedBox.shrink();

    final levels = adapter.majorLevels;
    final nodes = state.activeNodes;
    final progressMap = state.activeProgress;

    return ListView.separated(
      padding: const EdgeInsets.fromLTRB(16, 6, 16, 110),
      itemCount: levels.length,
      separatorBuilder: (_, _) => const SizedBox(height: 12),
      itemBuilder: (context, index) {
        final level = levels[index];
        final unlocked = state.isLevelUnlocked(level.levelId);
        final levelNodes = nodes
            .where((n) => n.jlptLevel.toUpperCase() == level.levelId.toUpperCase())
            .toList(growable: false);
        final masteredCount = levelNodes
            .where((n) => progressMap[n.nodeId]?.status == NodeStatus.mastered)
            .length;
        final ratio = levelNodes.isEmpty
            ? 0.0
            : (masteredCount / levelNodes.length).clamp(0.0, 1.0);
        final hasContent = levelNodes.isNotEmpty;

        return TactileCard(
          padding: const EdgeInsets.all(16),
          color: unlocked ? PlatypusTheme.surfaceCard : PlatypusTheme.surfaceInset,
          borderColor: unlocked
              ? (ratio >= 1.0 && hasContent
                  ? PlatypusTheme.brandTeal
                  : PlatypusTheme.borderCrisp)
              : PlatypusTheme.borderCrisp.withValues(alpha: 0.65),
          onTap: () {
            if (!hasContent) {
              ScaffoldMessenger.of(context)
                ..clearSnackBars()
                ..showSnackBar(
                  SnackBar(
                    content: Text(
                      '${level.title} curriculum is coming soon in a future course update.',
                    ),
                  ),
                );
              return;
            }
            if (unlocked) {
              onSelectLevel(level);
              return;
            }
            final prevLevel = index > 0 ? levels[index - 1] : null;
            _showLevelGateSheet(
              context,
              ref,
              targetLevel: level,
              prevLevel: prevLevel,
              allNodes: nodes,
            );
          },
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              Row(
                children: [
                  Container(
                    width: 48,
                    height: 48,
                    alignment: Alignment.center,
                    decoration: BoxDecoration(
                      color: unlocked
                          ? PlatypusTheme.brandTealSoft
                          : PlatypusTheme.surfaceElevated,
                      borderRadius: BorderRadius.circular(14),
                      border: Border.all(
                        color: unlocked
                            ? PlatypusTheme.brandTeal
                            : PlatypusTheme.borderCrisp,
                      ),
                    ),
                    child: (unlocked && hasContent)
                        ? Text(
                            level.levelId,
                            style: const TextStyle(
                              fontFamily: 'monospace',
                              fontSize: 13,
                              fontWeight: FontWeight.w800,
                              color: PlatypusTheme.brandTeal,
                            ),
                          )
                        : const Icon(
                            Icons.lock_outline_rounded,
                            size: 20,
                            color: PlatypusTheme.textMuted,
                          ),
                  ),
                  const SizedBox(width: 14),
                  Expanded(
                    child: Column(
                      crossAxisAlignment: CrossAxisAlignment.start,
                      children: [
                        Text(
                          level.title,
                          style: TextStyle(
                            fontSize: 16,
                            fontWeight: FontWeight.w800,
                            color: unlocked
                                ? PlatypusTheme.textPrimary
                                : PlatypusTheme.textSecondary,
                          ),
                        ),
                        const SizedBox(height: 3),
                        Text(
                          level.subtitle,
                          style: const TextStyle(
                            fontSize: 12,
                            color: PlatypusTheme.textSecondary,
                          ),
                        ),
                      ],
                    ),
                  ),
                  if (!hasContent)
                    Container(
                      padding: const EdgeInsets.symmetric(
                        horizontal: 8,
                        vertical: 4,
                      ),
                      decoration: BoxDecoration(
                        color: PlatypusTheme.surfaceElevated,
                        borderRadius: BorderRadius.circular(999),
                        border: Border.all(color: PlatypusTheme.borderCrisp),
                      ),
                      child: const Text(
                        'COMING SOON',
                        style: TextStyle(
                          fontFamily: 'monospace',
                          fontSize: 10,
                          fontWeight: FontWeight.w700,
                          color: PlatypusTheme.textMuted,
                        ),
                      ),
                    )
                  else
                    Icon(
                      unlocked
                          ? Icons.chevron_right_rounded
                          : Icons.quiz_outlined,
                      color: unlocked
                          ? PlatypusTheme.brandTeal
                          : PlatypusTheme.textMuted,
                    ),
                ],
              ),
              if (hasContent) ...[
                const SizedBox(height: 12),
                Row(
                  children: [
                    Expanded(
                      child: ClipRRect(
                        borderRadius: BorderRadius.circular(999),
                        child: LinearProgressIndicator(
                          value: ratio,
                          minHeight: 6,
                          backgroundColor: PlatypusTheme.surfaceInset,
                          color: PlatypusTheme.brandTeal,
                        ),
                      ),
                    ),
                    const SizedBox(width: 10),
                    Text(
                      '$masteredCount/${levelNodes.length}',
                      style: const TextStyle(
                        fontFamily: 'monospace',
                        fontSize: 11,
                        fontWeight: FontWeight.w700,
                        color: PlatypusTheme.textSecondary,
                      ),
                    ),
                  ],
                ),
              ],
            ],
          ),
        );
      },
    );
  }

  void _showLevelGateSheet(
    BuildContext context,
    WidgetRef ref, {
    required LanguageLevelDefinition targetLevel,
    required LanguageLevelDefinition? prevLevel,
    required List<CourseNode> allNodes,
  }) {
    final prevNodes = prevLevel == null
        ? const <CourseNode>[]
        : allNodes
            .where((n) =>
                n.jlptLevel.toUpperCase() == prevLevel.levelId.toUpperCase())
            .toList(growable: false);
    final gateScreens = _sampleGateScreens(prevNodes);

    showModalBottomSheet<void>(
      context: context,
      isScrollControlled: true,
      builder: (ctx) {
        return Padding(
          padding: const EdgeInsets.fromLTRB(16, 0, 16, 20),
          child: TactileCard(
            padding: const EdgeInsets.all(20),
            child: Column(
              mainAxisSize: MainAxisSize.min,
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Row(
                  children: [
                    const Icon(
                      Icons.lock_outline_rounded,
                      color: PlatypusTheme.brandTeal,
                    ),
                    const SizedBox(width: 10),
                    Expanded(
                      child: Text(
                        'Unlock ${targetLevel.title}',
                        style: const TextStyle(
                          fontSize: 18,
                          fontWeight: FontWeight.w800,
                          color: PlatypusTheme.textPrimary,
                        ),
                      ),
                    ),
                  ],
                ),
                const SizedBox(height: 10),
                Text(
                  prevLevel == null
                      ? 'Complete the previous level to unlock ${targetLevel.title}.'
                      : gateScreens.isEmpty
                          ? 'Complete ${prevLevel.title} first once its curriculum is installed to unlock ${targetLevel.title}.'
                          : 'Complete all ${prevLevel.title} nodes or pass the ${prevLevel.title} Gate Test (70%+) to unlock ${targetLevel.title}.',
                  style: const TextStyle(
                    fontSize: 13,
                    height: 1.45,
                    color: PlatypusTheme.textSecondary,
                  ),
                ),
                const SizedBox(height: 16),
                if (gateScreens.isNotEmpty && prevNodes.isNotEmpty)
                  TactileButton(
                    label: 'Take ${prevLevel!.title} Gate Test (${gateScreens.length} Qs)',
                    icon: Icons.quiz_rounded,
                    onPressed: () {
                      Navigator.of(ctx).pop();
                      final gateNode = prevNodes.first;
                      final gateLesson = CourseLesson(
                        lessonId: 'GATE-${prevLevel.levelId}',
                        lessonNumber: 0,
                        title: '${prevLevel.title} Gate Test',
                        modality: 'LEVEL_GATE_TEST',
                        xpReward: 0,
                        totalScreens: gateScreens.length,
                        screens: gateScreens,
                      );
                      Navigator.of(context).push(
                        MaterialPageRoute<void>(
                          builder: (_) => LessonRunnerScreen(
                            node: gateNode,
                            lesson: gateLesson,
                            onGateTestCompleted: (accuracy) async {
                              if (accuracy >= 0.70) {
                                await ref
                                    .read(platypusProvider.notifier)
                                    .unlockCourseLevel(targetLevel.levelId);
                                if (context.mounted) {
                                  ScaffoldMessenger.of(context).showSnackBar(
                                    SnackBar(
                                      content: Text(
                                        '${targetLevel.title} unlocked! (${(accuracy * 100).round()}%)',
                                      ),
                                    ),
                                  );
                                }
                              } else if (context.mounted) {
                                ScaffoldMessenger.of(context).showSnackBar(
                                  SnackBar(
                                    content: Text(
                                      'Scored ${(accuracy * 100).round()}% — need 70%+ to unlock ${targetLevel.title}.',
                                    ),
                                  ),
                                );
                              }
                            },
                          ),
                        ),
                      );
                    },
                  )
                else
                  TactileButton(
                    label: 'Got It',
                    backgroundColor: PlatypusTheme.surfaceElevated,
                    bevelColor: PlatypusTheme.bevelDark,
                    borderColor: PlatypusTheme.borderCrisp,
                    onPressed: () => Navigator.of(ctx).pop(),
                  ),
              ],
            ),
          ),
        );
      },
    );
  }

  List<ScreenItem> _sampleGateScreens(List<CourseNode> prevNodes) {
    final pool = <ScreenItem>[];
    for (final node in prevNodes) {
      for (final lesson in node.lessons) {
        for (final s in lesson.screens) {
          if (s.screenType == 'EXERCISE_MULTIPLE_CHOICE' ||
              s.screenType == 'EXERCISE_CLOZE' ||
              s.screenType == 'EXERCISE_WORD_BANK') {
            pool.add(s);
          }
        }
      }
    }
    pool.shuffle(math.Random());
    return pool.take(8).toList(growable: false);
  }
}
