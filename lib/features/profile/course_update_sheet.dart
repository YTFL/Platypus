import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../../core/theme/platypus_theme.dart';
import '../../core/widgets/tactile_widgets.dart';
import '../../models/app_update_model.dart';
import '../../providers/app_providers.dart';

/// Floating sheet for updating an installed language pack without touching the APK.
class CourseUpdateSheet extends ConsumerWidget {
  const CourseUpdateSheet({
    super.key,
    required this.update,
    this.isSimulated = false,
  });

  final CourseUpdate update;
  final bool isSimulated;

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final state = ref.watch(platypusProvider);
    final isDownloading = state.isDownloadingCourse &&
        state.downloadingCourseId == update.courseId;

    final nodeSummary = update.changedNodeIds.isEmpty
        ? 'All ${update.totalNodes} nodes'
        : '${update.changedNodeIds.length} of ${update.totalNodes} nodes';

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
                  Icons.cloud_sync_rounded,
                  color: PlatypusTheme.brandTeal,
                  size: 22,
                ),
                const SizedBox(width: 10),
                Expanded(
                  child: Text(
                    '${update.languageName} Content Update',
                    style: const TextStyle(
                      fontSize: 17,
                      fontWeight: FontWeight.w800,
                      color: PlatypusTheme.textPrimary,
                    ),
                  ),
                ),
              ],
            ),
            const SizedBox(height: 14),
            Container(
              padding: const EdgeInsets.all(14),
              decoration: BoxDecoration(
                color: PlatypusTheme.surfaceInset,
                borderRadius: BorderRadius.circular(12),
                border: Border.all(color: PlatypusTheme.borderCrisp),
              ),
              child: Row(
                mainAxisAlignment: MainAxisAlignment.spaceBetween,
                children: [
                  Text(
                    'v${update.currentVersion}',
                    style: const TextStyle(
                      fontFamily: 'monospace',
                      fontSize: 16,
                      fontWeight: FontWeight.w700,
                      color: PlatypusTheme.textSecondary,
                    ),
                  ),
                  const Icon(
                    Icons.arrow_forward_rounded,
                    size: 18,
                    color: PlatypusTheme.brandTeal,
                  ),
                  Text(
                    'v${update.remoteVersion}',
                    style: const TextStyle(
                      fontFamily: 'monospace',
                      fontSize: 16,
                      fontWeight: FontWeight.w800,
                      color: PlatypusTheme.successSage,
                    ),
                  ),
                ],
              ),
            ),
            const SizedBox(height: 12),
            Text(
              'Scope: $nodeSummary • Your Active Learning Days, XP, Crowns, and FSRS memory stay preserved.',
              style: const TextStyle(
                fontSize: 12,
                height: 1.4,
                color: PlatypusTheme.textSecondary,
              ),
            ),
            const SizedBox(height: 12),
            Text(
              update.changelog,
              style: const TextStyle(
                fontSize: 13,
                height: 1.45,
                color: PlatypusTheme.textPrimary,
              ),
            ),
            const SizedBox(height: 18),
            if (isDownloading) ...[
              ClipRRect(
                borderRadius: BorderRadius.circular(8),
                child: LinearProgressIndicator(
                  value:
                      state.downloadProgress > 0 ? state.downloadProgress : null,
                  minHeight: 10,
                  backgroundColor: PlatypusTheme.surfaceInset,
                  color: PlatypusTheme.brandTeal,
                ),
              ),
              const SizedBox(height: 8),
              Text(
                state.downloadStatusText,
                style: const TextStyle(
                  fontFamily: 'monospace',
                  fontSize: 11,
                  color: PlatypusTheme.textSecondary,
                ),
              ),
            ] else
              Row(
                children: [
                  Expanded(
                    child: TactileButton(
                      label: 'Later',
                      backgroundColor: PlatypusTheme.surfaceElevated,
                      bevelColor: PlatypusTheme.bevelDark,
                      borderColor: PlatypusTheme.borderCrisp,
                      onPressed: () => Navigator.of(context).pop(),
                    ),
                  ),
                  const SizedBox(width: 12),
                  Expanded(
                    child: TactileButton(
                      label: isSimulated ? 'Simulate Update' : 'Update Pack',
                      icon: Icons.download_rounded,
                      onPressed: () async {
                        if (isSimulated) {
                          Navigator.of(context).pop();
                          ScaffoldMessenger.of(context).showSnackBar(
                            SnackBar(
                              content: Text(
                                'Simulated ${update.languageName} update to v${update.remoteVersion} complete.',
                              ),
                            ),
                          );
                          return;
                        }
                        final ok = await ref
                            .read(platypusProvider.notifier)
                            .applyCourseUpdate(update);
                        if (!context.mounted) return;
                        Navigator.of(context).pop();
                        ScaffoldMessenger.of(context).showSnackBar(
                          SnackBar(
                            content: Text(
                              ok
                                  ? '${update.languageName} updated to v${update.remoteVersion}.'
                                  : (ref.read(platypusProvider).errorMessage ??
                                      'Course update failed.'),
                            ),
                          ),
                        );
                      },
                    ),
                  ),
                ],
              ),
          ],
        ),
      ),
    );
  }
}
