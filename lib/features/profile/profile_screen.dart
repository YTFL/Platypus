import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:intl/intl.dart';

import '../../core/languages/language_registry.dart';
import '../../core/theme/platypus_theme.dart';
import '../../core/widgets/tactile_widgets.dart';
import '../../models/user_progress.dart';
import '../../providers/app_providers.dart';
import '../../services/fsrs_service.dart';
import '../onboarding/language_picker_screen.dart';

/// Learner profile tab: identity, Active Days / XP, My Languages, and Activity.
class ProfileScreen extends ConsumerWidget {
  const ProfileScreen({super.key});

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final state = ref.watch(platypusProvider);
    final profile = state.profile;
    final activeCourse = state.activeCourseState;
    final activeAdapter = state.activeAdapter;

    final todayYmd = FsrsService.formatYmd(DateTime.now());
    final activeToday = profile.lastGlobalLearningDate == todayYmd;

    return SafeArea(
      bottom: false,
      child: ListView(
        padding: const EdgeInsets.fromLTRB(16, 14, 16, 110),
        children: [
          // 1. Learner Hero Card
          TactileCard(
            padding: const EdgeInsets.all(18),
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Row(
                  children: [
                    Container(
                      width: 52,
                      height: 52,
                      padding: const EdgeInsets.all(8),
                      decoration: BoxDecoration(
                        color: PlatypusTheme.surfaceInset,
                        borderRadius: BorderRadius.circular(14),
                        border: Border.all(color: PlatypusTheme.borderCrisp),
                      ),
                      child: Image.asset(
                        'assets/icon/icon_transparent.png',
                        fit: BoxFit.contain,
                        errorBuilder: (context, error, stackTrace) =>
                            const Icon(
                          Icons.person_rounded,
                          color: PlatypusTheme.brandTeal,
                        ),
                      ),
                    ),
                    const SizedBox(width: 14),
                    Expanded(
                      child: Column(
                        crossAxisAlignment: CrossAxisAlignment.start,
                        children: [
                          Text(
                            profile.displayName,
                            style: const TextStyle(
                              fontSize: 18,
                              fontWeight: FontWeight.w800,
                              color: PlatypusTheme.textPrimary,
                            ),
                          ),
                          const SizedBox(height: 3),
                          Text(
                            activeToday
                                ? 'Active today • Lesson logged'
                                : 'Complete 1 lesson today to count today',
                            style: TextStyle(
                              fontSize: 12,
                              fontWeight: FontWeight.w600,
                              color: activeToday
                                  ? PlatypusTheme.activeDaysSage
                                  : PlatypusTheme.textSecondary,
                            ),
                          ),
                        ],
                      ),
                    ),
                    IconButton(
                      icon: const Icon(Icons.edit_outlined, size: 20),
                      tooltip: 'Edit name',
                      onPressed: () => _showEditNameDialog(
                        context,
                        ref,
                        profile.displayName,
                      ),
                    ),
                  ],
                ),
                const SizedBox(height: 16),
                IntrinsicHeight(
                  child: Row(
                    crossAxisAlignment: CrossAxisAlignment.stretch,
                    children: [
                      Expanded(
                        child: _ProfileMetricTile(
                          label: 'ACTIVE DAYS',
                          value: '${profile.totalActiveLearningDays}',
                          subValue: activeCourse == null
                              ? null
                              : '${activeCourse.activeLearningDays} ${activeAdapter?.emblemCode ?? ''}',
                          color: PlatypusTheme.activeDaysSage,
                        ),
                      ),
                      const SizedBox(width: 12),
                      Expanded(
                        child: _ProfileMetricTile(
                          label: 'TOTAL XP',
                          value: '${profile.totalXp}',
                          color: PlatypusTheme.xpMustard,
                        ),
                      ),
                    ],
                  ),
                ),
              ],
            ),
          ),

          const SizedBox(height: 18),
          const _SectionHeading('MY LANGUAGES'),
          const SizedBox(height: 8),

          TactileCard(
            padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 8),
            child: Column(
              children: [
                for (final course in state.installedCourses.values) ...[
                  _InstalledPackTile(
                    course: course,
                    isActive: state.activeCourseId == course.courseId,
                    onTap: () => ref
                        .read(platypusProvider.notifier)
                        .switchActiveCourse(course.courseId),
                    onDelete: state.installedCourses.length > 1
                        ? () => _confirmUninstallCourse(
                              context,
                              ref,
                              course.courseId,
                            )
                        : null,
                  ),
                  const Divider(),
                ],
                ListTile(
                  contentPadding: EdgeInsets.zero,
                  leading: const Icon(
                    Icons.add_circle_outline_rounded,
                    color: PlatypusTheme.brandTeal,
                  ),
                  title: const Text(
                    'Add Another Language',
                    style: TextStyle(fontWeight: FontWeight.w700),
                  ),
                  subtitle: const Text(
                    'Install new packs or preview upcoming languages',
                  ),
                  trailing: const Icon(Icons.chevron_right_rounded),
                  onTap: () => Navigator.of(context).push(
                    MaterialPageRoute<void>(
                      builder: (_) => const LanguagePickerScreen(
                        allowBack: true,
                        hideInstalled: true,
                      ),
                    ),
                  ),
                ),
              ],
            ),
          ),

          const SizedBox(height: 18),
          const _SectionHeading('RECENT ACTIVITY'),
          const SizedBox(height: 8),

          TactileCard(
            padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 8),
            child: Column(
              children: [
                ListTile(
                  contentPadding: EdgeInsets.zero,
                  leading: const Icon(
                    Icons.history_rounded,
                    color: PlatypusTheme.brandTeal,
                  ),
                  title: const Text(
                    'Lesson Audit Log',
                    style: TextStyle(fontWeight: FontWeight.w700),
                  ),
                  subtitle: Text(
                    '${state.auditLogs.length} completed lessons recorded',
                  ),
                  trailing: const Icon(Icons.chevron_right_rounded),
                  onTap: () => _showAuditLogSheet(context, state.auditLogs),
                ),
              ],
            ),
          ),
        ],
      ),
    );
  }

  Future<void> _showEditNameDialog(
    BuildContext context,
    WidgetRef ref,
    String currentName,
  ) async {
    final controller = TextEditingController(text: currentName);
    final saved = await showDialog<String>(
      context: context,
      builder: (ctx) => AlertDialog(
        title: const Text('Display Name'),
        content: TextField(
          controller: controller,
          maxLength: 32,
          decoration: const InputDecoration(hintText: 'Enter learner name'),
        ),
        actions: [
          TextButton(
            onPressed: () => Navigator.of(ctx).pop(),
            child: const Text('Cancel'),
          ),
          FilledButton(
            onPressed: () => Navigator.of(ctx).pop(controller.text.trim()),
            child: const Text('Save'),
          ),
        ],
      ),
    );
    controller.dispose();
    if (saved != null && saved.isNotEmpty) {
      await ref
          .read(platypusProvider.notifier)
          .updatePreferences(displayName: saved);
    }
  }

  void _showAuditLogSheet(BuildContext context, List<LessonAuditEntry> logs) {
    showModalBottomSheet<void>(
      context: context,
      isScrollControlled: true,
      builder: (ctx) {
        return Padding(
          padding: const EdgeInsets.fromLTRB(16, 0, 16, 20),
          child: TactileCard(
            padding: const EdgeInsets.all(20),
            child: SizedBox(
              height: 420,
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  const Text(
                    'Lesson Audit Log',
                    style: TextStyle(
                      fontSize: 17,
                      fontWeight: FontWeight.w800,
                      color: PlatypusTheme.textPrimary,
                    ),
                  ),
                  const SizedBox(height: 12),
                  Expanded(
                    child: logs.isEmpty
                        ? const Center(
                            child: Text(
                              'No lessons completed yet.',
                              style: TextStyle(
                                color: PlatypusTheme.textSecondary,
                              ),
                            ),
                          )
                        : ListView.separated(
                            itemCount: logs.length,
                            separatorBuilder: (context, index) =>
                                const Divider(),
                            itemBuilder: (_, i) {
                              final log = logs[i];
                              final dt = DateTime.fromMillisecondsSinceEpoch(
                                log.completedAtEpoch * 1000,
                              );
                              return ListTile(
                                contentPadding: EdgeInsets.zero,
                                title: Text(
                                  '${log.nodeId} • L${log.lessonNumber}: ${log.lessonTitle}',
                                  style: const TextStyle(
                                    fontSize: 13,
                                    fontWeight: FontWeight.w700,
                                  ),
                                ),
                                subtitle: Text(
                                  '${(log.accuracyRate * 100).round()}% accuracy • ${log.durationSeconds}s • ${DateFormat.yMMMd().add_jm().format(dt)}',
                                  style: const TextStyle(fontSize: 11),
                                ),
                                trailing: Text(
                                  '+${log.xpEarned} XP',
                                  style: const TextStyle(
                                    fontFamily: 'monospace',
                                    fontSize: 12,
                                    fontWeight: FontWeight.w700,
                                    color: PlatypusTheme.xpMustard,
                                  ),
                                ),
                              );
                            },
                          ),
                  ),
                ],
              ),
            ),
          ),
        );
      },
    );
  }

  Future<void> _confirmUninstallCourse(
    BuildContext context,
    WidgetRef ref,
    String courseId,
  ) async {
    final confirm = await showDialog<bool>(
      context: context,
      builder: (ctx) => AlertDialog(
        title: const Text('Remove Language Pack?'),
        content: Text(
          'This deletes downloaded files and progress for $courseId.',
        ),
        actions: [
          TextButton(
            onPressed: () => Navigator.of(ctx).pop(false),
            child: const Text('Cancel'),
          ),
          FilledButton(
            onPressed: () => Navigator.of(ctx).pop(true),
            child: const Text('Remove'),
          ),
        ],
      ),
    );
    if (confirm == true) {
      await ref.read(platypusProvider.notifier).uninstallCourse(courseId);
    }
  }
}

class _ProfileMetricTile extends StatelessWidget {
  const _ProfileMetricTile({
    required this.label,
    required this.value,
    required this.color,
    this.subValue,
  });

  final String label;
  final String value;
  final Color color;
  final String? subValue;

  @override
  Widget build(BuildContext context) {
    return Container(
      padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 12),
      decoration: BoxDecoration(
        color: PlatypusTheme.surfaceInset,
        borderRadius: BorderRadius.circular(14),
        border: Border.all(color: PlatypusTheme.borderCrisp),
      ),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Text(
            label,
            style: const TextStyle(
              fontFamily: 'monospace',
              fontSize: 9,
              fontWeight: FontWeight.w700,
              color: PlatypusTheme.textSecondary,
            ),
          ),
          const SizedBox(height: 4),
          Text(
            value,
            style: TextStyle(
              fontSize: 20,
              fontWeight: FontWeight.w800,
              color: color,
            ),
          ),
          if (subValue != null && subValue!.trim().isNotEmpty) ...[
            const SizedBox(height: 2),
            Text(
              subValue!,
              style: const TextStyle(
                fontFamily: 'monospace',
                fontSize: 10,
                color: PlatypusTheme.textMuted,
              ),
            ),
          ],
        ],
      ),
    );
  }
}

class _InstalledPackTile extends StatelessWidget {
  const _InstalledPackTile({
    required this.course,
    required this.isActive,
    required this.onTap,
    this.onDelete,
  });

  final InstalledCourseState course;
  final bool isActive;
  final VoidCallback onTap;
  final VoidCallback? onDelete;

  @override
  Widget build(BuildContext context) {
    final adapter = LanguageRegistry.adapterFor(course.courseId);
    return ListTile(
      contentPadding: EdgeInsets.zero,
      leading: LanguageEmblemStamp(
        scriptGlyph: adapter.emblemScript,
        code: adapter.emblemCode,
        accentColor: adapter.accentColor,
        size: 40,
      ),
      title: Text(
        adapter.displayName,
        style: const TextStyle(fontWeight: FontWeight.w700),
      ),
      subtitle: Text(
        '${course.activeLearningDays} active days • ${course.courseXp} XP',
      ),
      trailing: Row(
        mainAxisSize: MainAxisSize.min,
        children: [
          if (isActive)
            const Icon(
              Icons.check_circle_rounded,
              color: PlatypusTheme.brandTeal,
              size: 20,
            ),
          if (onDelete != null)
            IconButton(
              icon: const Icon(
                Icons.delete_outline_rounded,
                size: 20,
                color: PlatypusTheme.textMuted,
              ),
              onPressed: onDelete,
            ),
        ],
      ),
      onTap: onTap,
    );
  }
}

class _SectionHeading extends StatelessWidget {
  const _SectionHeading(this.text);
  final String text;

  @override
  Widget build(BuildContext context) {
    return Padding(
      padding: const EdgeInsets.symmetric(horizontal: 4),
      child: Text(
        text,
        style: const TextStyle(
          fontFamily: 'monospace',
          fontSize: 11,
          fontWeight: FontWeight.w700,
          letterSpacing: 0.9,
          color: PlatypusTheme.textSecondary,
        ),
      ),
    );
  }
}
