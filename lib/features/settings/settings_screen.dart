import 'package:flutter/foundation.dart';
import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:intl/intl.dart';
import 'package:package_info_plus/package_info_plus.dart';
import 'package:url_launcher/url_launcher.dart';

import '../../core/theme/platypus_theme.dart';
import '../../core/widgets/tactile_widgets.dart';
import '../../providers/app_providers.dart';
import '../../services/native_tts_service.dart';
import '../profile/course_update_sheet.dart';
import '../profile/markdown_viewer_screen.dart';
import '../profile/update_screen.dart';

/// Settings tab: Audio & TTS, Data Portability, Help & Support, System & App Updates, Legal.
class SettingsScreen extends ConsumerStatefulWidget {
  const SettingsScreen({super.key});

  @override
  ConsumerState<SettingsScreen> createState() => _SettingsScreenState();
}

class _SettingsScreenState extends ConsumerState<SettingsScreen> {
  static const String _repoUrl = 'https://github.com/YTFL/Platypus';
  static const String _issuesUrl = '$_repoUrl/issues';
  static const String _moreAppsUrl = 'https://ytfl.github.io/';
  // Toggle to true when unhiding Support/More Apps/Legal/Version metadata in Settings.
  static final bool _showReleaseExtras = false;

  late final Future<PackageInfo> _packageInfoFuture =
      PackageInfo.fromPlatform();
  late final Future<DateTime?> _releaseDateFuture = _loadBundledReleaseDate();
  TtsVoiceStatus? _ttsStatus;

  @override
  void initState() {
    super.initState();
    WidgetsBinding.instance.addPostFrameCallback((_) => _checkActiveTts());
  }

  Future<void> _checkActiveTts() async {
    final manifest = ref.read(platypusProvider).activeManifest;
    final locale = manifest?.ttsEngineConfig.locale ?? 'ja-JP';
    final status =
        await NativeTtsService.instance.checkLanguageAvailability(locale);
    if (mounted) {
      setState(() => _ttsStatus = status);
    }
  }

  Future<DateTime?> _loadBundledReleaseDate() async {
    try {
      final raw = await rootBundle.loadString('RELEASE_NOTES.md');
      for (final line in raw.replaceAll('\r\n', '\n').split('\n')) {
        final match = RegExp(
          r'Release Date[:\*]*\s*(\d{4}-\d{2}-\d{2}|[A-Za-z]+ \d{1,2}, \d{4})',
          caseSensitive: false,
        ).firstMatch(line);
        if (match != null) {
          final text = match.group(1)!.trim();
          return DateTime.tryParse(text) ??
              DateFormat('MMMM d, y').tryParse(text);
        }
      }
    } catch (_) {}
    return null;
  }

  @override
  Widget build(BuildContext context) {
    final state = ref.watch(platypusProvider);
    final appUpdateState = ref.watch(appUpdateProvider);
    final activeAdapter = state.activeAdapter;

    return SafeArea(
      bottom: false,
      child: ListView(
        padding: const EdgeInsets.fromLTRB(16, 14, 16, 110),
        children: [
          const _SettingsSectionHeading('AUDIO & SPEECH'),
          const SizedBox(height: 8),
          TactileCard(
            padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 8),
            child: ListTile(
              contentPadding: EdgeInsets.zero,
              leading: const Icon(
                Icons.record_voice_over_outlined,
                color: PlatypusTheme.brandTeal,
              ),
              title: const Text(
                'Audio & Speech (Android TTS)',
                style: TextStyle(fontWeight: FontWeight.w700),
              ),
              subtitle: Text(_ttsSubtitle(state.activeManifest?.locale)),
              trailing: const Icon(Icons.chevron_right_rounded),
              onTap: () => _showAudioSettingsSheet(context),
            ),
          ),

          const SizedBox(height: 18),
          const _SettingsSectionHeading('COURSE DATA'),
          const SizedBox(height: 8),
          TactileCard(
            padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 8),
            child: ListTile(
              contentPadding: EdgeInsets.zero,
              leading: const Icon(
                Icons.restart_alt_rounded,
                color: PlatypusTheme.errorBrick,
              ),
              title: const Text(
                'Reset Active Course Progress',
                style: TextStyle(
                  fontWeight: FontWeight.w700,
                  color: PlatypusTheme.errorBrick,
                ),
              ),
              subtitle: Text(
                'Clears XP and active days for ${activeAdapter?.displayName ?? 'this course'}',
              ),
              onTap: () => _confirmResetCourse(context),
            ),
          ),

          const SizedBox(height: 18),
          const _SettingsSectionHeading('HELP & SUPPORT'),
          const SizedBox(height: 8),
          TactileCard(
            padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 8),
            child: Column(
              children: [
                FutureBuilder<PackageInfo>(
                  future: _packageInfoFuture,
                  builder: (context, snapshot) {
                    final version = snapshot.data?.version ?? '0.1.0';
                    return ListTile(
                      contentPadding: EdgeInsets.zero,
                      leading: const Icon(
                        Icons.new_releases_outlined,
                        color: PlatypusTheme.brandTeal,
                      ),
                      title: const Text(
                        "What's New",
                        style: TextStyle(fontWeight: FontWeight.w700),
                      ),
                      subtitle: Text('See updates in v$version'),
                      trailing: const Icon(Icons.chevron_right_rounded),
                      onTap: () => Navigator.of(context).push(
                        MaterialPageRoute<void>(
                          builder: (_) => const MarkdownViewerScreen(
                            title: "What's New",
                            assetPath: 'RELEASE_NOTES.md',
                            sanitizeReleaseNotes: true,
                          ),
                        ),
                      ),
                    );
                  },
                ),
                if (_showReleaseExtras) ...[
                  const Divider(),
                  ListTile(
                    contentPadding: EdgeInsets.zero,
                    leading: const Icon(
                      Icons.favorite_border_rounded,
                      color: PlatypusTheme.brandTeal,
                    ),
                    title: const Text(
                      'Support Platypus',
                      style: TextStyle(fontWeight: FontWeight.w700),
                    ),
                    subtitle: const Text('Star YTFL/Platypus on GitHub'),
                    trailing: const Icon(Icons.open_in_new_rounded, size: 18),
                    onTap: () => _openExternalUrl(_repoUrl),
                  ),
                  const Divider(),
                  ListTile(
                    contentPadding: EdgeInsets.zero,
                    leading: const Icon(
                      Icons.apps_rounded,
                      color: PlatypusTheme.brandTeal,
                    ),
                    title: const Text(
                      'More Apps by Me',
                      style: TextStyle(fontWeight: FontWeight.w700),
                    ),
                    subtitle: const Text('Explore projects on ytfl.github.io'),
                    trailing: const Icon(Icons.open_in_new_rounded, size: 18),
                    onTap: () => _openExternalUrl(_moreAppsUrl),
                  ),
                ],
                const Divider(),
                ListTile(
                  contentPadding: EdgeInsets.zero,
                  leading: const Icon(
                    Icons.bug_report_outlined,
                    color: PlatypusTheme.brandTeal,
                  ),
                  title: const Text(
                    'Report Bug / Request Feature',
                    style: TextStyle(fontWeight: FontWeight.w700),
                  ),
                  subtitle: const Text('Open GitHub Issues board'),
                  trailing: const Icon(Icons.open_in_new_rounded, size: 18),
                  onTap: () => _openExternalUrl(_issuesUrl),
                ),
              ],
            ),
          ),

          const SizedBox(height: 18),
          const _SettingsSectionHeading('SYSTEM & APP UPDATES'),
          const SizedBox(height: 8),
          TactileCard(
            padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 8),
            child: Column(
              children: [
                ListTile(
                  contentPadding: EdgeInsets.zero,
                  leading: Icon(
                    appUpdateState.availableUpdate != null
                        ? Icons.system_update_alt_rounded
                        : Icons.system_update_outlined,
                    color: PlatypusTheme.brandTeal,
                  ),
                  title: const Text(
                    'App Updates',
                    style: TextStyle(fontWeight: FontWeight.w700),
                  ),
                  subtitle: Text(
                    kDebugMode
                        ? 'Unavailable in debug mode (use Developer Options)'
                        : appUpdateState.isChecking
                            ? 'Checking for updates...'
                            : appUpdateState.availableUpdate != null
                                ? 'Update to v${appUpdateState.availableUpdate!.version}'
                                : appUpdateState.hasChecked
                                    ? 'You are on the latest version'
                                    : 'Tap to check for app updates',
                  ),
                  trailing: kDebugMode
                      ? null
                      : appUpdateState.isChecking
                          ? const SizedBox(
                              width: 18,
                              height: 18,
                              child: CircularProgressIndicator(strokeWidth: 2),
                            )
                          : appUpdateState.availableUpdate != null
                              ? const _SettingsStatusPill('Update')
                              : const Icon(Icons.chevron_right_rounded),
                  onTap: kDebugMode || appUpdateState.isChecking
                      ? null
                      : _handleAppUpdateTap,
                ),
                if (_showReleaseExtras) ...[
                  const Divider(),
                  FutureBuilder<PackageInfo>(
                    future: _packageInfoFuture,
                    builder: (context, snapshot) {
                      final v = snapshot.data?.version ?? '0.1.0';
                      final b = snapshot.data?.buildNumber ?? '1';
                      return ListTile(
                        contentPadding: EdgeInsets.zero,
                        leading: const Icon(
                          Icons.info_outline_rounded,
                          color: PlatypusTheme.brandTeal,
                        ),
                        title: const Text(
                          'App Version',
                          style: TextStyle(fontWeight: FontWeight.w700),
                        ),
                        subtitle: Text('v$v (Build $b) • ytfl.platypus.app'),
                      );
                    },
                  ),
                  const Divider(),
                  FutureBuilder<DateTime?>(
                    future: _releaseDateFuture,
                    builder: (context, snapshot) {
                      final date = snapshot.data;
                      return ListTile(
                        contentPadding: EdgeInsets.zero,
                        leading: const Icon(
                          Icons.event_outlined,
                          color: PlatypusTheme.brandTeal,
                        ),
                        title: const Text(
                          'Current Version Release Date',
                          style: TextStyle(fontWeight: FontWeight.w700),
                        ),
                        subtitle: Text(
                          date != null
                              ? DateFormat.yMMMd().format(date)
                              : 'Unavailable',
                        ),
                      );
                    },
                  ),
                ],
              ],
            ),
          ),

          if (_showReleaseExtras) ...[
            const SizedBox(height: 18),
            const _SettingsSectionHeading('PRIVACY & LEGAL'),
            const SizedBox(height: 8),
            TactileCard(
              padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 8),
              child: Column(
                children: [
                  ListTile(
                    contentPadding: EdgeInsets.zero,
                    leading: const Icon(
                      Icons.privacy_tip_outlined,
                      color: PlatypusTheme.brandTeal,
                    ),
                    title: const Text(
                      'Privacy Policy',
                      style: TextStyle(fontWeight: FontWeight.w700),
                    ),
                    subtitle: const Text('Zero telemetry & offline sovereignty'),
                    trailing: const Icon(Icons.chevron_right_rounded),
                    onTap: () => Navigator.of(context).push(
                      MaterialPageRoute<void>(
                        builder: (_) => const MarkdownViewerScreen(
                          title: 'Privacy Policy',
                          assetPath: 'docs/privacy.md',
                        ),
                      ),
                    ),
                  ),
                  const Divider(),
                  ListTile(
                    contentPadding: EdgeInsets.zero,
                    leading: const Icon(
                      Icons.gavel_outlined,
                      color: PlatypusTheme.brandTeal,
                    ),
                    title: const Text(
                      'Terms & GPL-3.0 License',
                      style: TextStyle(fontWeight: FontWeight.w700),
                    ),
                    trailing: const Icon(Icons.chevron_right_rounded),
                    onTap: () => Navigator.of(context).push(
                      MaterialPageRoute<void>(
                        builder: (_) => const MarkdownViewerScreen(
                          title: 'Terms & License',
                          assetPath: 'docs/terms.md',
                        ),
                      ),
                    ),
                  ),
                ],
              ),
            ),
          ],

          if (kDebugMode) ...[
            const SizedBox(height: 18),
            const _SettingsSectionHeading('DEVELOPER OPTIONS'),
            const SizedBox(height: 8),
            TactileCard(
              padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 8),
              borderColor: PlatypusTheme.errorBrick.withValues(alpha: 0.55),
              child: Column(
                children: [
                  ListTile(
                    contentPadding: EdgeInsets.zero,
                    leading: const Icon(
                      Icons.system_update_outlined,
                      color: PlatypusTheme.errorBrick,
                    ),
                    title: const Text('Simulate App Update Screen'),
                    subtitle: const Text(
                      'Preview UpdateFullScreen & progress bar',
                    ),
                    onTap: () async {
                      final sim = await ref
                          .read(appUpdateProvider.notifier)
                          .prepareSimulatedUpdate();
                      if (!context.mounted) return;
                      Navigator.of(context).push(
                        MaterialPageRoute<void>(
                          builder: (_) => UpdateFullScreen(
                            update: sim,
                            isSimulated: true,
                          ),
                        ),
                      );
                    },
                  ),
                  const Divider(),
                  ListTile(
                    contentPadding: EdgeInsets.zero,
                    leading: const Icon(
                      Icons.cloud_download_outlined,
                      color: PlatypusTheme.errorBrick,
                    ),
                    title: const Text('Simulate Course Content Update'),
                    subtitle: const Text(
                      'Test automated language-only update sheet',
                    ),
                    onTap: () {
                      final sim = ref
                          .read(platypusProvider.notifier)
                          .simulateCourseUpdate();
                      if (sim == null) return;
                      showModalBottomSheet<void>(
                        context: context,
                        isScrollControlled: true,
                        builder: (_) =>
                            CourseUpdateSheet(update: sim, isSimulated: true),
                      );
                    },
                  ),
                  const Divider(),
                  ListTile(
                    contentPadding: EdgeInsets.zero,
                    leading: const Icon(
                      Icons.lock_open_rounded,
                      color: PlatypusTheme.errorBrick,
                    ),
                    title: const Text('Unlock All Active Course Nodes'),
                    subtitle: const Text(
                      'Opens all 15 nodes for quick lesson QA',
                    ),
                    onTap: () async {
                      await ref
                          .read(platypusProvider.notifier)
                          .unlockAllActiveNodesForDebug();
                      if (!context.mounted) return;
                      ScaffoldMessenger.of(context).showSnackBar(
                        const SnackBar(
                          content: Text('All active course nodes unlocked.'),
                        ),
                      );
                    },
                  ),
                  const Divider(),
                  ListTile(
                    contentPadding: EdgeInsets.zero,
                    leading: const Icon(
                      Icons.delete_forever_outlined,
                      color: PlatypusTheme.errorBrick,
                    ),
                    title: const Text('Wipe All Local App Data'),
                    subtitle: const Text(
                      'Deletes all Hive boxes and returns to language picker',
                    ),
                    onTap: () => ref
                        .read(platypusProvider.notifier)
                        .wipeAllAppData(),
                  ),
                ],
              ),
            ),
          ],
        ],
      ),
    );
  }

  String _ttsSubtitle(String? locale) {
    final loc = locale ?? 'ja-JP';
    return switch (_ttsStatus) {
      TtsVoiceStatus.available => 'Voice ready ($loc)',
      TtsVoiceStatus.missingData =>
        'Voice data missing ($loc) — tap to install',
      TtsVoiceStatus.unsupported => 'Locale $loc unsupported on device TTS',
      _ => 'Configure speech speed & voice pack ($loc)',
    };
  }

  Future<void> _handleAppUpdateTap() async {
    final update =
        await ref.read(appUpdateProvider.notifier).checkForUpdatesManual();
    if (!mounted) return;
    if (update == null) {
      ScaffoldMessenger.of(context).showSnackBar(
        const SnackBar(
          content: Text('You are already on the latest app version.'),
        ),
      );
      return;
    }
    Navigator.of(context).push(
      MaterialPageRoute<void>(
        builder: (_) => UpdateFullScreen(update: update),
      ),
    );
  }

  Future<void> _openExternalUrl(String url) async {
    final uri = Uri.parse(url);
    final launched = await launchUrl(uri, mode: LaunchMode.externalApplication);
    if (!launched && mounted) {
      ScaffoldMessenger.of(context).showSnackBar(
        SnackBar(content: Text('Could not open $url')),
      );
    }
  }

  void _showAudioSettingsSheet(BuildContext context) {
    showModalBottomSheet<void>(
      context: context,
      isScrollControlled: true,
      builder: (ctx) {
        return Consumer(
          builder: (ctx, modalRef, _) {
            final state = modalRef.watch(platypusProvider);
            final profile = state.profile;
            final manifest = state.activeManifest;
            final ttsConfig = manifest?.ttsEngineConfig;
            final locale = ttsConfig?.locale ?? 'ja-JP';

            return Padding(
              padding: const EdgeInsets.fromLTRB(16, 0, 16, 20),
              child: TactileCard(
                padding: const EdgeInsets.all(20),
                child: Column(
                  mainAxisSize: MainAxisSize.min,
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    const Text(
                      'Audio & Speech (Android TTS)',
                      style: TextStyle(
                        fontSize: 17,
                        fontWeight: FontWeight.w800,
                        color: PlatypusTheme.textPrimary,
                      ),
                    ),
                    const SizedBox(height: 10),
                    SwitchListTile(
                      contentPadding: EdgeInsets.zero,
                      title: const Text('Auto-play lesson speech'),
                      value: profile.autoPlayTts,
                      onChanged: (val) => modalRef
                          .read(platypusProvider.notifier)
                          .updatePreferences(autoPlayTts: val),
                    ),
                    SwitchListTile(
                      contentPadding: EdgeInsets.zero,
                      title: Text(
                        'Show ${state.activeAdapter?.subtextToggleLabel ?? 'Subtext'} overlay',
                      ),
                      value: profile.showSubtext,
                      onChanged: (val) => modalRef
                          .read(platypusProvider.notifier)
                          .updatePreferences(showSubtext: val),
                    ),
                    const SizedBox(height: 8),
                    Text(
                      'Speech Speed Multiplier: ${profile.ttsSpeedMultiplier.toStringAsFixed(2)}x',
                      style: const TextStyle(
                        fontFamily: 'monospace',
                        fontSize: 12,
                        color: PlatypusTheme.textSecondary,
                      ),
                    ),
                    Slider(
                      value: profile.ttsSpeedMultiplier,
                      min: 0.70,
                      max: 1.30,
                      divisions: 12,
                      onChanged: (val) => modalRef
                          .read(platypusProvider.notifier)
                          .updatePreferences(ttsSpeedMultiplier: val),
                    ),
                    const SizedBox(height: 10),
                    Row(
                      children: [
                        Expanded(
                          child: TactileButton(
                            label: 'Test Voice',
                            icon: Icons.volume_up_rounded,
                            onPressed: () {
                              final sample = state.activeNodes.isNotEmpty &&
                                      state.activeNodes.first.coreVocabulary
                                          .isNotEmpty
                                  ? state.activeNodes.first.coreVocabulary
                                      .first.surfaceText
                                  : 'こんにちは';
                              NativeTtsService.instance.speak(
                                sample,
                                locale: locale,
                                speechRate: (ttsConfig?.speechRate ?? 0.92) *
                                    profile.ttsSpeedMultiplier,
                                pitch: ttsConfig?.pitch ?? 1.0,
                              );
                            },
                          ),
                        ),
                        const SizedBox(width: 10),
                        Expanded(
                          child: TactileButton(
                            label: 'Install Voice',
                            icon: Icons.download_for_offline_outlined,
                            backgroundColor: PlatypusTheme.surfaceElevated,
                            bevelColor: PlatypusTheme.bevelDark,
                            borderColor: PlatypusTheme.borderCrisp,
                            onPressed: () =>
                                NativeTtsService.instance.openInstallTtsData(),
                          ),
                        ),
                      ],
                    ),
                  ],
                ),
              ),
            );
          },
        );
      },
    );
  }

  Future<void> _confirmResetCourse(BuildContext context) async {
    final confirm = await showDialog<bool>(
      context: context,
      builder: (ctx) => AlertDialog(
        title: const Text('Reset Course Progress?'),
        content: const Text(
          'Your Active Learning Days, XP, and lesson completions for this language will reset to zero.',
        ),
        actions: [
          TextButton(
            onPressed: () => Navigator.of(ctx).pop(false),
            child: const Text('Cancel'),
          ),
          FilledButton(
            style: FilledButton.styleFrom(
              backgroundColor: PlatypusTheme.errorBrick,
            ),
            onPressed: () => Navigator.of(ctx).pop(true),
            child: const Text('Reset'),
          ),
        ],
      ),
    );
    if (confirm == true) {
      await ref.read(platypusProvider.notifier).resetActiveCourseProgress();
    }
  }
}

class _SettingsSectionHeading extends StatelessWidget {
  const _SettingsSectionHeading(this.text);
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

class _SettingsStatusPill extends StatelessWidget {
  const _SettingsStatusPill(this.label);
  final String label;

  @override
  Widget build(BuildContext context) {
    return Container(
      padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 4),
      decoration: BoxDecoration(
        color: PlatypusTheme.xpBg,
        borderRadius: BorderRadius.circular(999),
        border: Border.all(color: PlatypusTheme.xpBorder),
      ),
      child: Text(
        label,
        style: const TextStyle(
          fontFamily: 'monospace',
          fontSize: 10,
          fontWeight: FontWeight.w700,
          color: PlatypusTheme.xpMustard,
        ),
      ),
    );
  }
}
