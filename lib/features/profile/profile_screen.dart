import 'package:flutter/foundation.dart';
import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:intl/intl.dart';
import 'package:package_info_plus/package_info_plus.dart';
import 'package:url_launcher/url_launcher.dart';

import '../../core/languages/language_registry.dart';
import '../../core/theme/platypus_theme.dart';
import '../../core/widgets/tactile_widgets.dart';
import '../../models/user_progress.dart';
import '../../providers/app_providers.dart';
import '../../services/fsrs_service.dart';
import '../../services/native_tts_service.dart';
import '../onboarding/language_picker_screen.dart';
import 'course_update_sheet.dart';
import 'markdown_viewer_screen.dart';
import 'update_screen.dart';

/// Second tab consolidating learner stats, language packs, updates, and More settings.
class ProfileScreen extends ConsumerStatefulWidget {
  const ProfileScreen({super.key});

  @override
  ConsumerState<ProfileScreen> createState() => _ProfileScreenState();
}

class _ProfileScreenState extends ConsumerState<ProfileScreen> {
  static const String _repoUrl = 'https://github.com/YTFL/Platypus';
  static const String _issuesUrl = '$_repoUrl/issues';
  static const String _moreAppsUrl = 'https://ytfl.github.io/';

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
    final profile = state.profile;
    final activeCourse = state.activeCourseState;
    final activeAdapter = state.activeAdapter;
    final crownSummary = state.totalCrownSummary;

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
                      onPressed: () =>
                          _showEditNameDialog(context, profile.displayName),
                    ),
                  ],
                ),
                const SizedBox(height: 16),
                Row(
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
                    const SizedBox(width: 10),
                    Expanded(
                      child: _ProfileMetricTile(
                        label: 'TOTAL XP',
                        value: '${profile.totalXp}',
                        color: PlatypusTheme.xpMustard,
                      ),
                    ),
                    const SizedBox(width: 10),
                    Expanded(
                      child: _ProfileMetricTile(
                        label: 'CROWNS',
                        value: '${crownSummary.courseCrowns}',
                        subValue: '${crownSummary.progressTowardNext}/5 node',
                        color: PlatypusTheme.crownAmber,
                      ),
                    ),
                  ],
                ),
              ],
            ),
          ),

          const SizedBox(height: 18),
          const _SectionHeading('MY LANGUAGES & UPDATES'),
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
                        ? () => _confirmUninstallCourse(context, course.courseId)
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
                    'Browse All 12 Languages',
                    style: TextStyle(fontWeight: FontWeight.w700),
                  ),
                  subtitle: const Text(
                    'Install packs or preview upcoming languages',
                  ),
                  trailing: const Icon(Icons.chevron_right_rounded),
                  onTap: () => Navigator.of(context).push(
                    MaterialPageRoute<void>(
                      builder: (_) =>
                          const LanguagePickerScreen(allowBack: true),
                    ),
                  ),
                ),
                const Divider(),
                ListTile(
                  contentPadding: EdgeInsets.zero,
                  leading: const Icon(
                    Icons.cloud_sync_outlined,
                    color: PlatypusTheme.brandTeal,
                  ),
                  title: const Text(
                    'Course Content Updates',
                    style: TextStyle(fontWeight: FontWeight.w700),
                  ),
                  subtitle: Text(
                    state.isCheckingCourseUpdates
                        ? 'Checking GitHub courses...'
                        : state.availableCourseUpdates.isNotEmpty
                            ? 'Update ready: v${state.availableCourseUpdates.values.first.remoteVersion}'
                            : activeCourse != null
                                ? 'Installed: ${activeAdapter?.displayName ?? activeCourse.courseId} v${activeCourse.courseVersion}'
                                : 'Tap to check language packs',
                  ),
                  trailing: state.isCheckingCourseUpdates
                      ? const SizedBox(
                          width: 18,
                          height: 18,
                          child: CircularProgressIndicator(strokeWidth: 2),
                        )
                      : state.availableCourseUpdates.isNotEmpty
                          ? const _StatusPill('Update')
                          : const Icon(Icons.chevron_right_rounded),
                  onTap: state.isCheckingCourseUpdates
                      ? null
                      : _handleCourseUpdateTap,
                ),
                const Divider(),
                ListTile(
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
              ],
            ),
          ),

          const SizedBox(height: 18),
          const _SectionHeading('ACTIVITY & DATA PORTABILITY'),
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
                const Divider(),
                ListTile(
                  contentPadding: EdgeInsets.zero,
                  leading: const Icon(
                    Icons.import_export_rounded,
                    color: PlatypusTheme.brandTeal,
                  ),
                  title: const Text(
                    'Export / Import Progress JSON',
                    style: TextStyle(fontWeight: FontWeight.w700),
                  ),
                  subtitle: const Text(
                    'Copy or restore Active Days, XP, Crowns, and FSRS state',
                  ),
                  trailing: const Icon(Icons.chevron_right_rounded),
                  onTap: () => _showBackupSheet(context),
                ),
                const Divider(),
                ListTile(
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
                    'Clears XP, days, and node crowns for ${activeAdapter?.displayName ?? 'this course'}',
                  ),
                  onTap: () => _confirmResetCourse(context),
                ),
              ],
            ),
          ),

          const SizedBox(height: 18),
          const _SectionHeading('HELP & SUPPORT'),
          const SizedBox(height: 8),

          TactileCard(
            padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 8),
            child: Column(
              children: [
                FutureBuilder<PackageInfo>(
                  future: _packageInfoFuture,
                  builder: (context, snapshot) {
                    final version = snapshot.data?.version ?? '1.0.0';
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
                  subtitle: const Text(
                    'Star YTFL/Platypus on GitHub',
                  ),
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
          const _SectionHeading('SYSTEM & APP UPDATES'),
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
                              ? const _StatusPill('Update')
                              : const Icon(Icons.chevron_right_rounded),
                  onTap: kDebugMode || appUpdateState.isChecking
                      ? null
                      : _handleAppUpdateTap,
                ),
                const Divider(),
                FutureBuilder<PackageInfo>(
                  future: _packageInfoFuture,
                  builder: (context, snapshot) {
                    final v = snapshot.data?.version ?? '1.0.0';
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
                      subtitle: Text('v$v (Build $b) • org.platypus.app'),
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
            ),
          ),

          const SizedBox(height: 18),
          const _SectionHeading('PRIVACY & LEGAL'),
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

          if (kDebugMode) ...[
            const SizedBox(height: 18),
            const _SectionHeading('DEVELOPER OPTIONS'),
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
                      'Test v0.1.0 -> v0.2.0 language-only update sheet',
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
      TtsVoiceStatus.missingData => 'Voice data missing ($loc) — tap to install',
      TtsVoiceStatus.unsupported => 'Locale $loc unsupported on device TTS',
      _ => 'Configure speech speed & voice pack ($loc)',
    };
  }

  Future<void> _handleCourseUpdateTap() async {
    final updates = await ref
        .read(platypusProvider.notifier)
        .checkCourseUpdates(silent: false);
    if (!mounted) return;
    if (updates.isEmpty) {
      ScaffoldMessenger.of(context).showSnackBar(
        const SnackBar(
          content: Text('All installed language packs are up to date.'),
        ),
      );
      return;
    }
    showModalBottomSheet<void>(
      context: context,
      isScrollControlled: true,
      builder: (_) => CourseUpdateSheet(update: updates.values.first),
    );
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

  Future<void> _showEditNameDialog(
    BuildContext context,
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
                            separatorBuilder: (context, index) => const Divider(),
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

  void _showBackupSheet(BuildContext context) {
    final importController = TextEditingController();
    showModalBottomSheet<void>(
      context: context,
      isScrollControlled: true,
      builder: (ctx) {
        return Padding(
          padding: EdgeInsets.fromLTRB(
            16,
            0,
            16,
            20 + MediaQuery.of(ctx).viewInsets.bottom,
          ),
          child: TactileCard(
            padding: const EdgeInsets.all(20),
            child: Column(
              mainAxisSize: MainAxisSize.min,
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                const Text(
                  'Progress Backup (JSON)',
                  style: TextStyle(
                    fontSize: 17,
                    fontWeight: FontWeight.w800,
                    color: PlatypusTheme.textPrimary,
                  ),
                ),
                const SizedBox(height: 12),
                TactileButton(
                  label: 'Copy Export JSON to Clipboard',
                  icon: Icons.copy_rounded,
                  onPressed: () async {
                    final json = ref
                        .read(platypusProvider.notifier)
                        .exportProgressBackupJson();
                    await Clipboard.setData(ClipboardData(text: json));
                    if (!ctx.mounted) return;
                    Navigator.of(ctx).pop();
                    ScaffoldMessenger.of(context).showSnackBar(
                      const SnackBar(
                        content: Text('Backup JSON copied to clipboard.'),
                      ),
                    );
                  },
                ),
                const SizedBox(height: 14),
                TextField(
                  controller: importController,
                  maxLines: 3,
                  decoration: const InputDecoration(
                    labelText: 'Paste Backup JSON to Restore',
                    border: OutlineInputBorder(),
                  ),
                ),
                const SizedBox(height: 12),
                TactileButton(
                  label: 'Restore Backup JSON',
                  backgroundColor: PlatypusTheme.surfaceElevated,
                  bevelColor: PlatypusTheme.bevelDark,
                  borderColor: PlatypusTheme.borderCrisp,
                  onPressed: () async {
                    final text = importController.text.trim();
                    if (text.isEmpty) return;
                    try {
                      final restored = await ref
                          .read(platypusProvider.notifier)
                          .importProgressBackupJson(text);
                      if (!ctx.mounted) return;
                      Navigator.of(ctx).pop();
                      ScaffoldMessenger.of(context).showSnackBar(
                        SnackBar(
                          content: Text('Restored $restored node states.'),
                        ),
                      );
                    } catch (e) {
                      if (!ctx.mounted) return;
                      ScaffoldMessenger.of(context).showSnackBar(
                        SnackBar(content: Text('Invalid backup JSON: $e')),
                      );
                    }
                  },
                ),
              ],
            ),
          ),
        );
      },
    ).whenComplete(importController.dispose);
  }

  Future<void> _confirmUninstallCourse(
    BuildContext context,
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

  Future<void> _confirmResetCourse(BuildContext context) async {
    final confirm = await showDialog<bool>(
      context: context,
      builder: (ctx) => AlertDialog(
        title: const Text('Reset Course Progress?'),
        content: const Text(
          'Your Active Learning Days, XP, Crowns, and lesson completions for this language will reset to zero.',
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
        '${adapter.displayName} (v${course.courseVersion})',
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

class _StatusPill extends StatelessWidget {
  const _StatusPill(this.label);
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
