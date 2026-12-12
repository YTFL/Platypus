import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../../core/languages/language_registry.dart';
import '../../core/theme/platypus_theme.dart';
import '../../core/widgets/tactile_widgets.dart';
import '../../models/course_manifest.dart';
import '../../providers/app_providers.dart';

/// Opening & add-language selector displaying all 12 courses.
class LanguagePickerScreen extends ConsumerWidget {
  const LanguagePickerScreen({
    super.key,
    this.allowBack = false,
    this.hideInstalled = false,
  });

  final bool allowBack;
  final bool hideInstalled;

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final state = ref.watch(platypusProvider);
    final availableCourses = state.catalog
        .where(
          (c) =>
              c.isAvailable &&
              (!hideInstalled || !state.installedCourses.containsKey(c.courseId)),
        )
        .toList(growable: false);
    final comingSoonCourses = state.catalog
        .where(
          (c) =>
              !c.isAvailable &&
              (!hideInstalled || !state.installedCourses.containsKey(c.courseId)),
        )
        .toList(growable: false);

    return Scaffold(
      appBar: allowBack
          ? AppBar(
              title: Text(
                hideInstalled ? 'Add Another Language' : 'Choose a Language',
                style: const TextStyle(fontWeight: FontWeight.w800),
              ),
            )
          : null,
      body: SafeArea(
        child: CustomScrollView(
          slivers: [
            SliverPadding(
              padding: const EdgeInsets.fromLTRB(20, 16, 20, 32),
              sliver: SliverList(
                delegate: SliverChildListDelegate([
                  if (!allowBack) ...[
                    _HeroHeader(),
                    const SizedBox(height: 20),
                  ],
                  if (state.errorMessage != null) ...[
                    _ErrorBanner(message: state.errorMessage!),
                    const SizedBox(height: 16),
                  ],
                  if (availableCourses.isNotEmpty) ...[
                    const Text(
                      'AVAILABLE COURSES',
                      style: TextStyle(
                        fontFamily: 'monospace',
                        fontSize: 11,
                        fontWeight: FontWeight.w700,
                        letterSpacing: 1.0,
                        color: PlatypusTheme.textSecondary,
                      ),
                    ),
                    const SizedBox(height: 10),
                    for (final entry in availableCourses)
                      Padding(
                        padding: const EdgeInsets.only(bottom: 12),
                        child: _LanguageCourseTile(
                          entry: entry,
                          isInstalled: state.installedCourses
                              .containsKey(entry.courseId),
                          isDownloading: state.isDownloadingCourse &&
                              state.downloadingCourseId == entry.courseId,
                          progress: state.downloadProgress,
                          statusText: state.downloadStatusText,
                          onTap: () =>
                              _handleAvailableTap(context, ref, entry),
                        ),
                      ),
                    const SizedBox(height: 14),
                  ] else if (hideInstalled) ...[
                    TactileCard(
                      padding: const EdgeInsets.all(14),
                      color: PlatypusTheme.surfaceCard,
                      child: const Text(
                        'All currently available courses are already installed. More languages are coming soon.',
                        style: TextStyle(
                          fontSize: 13,
                          color: PlatypusTheme.textSecondary,
                        ),
                      ),
                    ),
                    const SizedBox(height: 18),
                  ],
                  const Text(
                    'COMING SOON',
                    style: TextStyle(
                      fontFamily: 'monospace',
                      fontSize: 11,
                      fontWeight: FontWeight.w700,
                      letterSpacing: 1.0,
                      color: PlatypusTheme.textMuted,
                    ),
                  ),
                  const SizedBox(height: 10),
                  GridView.builder(
                    shrinkWrap: true,
                    physics: const NeverScrollableScrollPhysics(),
                    itemCount: comingSoonCourses.length,
                    gridDelegate:
                        const SliverGridDelegateWithFixedCrossAxisCount(
                      crossAxisCount: 2,
                      crossAxisSpacing: 12,
                      mainAxisSpacing: 12,
                      childAspectRatio: 1.48,
                    ),
                    itemBuilder: (context, index) {
                      final entry = comingSoonCourses[index];
                      return _ComingSoonTile(
                        entry: entry,
                        onTap: () => _showComingSoonSheet(context, entry),
                      );
                    },
                  ),
                ]),
              ),
            ),
          ],
        ),
      ),
    );
  }

  Future<void> _handleAvailableTap(
    BuildContext context,
    WidgetRef ref,
    CourseCatalogEntry entry,
  ) async {
    final notifier = ref.read(platypusProvider.notifier);
    final current = ref.read(platypusProvider);

    if (current.installedCourses.containsKey(entry.courseId)) {
      await notifier.switchActiveCourse(entry.courseId);
      if (context.mounted && allowBack) {
        Navigator.of(context).pop();
      }
      return;
    }

    final ok = await notifier.downloadAndActivateCourse(entry.courseId);
    if (!context.mounted) return;

    if (ok) {
      if (allowBack) {
        Navigator.of(context).pop();
      }
    } else {
      ScaffoldMessenger.of(context).showSnackBar(
        SnackBar(
          content: Text(
            ref.read(platypusProvider).errorMessage ??
                'Could not download ${entry.language}. Check your connection and retry.',
          ),
        ),
      );
    }
  }

  void _showComingSoonSheet(BuildContext context, CourseCatalogEntry entry) {
    final adapter =
        LanguageRegistry.adapterFor(entry.courseId, catalogEntry: entry);

    showModalBottomSheet<void>(
      context: context,
      isScrollControlled: true,
      builder: (ctx) {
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
                    LanguageEmblemStamp(
                      scriptGlyph: adapter.emblemScript,
                      code: adapter.emblemCode,
                      accentColor: adapter.accentColor,
                      size: 52,
                    ),
                    const SizedBox(width: 14),
                    Expanded(
                      child: Column(
                        crossAxisAlignment: CrossAxisAlignment.start,
                        children: [
                          Text(
                            entry.language,
                            style: const TextStyle(
                              fontSize: 18,
                              fontWeight: FontWeight.w800,
                              color: PlatypusTheme.textPrimary,
                            ),
                          ),
                          const SizedBox(height: 2),
                          Text(
                            entry.nativeName,
                            textDirection: adapter.textDirection,
                            style: const TextStyle(
                              fontSize: 14,
                              color: PlatypusTheme.textSecondary,
                            ),
                          ),
                        ],
                      ),
                    ),
                    Container(
                      padding: const EdgeInsets.symmetric(
                        horizontal: 10,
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
                          color: PlatypusTheme.textSecondary,
                        ),
                      ),
                    ),
                  ],
                ),
                const SizedBox(height: 16),
                Text(
                  adapter.plannedSummary.isNotEmpty
                      ? adapter.plannedSummary
                      : entry.changelog,
                  style: const TextStyle(
                    fontSize: 14,
                    height: 1.5,
                    color: PlatypusTheme.textSecondary,
                  ),
                ),
                const SizedBox(height: 12),
                Container(
                  padding: const EdgeInsets.all(12),
                  decoration: BoxDecoration(
                    color: PlatypusTheme.surfaceInset,
                    borderRadius: BorderRadius.circular(12),
                    border: Border.all(color: PlatypusTheme.borderCrisp),
                  ),
                  child: Row(
                    children: [
                      const Icon(
                        Icons.cloud_download_outlined,
                        size: 18,
                        color: PlatypusTheme.brandTeal,
                      ),
                      const SizedBox(width: 10),
                      Expanded(
                        child: Text(
                          'This pack will download on demand from GitHub once published — no app update required.',
                          style: const TextStyle(
                            fontSize: 12,
                            color: PlatypusTheme.textSecondary,
                            height: 1.4,
                          ),
                        ),
                      ),
                    ],
                  ),
                ),
                const SizedBox(height: 18),
                TactileButton(
                  label: 'Got It',
                  onPressed: () => Navigator.of(ctx).pop(),
                ),
              ],
            ),
            ),
          ),
        );
      },
    );
  }
}

class _HeroHeader extends StatelessWidget {
  @override
  Widget build(BuildContext context) {
    return TactileCard(
      padding: const EdgeInsets.all(20),
      color: PlatypusTheme.surfaceCard,
      child: Row(
        children: [
          FloatingBuoyant(
            child: Container(
              width: 64,
              height: 64,
              padding: const EdgeInsets.all(10),
              decoration: BoxDecoration(
                color: PlatypusTheme.surfaceInset,
                borderRadius: BorderRadius.circular(16),
                border: Border.all(color: PlatypusTheme.borderCrisp),
              ),
              child: Image.asset(
                'assets/icon/icon_transparent.png',
                fit: BoxFit.contain,
                errorBuilder: (context, error, stackTrace) => const Icon(
                  Icons.translate_rounded,
                  color: PlatypusTheme.brandTeal,
                  size: 30,
                ),
              ),
            ),
          ),
          const SizedBox(width: 16),
          const Expanded(
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Text(
                  'Pick a Language',
                  style: TextStyle(
                    fontSize: 20,
                    fontWeight: FontWeight.w800,
                    color: PlatypusTheme.textPrimary,
                  ),
                ),
                SizedBox(height: 4),
                Text(
                  'Courses download on demand from GitHub so Platypus stays fast and unbloated.',
                  style: TextStyle(
                    fontSize: 13,
                    height: 1.4,
                    color: PlatypusTheme.textSecondary,
                  ),
                ),
              ],
            ),
          ),
        ],
      ),
    );
  }
}

class _LanguageCourseTile extends StatelessWidget {
  const _LanguageCourseTile({
    required this.entry,
    required this.isInstalled,
    required this.isDownloading,
    required this.progress,
    required this.statusText,
    required this.onTap,
  });

  final CourseCatalogEntry entry;
  final bool isInstalled;
  final bool isDownloading;
  final double progress;
  final String statusText;
  final VoidCallback onTap;

  @override
  Widget build(BuildContext context) {
    final adapter =
        LanguageRegistry.adapterFor(entry.courseId, catalogEntry: entry);

    return TactileCard(
      padding: const EdgeInsets.all(16),
      color: PlatypusTheme.surfaceElevated,
      borderColor: PlatypusTheme.brandTeal.withValues(alpha: 0.65),
      bevelColor: PlatypusTheme.brandTealBevel,
      onTap: isDownloading ? null : onTap,
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Row(
            children: [
              LanguageEmblemStamp(
                scriptGlyph: adapter.emblemScript,
                code: adapter.emblemCode,
                accentColor: adapter.accentColor,
                size: 52,
              ),
              const SizedBox(width: 14),
              Expanded(
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    Row(
                      children: [
                        Text(
                          entry.language,
                          style: const TextStyle(
                            fontSize: 17,
                            fontWeight: FontWeight.w800,
                            color: PlatypusTheme.textPrimary,
                          ),
                        ),
                        const SizedBox(width: 8),
                        Text(
                          entry.nativeName,
                          style: const TextStyle(
                            fontSize: 14,
                            color: PlatypusTheme.textSecondary,
                          ),
                        ),
                      ],
                    ),
                    const SizedBox(height: 6),
                    Wrap(
                      spacing: 8,
                      runSpacing: 4,
                      children: [
                        _MiniTag(
                          label: isInstalled ? 'INSTALLED' : 'AVAILABLE',
                          color: isInstalled
                              ? PlatypusTheme.successSage
                              : PlatypusTheme.brandTeal,
                          bgColor: isInstalled
                              ? PlatypusTheme.successBg
                              : PlatypusTheme.brandTealSoft,
                        ),
                        _MiniTag(
                          label: '${entry.totalNodes} NODES',
                          color: PlatypusTheme.textSecondary,
                          bgColor: PlatypusTheme.surfaceInset,
                        ),
                      ],
                    ),
                  ],
                ),
              ),
              Icon(
                isInstalled
                    ? Icons.arrow_forward_rounded
                    : Icons.download_rounded,
                color: PlatypusTheme.textPrimary,
              ),
            ],
          ),
          if (isDownloading) ...[
            const SizedBox(height: 14),
            ClipRRect(
              borderRadius: BorderRadius.circular(8),
              child: LinearProgressIndicator(
                value: progress > 0 ? progress : null,
                minHeight: 10,
                backgroundColor: PlatypusTheme.surfaceInset,
                color: PlatypusTheme.brandTeal,
              ),
            ),
            const SizedBox(height: 8),
            Text(
              statusText,
              style: const TextStyle(
                fontFamily: 'monospace',
                fontSize: 11,
                color: PlatypusTheme.textSecondary,
              ),
            ),
          ],
        ],
      ),
    );
  }
}

class _ComingSoonTile extends StatelessWidget {
  const _ComingSoonTile({
    required this.entry,
    required this.onTap,
  });

  final CourseCatalogEntry entry;
  final VoidCallback onTap;

  @override
  Widget build(BuildContext context) {
    final adapter =
        LanguageRegistry.adapterFor(entry.courseId, catalogEntry: entry);

    return TactileCard(
      padding: const EdgeInsets.all(12),
      color: PlatypusTheme.surfaceCard,
      borderColor: PlatypusTheme.borderCrisp,
      onTap: onTap,
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        mainAxisAlignment: MainAxisAlignment.spaceBetween,
        children: [
          Row(
            children: [
              LanguageEmblemStamp(
                scriptGlyph: adapter.emblemScript,
                code: adapter.emblemCode,
                accentColor: adapter.accentColor,
                size: 38,
                isAvailable: false,
              ),
              const Spacer(),
              Container(
                padding:
                    const EdgeInsets.symmetric(horizontal: 7, vertical: 3),
                decoration: BoxDecoration(
                  color: PlatypusTheme.surfaceInset,
                  borderRadius: BorderRadius.circular(999),
                  border: Border.all(color: PlatypusTheme.borderCrisp),
                ),
                child: const Text(
                  'SOON',
                  style: TextStyle(
                    fontFamily: 'monospace',
                    fontSize: 9,
                    fontWeight: FontWeight.w700,
                    color: PlatypusTheme.textMuted,
                  ),
                ),
              ),
            ],
          ),
          Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              Text(
                entry.language,
                maxLines: 1,
                overflow: TextOverflow.ellipsis,
                style: const TextStyle(
                  fontSize: 14,
                  fontWeight: FontWeight.w700,
                  color: PlatypusTheme.textPrimary,
                ),
              ),
              Text(
                entry.nativeName,
                maxLines: 1,
                overflow: TextOverflow.ellipsis,
                textDirection: adapter.textDirection,
                style: const TextStyle(
                  fontSize: 12,
                  color: PlatypusTheme.textSecondary,
                ),
              ),
            ],
          ),
        ],
      ),
    );
  }
}

class _MiniTag extends StatelessWidget {
  const _MiniTag({
    required this.label,
    required this.color,
    required this.bgColor,
  });

  final String label;
  final Color color;
  final Color bgColor;

  @override
  Widget build(BuildContext context) {
    return Container(
      padding: const EdgeInsets.symmetric(horizontal: 8, vertical: 3),
      decoration: BoxDecoration(
        color: bgColor,
        borderRadius: BorderRadius.circular(999),
        border: Border.all(color: color.withValues(alpha: 0.45)),
      ),
      child: Text(
        label,
        style: TextStyle(
          fontFamily: 'monospace',
          fontSize: 10,
          fontWeight: FontWeight.w700,
          color: color,
        ),
      ),
    );
  }
}

class _ErrorBanner extends StatelessWidget {
  const _ErrorBanner({required this.message});

  final String message;

  @override
  Widget build(BuildContext context) {
    return TactileCard(
      padding: const EdgeInsets.all(14),
      color: PlatypusTheme.errorBg,
      borderColor: PlatypusTheme.errorBrick,
      child: Row(
        children: [
          const Icon(
            Icons.wifi_off_rounded,
            color: PlatypusTheme.errorBrick,
            size: 20,
          ),
          const SizedBox(width: 10),
          Expanded(
            child: Text(
              message,
              style: const TextStyle(
                fontSize: 12,
                color: PlatypusTheme.textPrimary,
              ),
            ),
          ),
        ],
      ),
    );
  }
}
