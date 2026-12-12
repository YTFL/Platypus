enum InstallResult {
  installerStarted,
  permissionRequired,
  installerUnavailable,
  failed,
}

/// App binary update metadata mirroring Lycoris, AttendMate, and Canele.
class AppUpdate {
  const AppUpdate({
    required this.version,
    required this.buildNumber,
    required this.changelog,
    this.downloadUrl,
    this.publishedAt,
  });

  factory AppUpdate.fromJson(Map<String, dynamic> json) {
    final rawVersion = (json['version'] as String? ?? '0.0.0')
        .replaceFirst(RegExp(r'^v'), '')
        .trim();
    final buildVal = json['buildNumber'] ?? json['build_number'];
    final parsedBuild = switch (buildVal) {
      int v => v,
      String v => int.tryParse(v) ?? 0,
      _ => 0,
    };

    DateTime? publishedDate;
    if (json['published_at'] != null) {
      publishedDate = DateTime.tryParse(json['published_at'].toString());
    } else if (json['publishedAt'] != null) {
      publishedDate = DateTime.tryParse(json['publishedAt'].toString());
    }

    return AppUpdate(
      version: rawVersion,
      buildNumber: parsedBuild,
      changelog: json['changelog'] as String? ?? json['body'] as String? ?? '',
      downloadUrl:
          json['downloadUrl'] as String? ?? json['download_url'] as String?,
      publishedAt: publishedDate,
    );
  }

  final String version;
  final int buildNumber;
  final String changelog;
  final String? downloadUrl;
  final DateTime? publishedAt;

  String get versionInfo => 'v$version';

  AppUpdate copyWith({
    String? version,
    int? buildNumber,
    String? changelog,
    String? downloadUrl,
    DateTime? publishedAt,
  }) {
    return AppUpdate(
      version: version ?? this.version,
      buildNumber: buildNumber ?? this.buildNumber,
      changelog: changelog ?? this.changelog,
      downloadUrl: downloadUrl ?? this.downloadUrl,
      publishedAt: publishedAt ?? this.publishedAt,
    );
  }

  /// Compares two semantic version strings (`1` if left > right, `-1` if left < right, `0` equal).
  static int compareVersions(String left, String right) {
    List<int> parse(String v) {
      final clean = v.replaceFirst(RegExp(r'^v'), '').trim().split('+').first;
      return clean.split('.').map((part) {
        final digits = RegExp(r'\d+').firstMatch(part)?.group(0);
        return int.tryParse(digits ?? '') ?? 0;
      }).toList();
    }

    final l = parse(left);
    final r = parse(right);
    final maxLen = l.length > r.length ? l.length : r.length;
    while (l.length < maxLen) {
      l.add(0);
    }
    while (r.length < maxLen) {
      r.add(0);
    }

    for (var i = 0; i < maxLen; i++) {
      if (l[i] > r[i]) return 1;
      if (l[i] < r[i]) return -1;
    }
    return 0;
  }

  static bool isVersionGreater(String candidate, String current) =>
      compareVersions(candidate, current) > 0;
}

/// Independent over-the-air language course update descriptor.
class CourseUpdate {
  const CourseUpdate({
    required this.courseId,
    required this.languageName,
    required this.currentVersion,
    required this.remoteVersion,
    required this.changelog,
    required this.changedNodeIds,
    required this.totalNodes,
  });

  final String courseId;
  final String languageName;
  final String currentVersion;
  final String remoteVersion;
  final String changelog;
  final List<String> changedNodeIds;
  final int totalNodes;
}
