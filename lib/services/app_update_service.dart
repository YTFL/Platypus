import 'dart:convert';
import 'dart:io';

import 'package:flutter/foundation.dart';
import 'package:flutter/services.dart';
import 'package:http/http.dart' as http;
import 'package:open_filex/open_filex.dart';
import 'package:package_info_plus/package_info_plus.dart';
import 'package:path_provider/path_provider.dart';

import '../core/storage/hive_boxes.dart';
import '../models/app_update_model.dart';
import '../models/user_progress.dart';

/// GitHub Releases + `update.json` app binary updater following Lycoris/AttendMate/Canele.
class AppUpdateService {
  AppUpdateService({http.Client? client}) : _client = client ?? http.Client();

  static const String repoOwner = 'YTFL';
  static const String repoName = 'Platypus';
  static const String updateJsonUrl =
      'https://raw.githubusercontent.com/$repoOwner/$repoName/main/update.json';
  static const String latestReleaseUrl =
      'https://api.github.com/repos/$repoOwner/$repoName/releases/latest';

  static const MethodChannel _platform = MethodChannel('ytfl.platypus.app/update');
  static const Duration reminderPeriod = Duration(hours: 24);
  static const String _apkFileName = 'platypus-update.apk';

  final http.Client _client;

  UserProfile _readProfile() {
    final raw = HiveBoxes.userProfileBox.get(HiveBoxes.profileDocKey);
    if (raw is Map) return UserProfile.fromMap(raw);
    return const UserProfile();
  }

  Future<void> _writeProfile(UserProfile profile) {
    return HiveBoxes.userProfileBox.put(HiveBoxes.profileDocKey, profile.toMap());
  }

  /// Checks whether a newer app binary exists on GitHub, respecting 24h deferral.
  Future<AppUpdate?> checkForUpdate({bool respectDeferral = true}) async {
    try {
      await HiveBoxes.init();
      final profile = _readProfile();
      if (respectDeferral) {
        final deferredUntil = profile.updateDeferredUntil;
        if (deferredUntil != null && DateTime.now().isBefore(deferredUntil)) {
          return null;
        }
      }

      final remoteUpdate = await fetchRemoteUpdate();
      if (remoteUpdate == null) return null;

      final packageInfo = await PackageInfo.fromPlatform();
      final currentVersion = packageInfo.version;
      final currentBuildNumber = int.tryParse(packageInfo.buildNumber) ?? 0;

      final versionCmp = AppUpdate.compareVersions(
        remoteUpdate.version,
        currentVersion,
      );
      final hasUpdate = versionCmp > 0 ||
          (versionCmp == 0 && remoteUpdate.buildNumber > currentBuildNumber);

      await _writeProfile(
        profile.copyWith(lastUpdateCheckAtIso: DateTime.now().toIso8601String()),
      );

      if (hasUpdate) return remoteUpdate;

      await deleteDownloadedAPK();
      return null;
    } catch (e) {
      debugPrint('AppUpdateService.checkForUpdate error: $e');
      return null;
    }
  }

  /// Checks `update.json` first and enriches with GitHub release notes & assets.
  Future<AppUpdate?> fetchRemoteUpdate() async {
    try {
      try {
        final freshUrl = Uri.parse(updateJsonUrl).replace(
          queryParameters: {
            '_t': DateTime.now().millisecondsSinceEpoch.toString(),
          },
        );
        final res = await _client
            .get(freshUrl, headers: const {'Cache-Control': 'no-cache'})
            .timeout(const Duration(seconds: 10));
        if (res.statusCode == 200) {
          final decoded =
              jsonDecode(utf8.decode(res.bodyBytes)) as Map<String, dynamic>;
          final base = AppUpdate.fromJson(decoded);
          return await _enrichWithGitHubRelease(base);
        }
      } catch (_) {}

      return await _fetchFromLatestRelease();
    } catch (e) {
      debugPrint('AppUpdateService.fetchRemoteUpdate error: $e');
      return null;
    }
  }

  Future<AppUpdate?> _fetchFromLatestRelease() async {
    try {
      final res = await _client
          .get(Uri.parse(latestReleaseUrl))
          .timeout(const Duration(seconds: 10));
      if (res.statusCode != 200) return null;

      final data = jsonDecode(res.body) as Map<String, dynamic>;
      final tag =
          (data['tag_name'] as String? ?? '0.1.0').replaceFirst(RegExp(r'^v'), '');
      final body = data['body'] as String? ?? '';
      final publishedAtStr = data['published_at'] as String?;
      final apkUrl = _findApkUrlFromAssets(data['assets'] as List<dynamic>?);

      return AppUpdate(
        version: tag,
        buildNumber: 1,
        changelog: sanitizeReleaseNotes(body),
        downloadUrl: apkUrl ?? _defaultApkUrl(tag),
        publishedAt:
            publishedAtStr == null ? null : DateTime.tryParse(publishedAtStr),
      );
    } catch (_) {
      return null;
    }
  }

  Future<AppUpdate> _enrichWithGitHubRelease(AppUpdate base) async {
    try {
      final tagUrl =
          'https://api.github.com/repos/$repoOwner/$repoName/releases/tags/v${base.version}';
      final res = await _client
          .get(Uri.parse(tagUrl))
          .timeout(const Duration(seconds: 10));
      if (res.statusCode == 200) {
        final data = jsonDecode(res.body) as Map<String, dynamic>;
        final body = data['body'] as String? ?? '';
        final apkUrl = _findApkUrlFromAssets(data['assets'] as List<dynamic>?);
        final publishedAtStr = data['published_at'] as String?;

        return base.copyWith(
          changelog: body.isNotEmpty ? sanitizeReleaseNotes(body) : base.changelog,
          downloadUrl: base.downloadUrl ?? apkUrl ?? _defaultApkUrl(base.version),
          publishedAt: publishedAtStr != null
              ? DateTime.tryParse(publishedAtStr)
              : base.publishedAt,
        );
      }
    } catch (_) {}
    return base.copyWith(
      downloadUrl: base.downloadUrl ?? _defaultApkUrl(base.version),
    );
  }

  static String _defaultApkUrl(String version) =>
      'https://github.com/$repoOwner/$repoName/releases/download/v$version/Platypus-v$version.apk';

  static String? _findApkUrlFromAssets(List<dynamic>? assets) {
    if (assets == null || assets.isEmpty) return null;
    String? fallback;
    for (final asset in assets) {
      if (asset is Map<String, dynamic>) {
        final name = (asset['name'] as String? ?? '').toLowerCase();
        if (name.endsWith('.apk')) {
          final url = asset['browser_download_url'] as String?;
          if (name.contains('arm64') || name.startsWith('platypus')) {
            return url;
          }
          fallback ??= url;
        }
      }
    }
    return fallback;
  }

  /// Downloads the update APK to app documents directory with live progress `0.0..1.0`.
  Future<File?> downloadAPK(
    String remoteVersion, {
    String? downloadUrl,
    void Function(double progress)? onProgress,
  }) async {
    try {
      final url = downloadUrl ?? _defaultApkUrl(remoteVersion);
      final dir = await getApplicationDocumentsDirectory();
      final targetFile = File('${dir.path}/$_apkFileName');
      if (await targetFile.exists()) {
        await targetFile.delete();
      }

      final request = http.Request('GET', Uri.parse(url));
      final streamed =
          await _client.send(request).timeout(const Duration(seconds: 30));
      if (streamed.statusCode != 200) return null;

      final totalBytes = streamed.contentLength ?? 0;
      var receivedBytes = 0;
      final sink = targetFile.openWrite();

      await for (final chunk in streamed.stream) {
        sink.add(chunk);
        receivedBytes += chunk.length;
        if (totalBytes > 0) {
          onProgress?.call((receivedBytes / totalBytes).clamp(0.0, 1.0));
        }
      }
      await sink.flush();
      await sink.close();

      if (await targetFile.exists()) {
        onProgress?.call(1.0);
        return targetFile;
      }
      return null;
    } catch (e) {
      debugPrint('AppUpdateService.downloadAPK error: $e');
      return null;
    }
  }

  Future<InstallResult> installAPK(File apkFile) async {
    try {
      if (!Platform.isAndroid || !await apkFile.exists()) {
        return InstallResult.failed;
      }

      try {
        final result = await _platform.invokeMethod<String>(
          'installAPK',
          {'apkPath': apkFile.path},
        );
        if (result == 'installer_started') return InstallResult.installerStarted;
        if (result == 'permission_required') {
          return InstallResult.permissionRequired;
        }
        if (result == 'installer_not_found') {
          return InstallResult.installerUnavailable;
        }
      } catch (e) {
        debugPrint('AppUpdateService native install channel error: $e');
      }

      final openResult = await OpenFilex.open(
        apkFile.path,
        type: 'application/vnd.android.package-archive',
      );
      return switch (openResult.type) {
        ResultType.done => InstallResult.installerStarted,
        ResultType.noAppToOpen => InstallResult.installerUnavailable,
        ResultType.permissionDenied => InstallResult.permissionRequired,
        ResultType.fileNotFound || ResultType.error => InstallResult.failed,
      };
    } catch (_) {
      return InstallResult.failed;
    }
  }

  Future<void> openInstallPermissionSettings() async {
    try {
      if (Platform.isAndroid) {
        await _platform.invokeMethod('openInstallPermissionSettings');
      }
    } catch (_) {}
  }

  Future<void> deleteDownloadedAPK() async {
    try {
      final dir = await getApplicationDocumentsDirectory();
      final file = File('${dir.path}/$_apkFileName');
      if (await file.exists()) {
        await file.delete();
      }
    } catch (_) {}
  }

  Future<void> deferUpdate() async {
    final profile = _readProfile();
    final until = DateTime.now().add(reminderPeriod).toIso8601String();
    await _writeProfile(profile.copyWith(updateDeferredUntilIso: until));
  }

  Future<void> clearDeferral() async {
    final profile = _readProfile();
    await _writeProfile(profile.copyWith(clearUpdateDeferral: true));
  }

  /// Fetches latest GitHub release or returns a fallback mock for Debug simulation.
  Future<AppUpdate> fetchLatestReleaseForSimulation() async {
    final latest = await _fetchFromLatestRelease();
    if (latest != null) return latest;
    return AppUpdate(
      version: '1.1.0',
      buildNumber: 99,
      changelog:
          '## Simulated App Release\n\n'
          '- Improved floating island transitions and tactile lesson cards.\n'
          '- Updated Android Native TTS latency and voice pack detection.\n'
          '- Verified independent course update isolation.',
      publishedAt: DateTime.now(),
    );
  }

  /// Sanitizes GitHub markdown release notes identically to AttendMate/Lycoris/Canele.
  static String sanitizeReleaseNotes(String markdown) {
    final normalized = markdown.replaceAll('\r\n', '\n').trim();
    if (normalized.isEmpty) return normalized;

    var lines = normalized.split('\n');
    lines = _removeTopMetadataBlock(lines);
    lines = _removeInstallationSection(lines);
    lines = _removeTrailingDividersAndFooters(lines);
    return lines.join('\n').trim();
  }

  static List<String> _removeTopMetadataBlock(List<String> lines) {
    final firstNonEmptyIndex = lines.indexWhere((l) => l.trim().isNotEmpty);
    if (firstNonEmptyIndex == -1) return lines;
    if (!lines[firstNonEmptyIndex].trim().startsWith('# ')) return lines;

    final separatorIndex = lines.indexWhere(
      (l) => l.trim() == '---',
      firstNonEmptyIndex,
    );
    if (separatorIndex == -1) return lines;
    return lines.sublist(separatorIndex + 1);
  }

  static List<String> _removeInstallationSection(List<String> lines) {
    final installHeader = RegExp(r'^#{1,6}\s+.*installation', caseSensitive: false);
    final sectionHeader = RegExp(r'^#{1,6}\s+');
    final start = lines.indexWhere((l) => installHeader.hasMatch(l.trim()));
    if (start == -1) return lines;

    var end = lines.length;
    for (var i = start + 1; i < lines.length; i++) {
      if (sectionHeader.hasMatch(lines[i].trim())) {
        end = i;
        break;
      }
    }
    return [...lines.sublist(0, start), ...lines.sublist(end)];
  }

  static List<String> _removeTrailingDividersAndFooters(List<String> lines) {
    final copy = List<String>.from(lines);
    while (copy.isNotEmpty) {
      final trimmed = copy.last.trim();
      final lower = trimmed.toLowerCase();
      if (trimmed.isEmpty ||
          trimmed == '---' ||
          trimmed == '***' ||
          trimmed == '___' ||
          lower.startsWith('for full history') ||
          lower.startsWith('see [changelog.md]') ||
          lower.startsWith('for full details')) {
        copy.removeLast();
      } else {
        break;
      }
    }
    return copy;
  }
}
