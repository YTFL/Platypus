import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../../core/theme/platypus_theme.dart';
import '../../core/widgets/tactile_widgets.dart';
import '../../models/course_node.dart';
import '../../models/user_progress.dart';
import '../../providers/app_providers.dart';
import '../../services/native_tts_service.dart';
import '../lesson/lesson_runner_screen.dart';

/// Language-adaptive Script Studio & FSRS Spaced-Repetition Review deck.
class ScriptStudioView extends ConsumerStatefulWidget {
  const ScriptStudioView({super.key});

  @override
  ConsumerState<ScriptStudioView> createState() => _ScriptStudioViewState();
}

class _ScriptStudioViewState extends ConsumerState<ScriptStudioView> {
  bool _showLockedVariants = false;

  @override
  Widget build(BuildContext context) {
    final state = ref.watch(platypusProvider);
    final manifest = state.activeManifest;
    final adapter = state.activeAdapter;
    if (manifest == null || adapter == null) return const SizedBox.shrink();

    final dueNodes = state.dueReviewNodes;
    final progressMap = state.activeProgress;
    final ttsConfig = manifest.ttsEngineConfig;

    final unlockedVariants = <({CourseNode node, KanjiVariant variant})>[];
    final lockedVariants = <({CourseNode node, KanjiVariant variant})>[];

    for (final node in state.activeNodes) {
      final p = progressMap[node.nodeId];
      final nodeUnlocked = p != null && p.status != NodeStatus.locked;
      for (final v in node.unlockedKanjiVariants) {
        if (nodeUnlocked) {
          unlockedVariants.add((node: node, variant: v));
        } else {
          lockedVariants.add((node: node, variant: v));
        }
      }
    }

    final visibleVariants =
        _showLockedVariants ? lockedVariants : unlockedVariants;

    return ListView(
      padding: const EdgeInsets.fromLTRB(16, 6, 16, 110),
      children: [
        // FSRS Due Review Card
        TactileCard(
          padding: const EdgeInsets.all(16),
          color: PlatypusTheme.surfaceCard,
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              Row(
                children: [
                  const Icon(
                    Icons.psychology_alt_rounded,
                    color: PlatypusTheme.brandTeal,
                    size: 20,
                  ),
                  const SizedBox(width: 8),
                  const Text(
                    'Spaced Repetition Reviews',
                    style: TextStyle(
                      fontSize: 15,
                      fontWeight: FontWeight.w800,
                      color: PlatypusTheme.textPrimary,
                    ),
                  ),
                  const Spacer(),
                  Container(
                    padding:
                        const EdgeInsets.symmetric(horizontal: 8, vertical: 3),
                    decoration: BoxDecoration(
                      color: dueNodes.isEmpty
                          ? PlatypusTheme.successBg
                          : PlatypusTheme.xpBg,
                      borderRadius: BorderRadius.circular(999),
                      border: Border.all(
                        color: dueNodes.isEmpty
                            ? PlatypusTheme.successSage
                            : PlatypusTheme.xpBorder,
                      ),
                    ),
                    child: Text(
                      dueNodes.isEmpty ? 'CAUGHT UP' : '${dueNodes.length} DUE',
                      style: TextStyle(
                        fontFamily: 'monospace',
                        fontSize: 10,
                        fontWeight: FontWeight.w700,
                        color: dueNodes.isEmpty
                            ? PlatypusTheme.successSage
                            : PlatypusTheme.xpMustard,
                      ),
                    ),
                  ),
                ],
              ),
              const SizedBox(height: 8),
              Text(
                dueNodes.isEmpty
                    ? 'Complete lessons along the Skill Path to schedule FSRS memory intervals.'
                    : '${dueNodes.first.title} is ready for a quick memory reinforcement review.',
                style: const TextStyle(
                  fontSize: 13,
                  color: PlatypusTheme.textSecondary,
                  height: 1.4,
                ),
              ),
              if (dueNodes.isNotEmpty) ...[
                const SizedBox(height: 12),
                TactileButton(
                  label: 'Review ${dueNodes.first.nodeId}',
                  icon: Icons.play_arrow_rounded,
                  onPressed: () {
                    final target = dueNodes.first;
                    Navigator.of(context).push(
                      MaterialPageRoute<void>(
                        builder: (_) => LessonRunnerScreen(
                          node: target,
                          lesson: target.lessons.last,
                          isFsrsReview: true,
                        ),
                      ),
                    );
                  },
                ),
              ],
            ],
          ),
        ),
        const SizedBox(height: 16),

        if (unlockedVariants.isNotEmpty || lockedVariants.isNotEmpty) ...[
          Row(
            children: [
              Text(
                adapter.scriptStudioTitle.toUpperCase(),
                style: const TextStyle(
                  fontFamily: 'monospace',
                  fontSize: 11,
                  fontWeight: FontWeight.w700,
                  letterSpacing: 0.9,
                  color: PlatypusTheme.textSecondary,
                ),
              ),
              const Spacer(),
              ChoiceChip(
                label: Text('Unlocked (${unlockedVariants.length})'),
                selected: !_showLockedVariants,
                onSelected: (_) => setState(() => _showLockedVariants = false),
                backgroundColor: PlatypusTheme.surfaceCard,
                selectedColor: PlatypusTheme.brandTealSoft,
                side: BorderSide(
                  color: !_showLockedVariants
                      ? PlatypusTheme.brandTeal
                      : PlatypusTheme.borderCrisp,
                ),
              ),
              const SizedBox(width: 8),
              ChoiceChip(
                label: Text('Locked (${lockedVariants.length})'),
                selected: _showLockedVariants,
                onSelected: (_) => setState(() => _showLockedVariants = true),
                backgroundColor: PlatypusTheme.surfaceCard,
                selectedColor: PlatypusTheme.surfaceElevated,
                side: BorderSide(
                  color: _showLockedVariants
                      ? PlatypusTheme.textSecondary
                      : PlatypusTheme.borderCrisp,
                ),
              ),
            ],
          ),
          const SizedBox(height: 10),
          for (final item in visibleVariants)
            Padding(
              padding: const EdgeInsets.only(bottom: 12),
              child: TactileCard(
                padding: const EdgeInsets.all(16),
                color: _showLockedVariants
                    ? PlatypusTheme.surfaceInset
                    : PlatypusTheme.surfaceCard,
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    Row(
                      children: [
                        Container(
                          width: 56,
                          height: 56,
                          alignment: Alignment.center,
                          decoration: BoxDecoration(
                            color: PlatypusTheme.surfaceElevated,
                            borderRadius: BorderRadius.circular(14),
                            border:
                                Border.all(color: PlatypusTheme.borderCrisp),
                          ),
                          child: Text(
                            item.variant.kanjiChar,
                            style: const TextStyle(
                              fontSize: 28,
                              fontWeight: FontWeight.w800,
                              color: PlatypusTheme.textPrimary,
                            ),
                          ),
                        ),
                        const SizedBox(width: 14),
                        Expanded(
                          child: Column(
                            crossAxisAlignment: CrossAxisAlignment.start,
                            children: [
                              Text(
                                '${item.variant.readingKana} (${item.variant.readingRomaji})',
                                style: const TextStyle(
                                  fontSize: 15,
                                  fontWeight: FontWeight.w800,
                                  color: PlatypusTheme.textPrimary,
                                ),
                              ),
                              const SizedBox(height: 4),
                              Text(
                                '${item.variant.readingType} • ${item.variant.strokeCount} strokes • Radical ${item.variant.radical}',
                                style: const TextStyle(
                                  fontFamily: 'monospace',
                                  fontSize: 11,
                                  color: PlatypusTheme.textSecondary,
                                ),
                              ),
                            ],
                          ),
                        ),
                        IconButton(
                          tooltip: 'Speak reading',
                          icon: const Icon(
                            Icons.volume_up_rounded,
                            color: PlatypusTheme.brandTeal,
                          ),
                          onPressed: () {
                            NativeTtsService.instance.speak(
                              item.variant.readingKana,
                              locale: ttsConfig.locale,
                              speechRate: ttsConfig.speechRate *
                                  state.profile.ttsSpeedMultiplier,
                              pitch: ttsConfig.pitch,
                            );
                          },
                        ),
                      ],
                    ),
                    const SizedBox(height: 10),
                    Text(
                      item.variant.variantMeaning,
                      style: const TextStyle(
                        fontSize: 13,
                        color: PlatypusTheme.textSecondary,
                      ),
                    ),
                    if (item.variant.unlockedCompoundWords.isNotEmpty) ...[
                      const SizedBox(height: 10),
                      Wrap(
                        spacing: 8,
                        runSpacing: 8,
                        children: [
                          for (final cw in item.variant.unlockedCompoundWords)
                            InkWell(
                              onTap: () {
                                NativeTtsService.instance.speak(
                                  cw.kana,
                                  locale: ttsConfig.locale,
                                  speechRate: ttsConfig.speechRate *
                                      state.profile.ttsSpeedMultiplier,
                                  pitch: ttsConfig.pitch,
                                );
                              },
                              borderRadius: BorderRadius.circular(10),
                              child: Container(
                                padding: const EdgeInsets.symmetric(
                                  horizontal: 10,
                                  vertical: 6,
                                ),
                                decoration: BoxDecoration(
                                  color: PlatypusTheme.surfaceElevated,
                                  borderRadius: BorderRadius.circular(10),
                                  border: Border.all(
                                    color: PlatypusTheme.borderCrisp,
                                  ),
                                ),
                                child: Text(
                                  '${cw.kanji} (${cw.kana}) • ${cw.english}',
                                  style: const TextStyle(
                                    fontSize: 12,
                                    color: PlatypusTheme.textPrimary,
                                  ),
                                ),
                              ),
                            ),
                        ],
                      ),
                    ],
                  ],
                ),
              ),
            ),
        ],
      ],
    );
  }
}
