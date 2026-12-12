import 'package:flutter/material.dart';
import 'package:flutter_markdown_plus/flutter_markdown_plus.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:intl/intl.dart';
import 'package:url_launcher/url_launcher.dart';

import '../../core/theme/platypus_theme.dart';
import '../../core/widgets/tactile_widgets.dart';
import '../../models/app_update_model.dart';
import '../../providers/app_providers.dart';

/// Full-screen App Binary Update page mirroring Lycoris, AttendMate, and Canele.
class UpdateFullScreen extends ConsumerWidget {
  const UpdateFullScreen({
    super.key,
    required this.update,
    this.isSimulated = false,
  });

  final AppUpdate update;
  final bool isSimulated;

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final updateState = ref.watch(appUpdateProvider);
    final isDownloading = updateState.isDownloading;
    final progress = updateState.downloadProgress;

    return PopScope(
      canPop: !isDownloading,
      child: Scaffold(
        appBar: AppBar(
          automaticallyImplyLeading: !isDownloading,
          title: const Text(
            'App Update Available',
            style: TextStyle(fontWeight: FontWeight.w800),
          ),
          actions: [
            if (!isDownloading)
              IconButton(
                icon: const Icon(Icons.close_rounded),
                tooltip: 'Remind Later',
                onPressed: () => _remindLater(context, ref),
              ),
          ],
        ),
        body: SafeArea(
          child: SingleChildScrollView(
            padding: const EdgeInsets.all(20),
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                TactileCard(
                  padding: const EdgeInsets.all(18),
                  child: Column(
                    children: [
                      Row(
                        mainAxisAlignment: MainAxisAlignment.spaceBetween,
                        children: [
                          Column(
                            crossAxisAlignment: CrossAxisAlignment.start,
                            children: [
                              const Text(
                                'CURRENT VERSION',
                                style: TextStyle(
                                  fontFamily: 'monospace',
                                  fontSize: 10,
                                  fontWeight: FontWeight.w700,
                                  letterSpacing: 0.8,
                                  color: PlatypusTheme.textSecondary,
                                ),
                              ),
                              const SizedBox(height: 4),
                              Text(
                                'v${updateState.currentVersion}',
                                style: const TextStyle(
                                  fontSize: 20,
                                  fontWeight: FontWeight.w800,
                                  color: PlatypusTheme.textPrimary,
                                ),
                              ),
                            ],
                          ),
                          Container(
                            padding: const EdgeInsets.all(8),
                            decoration: BoxDecoration(
                              color: PlatypusTheme.surfaceElevated,
                              shape: BoxShape.circle,
                              border: Border.all(
                                color: PlatypusTheme.borderCrisp,
                              ),
                            ),
                            child: const Icon(
                              Icons.arrow_forward_rounded,
                              size: 18,
                              color: PlatypusTheme.brandTeal,
                            ),
                          ),
                          Column(
                            crossAxisAlignment: CrossAxisAlignment.end,
                            children: [
                              const Text(
                                'NEW VERSION',
                                style: TextStyle(
                                  fontFamily: 'monospace',
                                  fontSize: 10,
                                  fontWeight: FontWeight.w700,
                                  letterSpacing: 0.8,
                                  color: PlatypusTheme.textSecondary,
                                ),
                              ),
                              const SizedBox(height: 4),
                              Text(
                                update.versionInfo,
                                style: const TextStyle(
                                  fontSize: 20,
                                  fontWeight: FontWeight.w800,
                                  color: PlatypusTheme.successSage,
                                ),
                              ),
                            ],
                          ),
                        ],
                      ),
                      if (update.publishedAt != null) ...[
                        const SizedBox(height: 12),
                        const Divider(),
                        const SizedBox(height: 10),
                        Row(
                          children: [
                            const Icon(
                              Icons.calendar_today_outlined,
                              size: 14,
                              color: PlatypusTheme.textSecondary,
                            ),
                            const SizedBox(width: 6),
                            Text(
                              'Released on ${DateFormat('MMMM d, y').format(update.publishedAt!)}',
                              style: const TextStyle(
                                fontSize: 12,
                                color: PlatypusTheme.textSecondary,
                              ),
                            ),
                          ],
                        ),
                      ],
                    ],
                  ),
                ),
                const SizedBox(height: 22),
                const Row(
                  children: [
                    Icon(
                      Icons.new_releases_outlined,
                      size: 18,
                      color: PlatypusTheme.brandTeal,
                    ),
                    SizedBox(width: 8),
                    Text(
                      "What's New",
                      style: TextStyle(
                        fontSize: 16,
                        fontWeight: FontWeight.w800,
                        color: PlatypusTheme.textPrimary,
                      ),
                    ),
                  ],
                ),
                const SizedBox(height: 10),
                TactileCard(
                  padding: const EdgeInsets.all(16),
                  child: MarkdownBody(
                    data: update.changelog.isNotEmpty
                        ? update.changelog
                        : 'No detailed changelog provided for this release.',
                    selectable: true,
                    softLineBreak: true,
                    styleSheet:
                        MarkdownStyleSheet.fromTheme(Theme.of(context)).copyWith(
                      p: const TextStyle(
                        fontSize: 13,
                        height: 1.5,
                        color: PlatypusTheme.textSecondary,
                      ),
                      h1: const TextStyle(
                        fontSize: 16,
                        fontWeight: FontWeight.w800,
                        color: PlatypusTheme.textPrimary,
                      ),
                      h2: const TextStyle(
                        fontSize: 14,
                        fontWeight: FontWeight.w700,
                        color: PlatypusTheme.textPrimary,
                      ),
                      listBullet: const TextStyle(
                        color: PlatypusTheme.brandTeal,
                        fontWeight: FontWeight.bold,
                      ),
                      code: const TextStyle(
                        fontFamily: 'monospace',
                        fontSize: 12,
                        backgroundColor: PlatypusTheme.surfaceInset,
                        color: PlatypusTheme.textPrimary,
                      ),
                    ),
                    onTapLink: (text, href, title) async {
                      if (href != null && href.trim().isNotEmpty) {
                        final uri = Uri.tryParse(href.trim());
                        if (uri != null) {
                          await launchUrl(
                            uri,
                            mode: LaunchMode.externalApplication,
                          );
                        }
                      }
                    },
                  ),
                ),
              ],
            ),
          ),
        ),
        bottomNavigationBar: SafeArea(
          top: false,
          child: Padding(
            padding: const EdgeInsets.fromLTRB(20, 8, 20, 20),
            child: isDownloading
                ? _ClippedDownloadProgressBar(progress: progress)
                : Row(
                    children: [
                      Expanded(
                        child: TactileButton(
                          label: 'Remind Later',
                          backgroundColor: PlatypusTheme.surfaceElevated,
                          bevelColor: PlatypusTheme.bevelDark,
                          borderColor: PlatypusTheme.borderCrisp,
                          onPressed: () => _remindLater(context, ref),
                        ),
                      ),
                      const SizedBox(width: 12),
                      Expanded(
                        child: TactileButton(
                          label: isSimulated ? 'Simulate Install' : 'Install Now',
                          icon: Icons.download_rounded,
                          onPressed: () => _installNow(context, ref),
                        ),
                      ),
                    ],
                  ),
          ),
        ),
      ),
    );
  }

  Future<void> _remindLater(BuildContext context, WidgetRef ref) async {
    if (!isSimulated) {
      await ref.read(appUpdateProvider.notifier).deferUpdate();
    }
    if (!context.mounted) return;
    Navigator.of(context).pop();
    ScaffoldMessenger.of(context).showSnackBar(
      SnackBar(
        content: Text(
          isSimulated
              ? 'Simulated update dismissed.'
              : 'Update deferred for 24 hours.',
        ),
      ),
    );
  }

  Future<void> _installNow(BuildContext context, WidgetRef ref) async {
    if (isSimulated) {
      Navigator.of(context).pop();
      ScaffoldMessenger.of(context).showSnackBar(
        const SnackBar(
          content: Text(
            'Simulated app update flow complete (APK installation skipped in debug mode).',
          ),
        ),
      );
      return;
    }

    final result =
        await ref.read(appUpdateProvider.notifier).downloadAndInstall(update);
    if (!context.mounted) return;

    final messenger = ScaffoldMessenger.of(context);
    switch (result) {
      case InstallResult.installerStarted:
        Navigator.of(context).pop();
        messenger.showSnackBar(
          const SnackBar(
            content: Text('Installer opened. Complete the update to continue.'),
          ),
        );
        break;
      case InstallResult.permissionRequired:
        messenger.showSnackBar(
          SnackBar(
            content: const Text(
              'Allow installs from this source, then tap Install Now again.',
            ),
            action: SnackBarAction(
              label: 'Settings',
              onPressed: () => ref
                  .read(appUpdateProvider.notifier)
                  .openInstallPermissionSettings(),
            ),
          ),
        );
        break;
      case InstallResult.installerUnavailable:
        messenger.showSnackBar(
          const SnackBar(
            content: Text('No installer found to open the APK on this device.'),
          ),
        );
        break;
      case InstallResult.failed:
        messenger.showSnackBar(
          const SnackBar(
            content: Text('Failed to download or launch update APK.'),
          ),
        );
        break;
    }
  }
}

class _ClippedDownloadProgressBar extends StatelessWidget {
  const _ClippedDownloadProgressBar({required this.progress});

  final double progress;

  @override
  Widget build(BuildContext context) {
    final pct = (progress * 100).clamp(0, 100).toInt();
    final label = progress > 0 ? 'Downloading... $pct%' : 'Downloading...';

    return Container(
      height: 48,
      decoration: BoxDecoration(
        color: PlatypusTheme.surfaceElevated,
        borderRadius: BorderRadius.circular(14),
        border: Border.all(color: PlatypusTheme.borderCrisp),
      ),
      child: LayoutBuilder(
        builder: (context, constraints) {
          final width = constraints.maxWidth;
          final filled = width * progress.clamp(0.0, 1.0);
          return Stack(
            children: [
              Center(
                child: Text(
                  label,
                  style: const TextStyle(
                    fontWeight: FontWeight.w700,
                    color: PlatypusTheme.textPrimary,
                  ),
                ),
              ),
              if (filled > 0)
                ClipRect(
                  clipper: _WidthClipper(filled),
                  child: Container(
                    width: width,
                    height: 48,
                    decoration: BoxDecoration(
                      color: PlatypusTheme.brandTeal,
                      borderRadius: BorderRadius.circular(14),
                    ),
                    child: Center(
                      child: Text(
                        label,
                        style: const TextStyle(
                          fontWeight: FontWeight.w700,
                          color: PlatypusTheme.textPrimary,
                        ),
                      ),
                    ),
                  ),
                ),
            ],
          );
        },
      ),
    );
  }
}

class _WidthClipper extends CustomClipper<Rect> {
  _WidthClipper(this.width);
  final double width;

  @override
  Rect getClip(Size size) => Rect.fromLTRB(0, 0, width, size.height);

  @override
  bool shouldReclip(_WidthClipper oldClipper) => oldClipper.width != width;
}
