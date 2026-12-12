import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../../core/theme/platypus_theme.dart';
import '../../core/widgets/tactile_widgets.dart';
import '../../models/course_manifest.dart';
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
  bool _unlockedExpanded = true;
  bool _lockedExpanded = false;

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
        const SizedBox(height: 14),

        if (unlockedVariants.isNotEmpty || lockedVariants.isNotEmpty) ...[
          _DropdownSection(
            title: 'Unlocked',
            count: unlockedVariants.length,
            isExpanded: _unlockedExpanded,
            accentColor: PlatypusTheme.brandTeal,
            onToggle: () =>
                setState(() => _unlockedExpanded = !_unlockedExpanded),
            children: [
              for (final item in unlockedVariants)
                Padding(
                  padding: const EdgeInsets.only(bottom: 10),
                  child: _KanjiVariantCard(
                    variant: item.variant,
                    isLocked: false,
                    ttsConfig: ttsConfig,
                    speedMultiplier: state.profile.ttsSpeedMultiplier,
                  ),
                ),
            ],
          ),
          const SizedBox(height: 12),
          _DropdownSection(
            title: 'Locked',
            count: lockedVariants.length,
            isExpanded: _lockedExpanded,
            accentColor: PlatypusTheme.textMuted,
            onToggle: () => setState(() => _lockedExpanded = !_lockedExpanded),
            children: [
              for (final item in lockedVariants)
                Padding(
                  padding: const EdgeInsets.only(bottom: 10),
                  child: _KanjiVariantCard(
                    variant: item.variant,
                    isLocked: true,
                    ttsConfig: ttsConfig,
                    speedMultiplier: state.profile.ttsSpeedMultiplier,
                  ),
                ),
            ],
          ),
        ],
      ],
    );
  }
}

class _DropdownSection extends StatelessWidget {
  const _DropdownSection({
    required this.title,
    required this.count,
    required this.isExpanded,
    required this.accentColor,
    required this.onToggle,
    required this.children,
  });

  final String title;
  final int count;
  final bool isExpanded;
  final Color accentColor;
  final VoidCallback onToggle;
  final List<Widget> children;

  @override
  Widget build(BuildContext context) {
    return Column(
      crossAxisAlignment: CrossAxisAlignment.stretch,
      children: [
        TactileCard(
          padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 13),
          color: PlatypusTheme.surfaceElevated,
          onTap: onToggle,
          child: Row(
            children: [
              Text(
                title,
                style: const TextStyle(
                  fontSize: 15,
                  fontWeight: FontWeight.w800,
                  color: PlatypusTheme.textPrimary,
                ),
              ),
              const SizedBox(width: 8),
              Container(
                padding:
                    const EdgeInsets.symmetric(horizontal: 8, vertical: 2),
                decoration: BoxDecoration(
                  color: PlatypusTheme.surfaceInset,
                  borderRadius: BorderRadius.circular(999),
                  border: Border.all(color: PlatypusTheme.borderCrisp),
                ),
                child: Text(
                  '$count',
                  style: TextStyle(
                    fontFamily: 'monospace',
                    fontSize: 11,
                    fontWeight: FontWeight.w700,
                    color: accentColor,
                  ),
                ),
              ),
              const Spacer(),
              Icon(
                isExpanded
                    ? Icons.keyboard_arrow_up_rounded
                    : Icons.keyboard_arrow_down_rounded,
                color: PlatypusTheme.textSecondary,
              ),
            ],
          ),
        ),
        if (isExpanded) ...[
          const SizedBox(height: 10),
          if (children.isEmpty)
            const Padding(
              padding: EdgeInsets.symmetric(horizontal: 8, vertical: 10),
              child: Text(
                'None yet.',
                style: TextStyle(
                  fontSize: 13,
                  color: PlatypusTheme.textMuted,
                ),
              ),
            )
          else
            ...children,
        ],
      ],
    );
  }
}

class _KanjiVariantCard extends StatelessWidget {
  const _KanjiVariantCard({
    required this.variant,
    required this.isLocked,
    required this.ttsConfig,
    required this.speedMultiplier,
  });

  final KanjiVariant variant;
  final bool isLocked;
  final TtsEngineConfig ttsConfig;
  final double speedMultiplier;

  @override
  Widget build(BuildContext context) {
    return TactileCard(
      padding: const EdgeInsets.all(16),
      color: isLocked ? PlatypusTheme.surfaceInset : PlatypusTheme.surfaceCard,
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Row(
            children: [
              Container(
                width: 54,
                height: 54,
                alignment: Alignment.center,
                decoration: BoxDecoration(
                  color: PlatypusTheme.surfaceElevated,
                  borderRadius: BorderRadius.circular(14),
                  border: Border.all(color: PlatypusTheme.borderCrisp),
                ),
                child: Text(
                  variant.kanjiChar,
                  style: const TextStyle(
                    fontSize: 27,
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
                      '${variant.readingKana} (${variant.readingRomaji})',
                      style: const TextStyle(
                        fontSize: 15,
                        fontWeight: FontWeight.w800,
                        color: PlatypusTheme.textPrimary,
                      ),
                    ),
                    const SizedBox(height: 4),
                    Text(
                      '${variant.readingType} • ${variant.strokeCount} strokes • Radical ${variant.radical}',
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
                    variant.readingKana,
                    locale: ttsConfig.locale,
                    speechRate: ttsConfig.speechRate * speedMultiplier,
                    pitch: ttsConfig.pitch,
                  );
                },
              ),
            ],
          ),
          const SizedBox(height: 10),
          Text(
            variant.variantMeaning,
            style: const TextStyle(
              fontSize: 13,
              color: PlatypusTheme.textSecondary,
            ),
          ),
          if (variant.unlockedCompoundWords.isNotEmpty) ...[
            const SizedBox(height: 10),
            Wrap(
              spacing: 8,
              runSpacing: 8,
              children: [
                for (final cw in variant.unlockedCompoundWords)
                  InkWell(
                    onTap: () {
                      NativeTtsService.instance.speak(
                        cw.kana,
                        locale: ttsConfig.locale,
                        speechRate: ttsConfig.speechRate * speedMultiplier,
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
                        border: Border.all(color: PlatypusTheme.borderCrisp),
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
    );
  }
}
