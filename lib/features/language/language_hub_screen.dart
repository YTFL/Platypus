import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../../core/languages/language_adapter.dart';
import '../../core/theme/platypus_theme.dart';
import '../../core/widgets/tactile_widgets.dart';
import '../../providers/app_providers.dart';
import '../profile/course_update_sheet.dart';
import 'language_levels_view.dart';
import 'script_studio_view.dart';
import 'skill_path_view.dart';
import 'widgets/language_switcher_sheet.dart';

/// Main Language tab housing the top switcher bar, counters, Skill Path, and Script Studio.
class LanguageHubScreen extends ConsumerStatefulWidget {
  const LanguageHubScreen({super.key});

  @override
  ConsumerState<LanguageHubScreen> createState() => _LanguageHubScreenState();
}

class _LanguageHubScreenState extends ConsumerState<LanguageHubScreen> {
  int _subTab = 0;
  LanguageLevelDefinition? _selectedLevel;
  bool _restoredInitialView = false;

  void _restoreViewIfNeeded(PlatypusState state, LanguageAdapter adapter) {
    if (_restoredInitialView || state.activeNodes.isEmpty) return;
    _restoredInitialView = true;

    final lastView = state.profile.lastActiveView;
    final lastLevelId = state.profile.lastActiveLevelId;
    final hasStudio = adapter.hasScriptStudio(
      state.activeManifest,
      state.activeNodes,
      writingPack: state.activeWritingPack,
    );

    if (lastView == 'writing_studio' && hasStudio) {
      _subTab = 1;
      return;
    }

    final hasNodeProgress = state.activeProgress.values.any(
      (p) => p.completedLessons.isNotEmpty,
    );
    if (lastView == 'skill_path' || (lastView == null && hasNodeProgress)) {
      _subTab = 0;
      LanguageLevelDefinition? targetLevel;
      if (lastLevelId != null) {
        for (final lvl in adapter.majorLevels) {
          if (lvl.levelId == lastLevelId) {
            targetLevel = lvl;
            break;
          }
        }
      }
      targetLevel ??= adapter.majorLevels.firstWhere(
        (lvl) => state.activeNodes.any(
          (n) => n.jlptLevel.toUpperCase() == lvl.levelId.toUpperCase(),
        ),
        orElse: () => adapter.majorLevels.first,
      );
      _selectedLevel = targetLevel;
    }
  }

  @override
  Widget build(BuildContext context) {
    final state = ref.watch(platypusProvider);
    final adapter = state.activeAdapter;
    final courseState = state.activeCourseState;
    final manifest = state.activeManifest;

    if (adapter == null || courseState == null || manifest == null) {
      return const Center(child: CircularProgressIndicator());
    }

    _restoreViewIfNeeded(state, adapter);

    final activeSelectedLevel = (_selectedLevel != null &&
            adapter.majorLevels
                .any((l) => l.levelId == _selectedLevel!.levelId))
        ? _selectedLevel
        : null;

    final hasStudio = adapter.hasScriptStudio(
      manifest,
      state.activeNodes,
      writingPack: state.activeWritingPack,
    );
    final courseUpdate = state.activeCourseUpdate;

    return SafeArea(
      bottom: false,
      child: Column(
        children: [
          // Detached Floating Header Bar
          Padding(
            padding: const EdgeInsets.fromLTRB(16, 12, 16, 8),
            child: Row(
              children: [
                GestureDetector(
                  onTap: () => showModalBottomSheet<void>(
                    context: context,
                    isScrollControlled: true,
                    builder: (_) => const LanguageSwitcherSheet(),
                  ),
                  child: Container(
                    padding: const EdgeInsets.fromLTRB(6, 5, 10, 5),
                    decoration: BoxDecoration(
                      color: PlatypusTheme.surfaceCard,
                      borderRadius: BorderRadius.circular(14),
                      border: Border.all(
                        color: PlatypusTheme.borderCrisp,
                        width: 1.2,
                      ),
                    ),
                    child: Row(
                      mainAxisSize: MainAxisSize.min,
                      children: [
                        LanguageEmblemStamp(
                          scriptGlyph: adapter.emblemScript,
                          code: adapter.emblemCode,
                          accentColor: adapter.accentColor,
                          size: 30,
                        ),
                        const SizedBox(width: 8),
                        const Icon(
                          Icons.keyboard_arrow_down_rounded,
                          size: 18,
                          color: PlatypusTheme.textSecondary,
                        ),
                      ],
                    ),
                  ),
                ),
                const Spacer(),
                CounterPill(
                  icon: Icons.calendar_today_rounded,
                  value: '${courseState.activeLearningDays}',
                  accentColor: PlatypusTheme.activeDaysSage,
                  bgColor: PlatypusTheme.activeDaysBg,
                  borderColor: PlatypusTheme.activeDaysBorder,
                  tooltip:
                      'Active Learning Days for ${adapter.displayName} (+1 per day with a completed lesson)',
                ),
                const SizedBox(width: 8),
                CounterPill(
                  icon: Icons.bolt_rounded,
                  value: '${courseState.courseXp}',
                  accentColor: PlatypusTheme.xpMustard,
                  bgColor: PlatypusTheme.xpBg,
                  borderColor: PlatypusTheme.xpBorder,
                  tooltip: 'Total XP earned in ${adapter.displayName}',
                ),
              ],
            ),
          ),

          if (courseUpdate != null)
            Padding(
              padding: const EdgeInsets.fromLTRB(16, 2, 16, 8),
              child: TactileCard(
                padding:
                    const EdgeInsets.symmetric(horizontal: 14, vertical: 10),
                color: PlatypusTheme.xpBg,
                borderColor: PlatypusTheme.xpBorder,
                onTap: () => showModalBottomSheet<void>(
                  context: context,
                  isScrollControlled: true,
                  builder: (_) => CourseUpdateSheet(update: courseUpdate),
                ),
                child: Row(
                  children: [
                    const Icon(
                      Icons.system_update_alt_rounded,
                      size: 18,
                      color: PlatypusTheme.xpMustard,
                    ),
                    const SizedBox(width: 10),
                    Expanded(
                      child: Text(
                        '${adapter.displayName} v${courseUpdate.remoteVersion} content update ready',
                        style: const TextStyle(
                          fontSize: 12,
                          fontWeight: FontWeight.w700,
                          color: PlatypusTheme.textPrimary,
                        ),
                      ),
                    ),
                    const Text(
                      'UPDATE',
                      style: TextStyle(
                        fontFamily: 'monospace',
                        fontSize: 11,
                        fontWeight: FontWeight.w800,
                        color: PlatypusTheme.xpMustard,
                      ),
                    ),
                  ],
                ),
              ),
            ),

          if (hasStudio || state.dueReviewNodes.isNotEmpty)
            Padding(
              padding: const EdgeInsets.fromLTRB(16, 2, 16, 8),
              child: Container(
                padding: const EdgeInsets.all(4),
                decoration: BoxDecoration(
                  color: PlatypusTheme.surfaceCard,
                  borderRadius: BorderRadius.circular(14),
                  border: Border.all(color: PlatypusTheme.borderCrisp),
                ),
                child: Row(
                  children: [
                    Expanded(
                      child: _ModeTabButton(
                        label: 'Skill Path',
                        icon: Icons.route_rounded,
                        selected: _subTab == 0,
                        onTap: () {
                          setState(() => _subTab = 0);
                          ref.read(platypusProvider.notifier).setLastActiveView(
                                view: activeSelectedLevel != null
                                    ? 'skill_path'
                                    : 'levels',
                                levelId: activeSelectedLevel?.levelId,
                                clearLevel: activeSelectedLevel == null,
                              );
                        },
                      ),
                    ),
                    const SizedBox(width: 4),
                    Expanded(
                      child: _ModeTabButton(
                        label: adapter.scriptStudioTitle,
                        icon: Icons.auto_stories_rounded,
                        selected: _subTab == 1,
                        onTap: () {
                          setState(() => _subTab = 1);
                          ref.read(platypusProvider.notifier).setLastActiveView(
                                view: 'writing_studio',
                                levelId: activeSelectedLevel?.levelId,
                              );
                        },
                      ),
                    ),
                  ],
                ),
              ),
            ),

          if (_subTab == 0 && activeSelectedLevel != null)
            Padding(
              padding: const EdgeInsets.fromLTRB(16, 0, 16, 6),
              child: InkWell(
                onTap: () {
                  setState(() => _selectedLevel = null);
                  ref.read(platypusProvider.notifier).setLastActiveView(
                        view: 'levels',
                        clearLevel: true,
                      );
                },
                borderRadius: BorderRadius.circular(10),
                child: Container(
                  padding: const EdgeInsets.symmetric(
                    horizontal: 12,
                    vertical: 8,
                  ),
                  decoration: BoxDecoration(
                    color: PlatypusTheme.surfaceCard,
                    borderRadius: BorderRadius.circular(10),
                    border: Border.all(color: PlatypusTheme.borderCrisp),
                  ),
                  child: Row(
                    children: [
                      const Icon(
                        Icons.arrow_back_rounded,
                        size: 16,
                        color: PlatypusTheme.brandTeal,
                      ),
                      const SizedBox(width: 8),
                      Text(
                        'All Levels • ${activeSelectedLevel.title}',
                        style: const TextStyle(
                          fontSize: 13,
                          fontWeight: FontWeight.w700,
                          color: PlatypusTheme.textPrimary,
                        ),
                      ),
                    ],
                  ),
                ),
              ),
            ),

          Expanded(
            child: _subTab == 0
                ? (activeSelectedLevel == null
                    ? LanguageLevelsView(
                        onSelectLevel: (level) {
                          setState(() => _selectedLevel = level);
                          ref.read(platypusProvider.notifier).setLastActiveView(
                                view: 'skill_path',
                                levelId: level.levelId,
                              );
                        },
                      )
                    : SkillPathView(levelId: activeSelectedLevel.levelId))
                : const ScriptStudioView(),
          ),
        ],
      ),
    );
  }
}

class _ModeTabButton extends StatelessWidget {
  const _ModeTabButton({
    required this.label,
    required this.icon,
    required this.selected,
    required this.onTap,
  });

  final String label;
  final IconData icon;
  final bool selected;
  final VoidCallback onTap;

  @override
  Widget build(BuildContext context) {
    return GestureDetector(
      onTap: onTap,
      behavior: HitTestBehavior.opaque,
      child: AnimatedContainer(
        duration: const Duration(milliseconds: 140),
        padding: const EdgeInsets.symmetric(vertical: 9, horizontal: 12),
        decoration: BoxDecoration(
          color: selected
              ? PlatypusTheme.surfaceElevated
              : Colors.transparent,
          borderRadius: BorderRadius.circular(10),
          border: Border.all(
            color: selected
                ? PlatypusTheme.borderCrisp
                : Colors.transparent,
          ),
        ),
        child: Row(
          mainAxisAlignment: MainAxisAlignment.center,
          children: [
            Icon(
              icon,
              size: 16,
              color: selected
                  ? PlatypusTheme.brandTeal
                  : PlatypusTheme.textSecondary,
            ),
            const SizedBox(width: 7),
            Text(
              label,
              style: TextStyle(
                fontSize: 13,
                fontWeight: selected ? FontWeight.w700 : FontWeight.w600,
                color: selected
                    ? PlatypusTheme.textPrimary
                    : PlatypusTheme.textSecondary,
              ),
            ),
          ],
        ),
      ),
    );
  }
}
