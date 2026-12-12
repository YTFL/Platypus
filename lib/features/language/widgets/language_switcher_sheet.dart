import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../../../core/languages/language_registry.dart';
import '../../../core/theme/platypus_theme.dart';
import '../../../core/widgets/tactile_widgets.dart';
import '../../../providers/app_providers.dart';
import '../../onboarding/language_picker_screen.dart';
import '../../profile/course_update_sheet.dart';

/// Duolingo-style floating course switcher & add-language sheet.
class LanguageSwitcherSheet extends ConsumerWidget {
  const LanguageSwitcherSheet({super.key});

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final state = ref.watch(platypusProvider);
    final installedList = state.installedCourses.values.toList();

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
                  const Text(
                    'Your Languages',
                    style: TextStyle(
                      fontSize: 18,
                      fontWeight: FontWeight.w800,
                      color: PlatypusTheme.textPrimary,
                    ),
                  ),
                  const Spacer(),
                  IconButton(
                    icon: const Icon(Icons.close_rounded),
                    onPressed: () => Navigator.of(context).pop(),
                  ),
                ],
              ),
              const SizedBox(height: 8),
              for (final course in installedList) ...[
                _InstalledCourseRow(
                  courseId: course.courseId,
                  version: course.courseVersion,
                  activeDays: course.activeLearningDays,
                  courseXp: course.courseXp,
                  isActive: state.activeCourseId == course.courseId,
                  hasUpdate:
                      state.availableCourseUpdates.containsKey(course.courseId),
                  onSelect: () async {
                    await ref
                        .read(platypusProvider.notifier)
                        .switchActiveCourse(course.courseId);
                    if (context.mounted) Navigator.of(context).pop();
                  },
                  onUpdate: () {
                    final upd = state.availableCourseUpdates[course.courseId];
                    if (upd == null) return;
                    Navigator.of(context).pop();
                    showModalBottomSheet<void>(
                      context: context,
                      isScrollControlled: true,
                      builder: (_) => CourseUpdateSheet(update: upd),
                    );
                  },
                ),
                const SizedBox(height: 10),
              ],
              const SizedBox(height: 6),
              TactileButton(
                label: 'Add Another Language',
                icon: Icons.add_rounded,
                backgroundColor: PlatypusTheme.surfaceElevated,
                bevelColor: PlatypusTheme.bevelDark,
                borderColor: PlatypusTheme.borderCrisp,
                onPressed: () {
                  Navigator.of(context).pop();
                  Navigator.of(context).push(
                    MaterialPageRoute<void>(
                      builder: (_) => const LanguagePickerScreen(
                        allowBack: true,
                        hideInstalled: true,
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

class _InstalledCourseRow extends StatelessWidget {
  const _InstalledCourseRow({
    required this.courseId,
    required this.version,
    required this.activeDays,
    required this.courseXp,
    required this.isActive,
    required this.hasUpdate,
    required this.onSelect,
    required this.onUpdate,
  });

  final String courseId;
  final String version;
  final int activeDays;
  final int courseXp;
  final bool isActive;
  final bool hasUpdate;
  final VoidCallback onSelect;
  final VoidCallback onUpdate;

  @override
  Widget build(BuildContext context) {
    final adapter = LanguageRegistry.adapterFor(courseId);
    return TactileCard(
      padding: const EdgeInsets.all(14),
      color: isActive
          ? PlatypusTheme.brandTealSoft
          : PlatypusTheme.surfaceElevated,
      borderColor: isActive
          ? PlatypusTheme.brandTeal
          : PlatypusTheme.borderCrisp,
      onTap: onSelect,
      child: Row(
        children: [
          LanguageEmblemStamp(
            scriptGlyph: adapter.emblemScript,
            code: adapter.emblemCode,
            accentColor: adapter.accentColor,
            size: 46,
          ),
          const SizedBox(width: 12),
          Expanded(
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Row(
                  children: [
                    Text(
                      adapter.displayName,
                      style: const TextStyle(
                        fontSize: 15,
                        fontWeight: FontWeight.w800,
                        color: PlatypusTheme.textPrimary,
                      ),
                    ),
                    const SizedBox(width: 8),
                    Text(
                      'v$version',
                      style: const TextStyle(
                        fontFamily: 'monospace',
                        fontSize: 11,
                        color: PlatypusTheme.textSecondary,
                      ),
                    ),
                  ],
                ),
                const SizedBox(height: 4),
                Text(
                  '$activeDays active days • $courseXp XP',
                  style: const TextStyle(
                    fontSize: 12,
                    color: PlatypusTheme.textSecondary,
                  ),
                ),
              ],
            ),
          ),
          if (hasUpdate)
            TextButton(
              onPressed: onUpdate,
              child: const Text(
                'Update',
                style: TextStyle(
                  color: PlatypusTheme.xpMustard,
                  fontWeight: FontWeight.w700,
                ),
              ),
            )
          else if (isActive)
            const Icon(
              Icons.check_circle_rounded,
              color: PlatypusTheme.brandTeal,
            ),
        ],
      ),
    );
  }
}
