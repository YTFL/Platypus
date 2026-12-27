import 'package:hive_flutter/hive_flutter.dart';

/// Isolated Hive storage box manager matching the 3.0.0-hive modular pack model.
class HiveBoxes {
  static const String userProfileBoxName = 'user_profile_box';
  static const String installedCoursesBoxName = 'installed_courses_box';
  static const String lessonAuditLogBoxName = 'lesson_audit_log_box';

  static const String profileDocKey = 'default_profile';

  static Box<dynamic>? _userProfileBox;
  static Box<dynamic>? _installedCoursesBox;
  static Box<dynamic>? _lessonAuditLogBox;
  static final Map<String, Box<dynamic>> _scopedCourseBoxes = {};

  static bool _initialized = false;

  static Box<dynamic> get userProfileBox => _userProfileBox!;
  static Box<dynamic> get installedCoursesBox => _installedCoursesBox!;
  static Box<dynamic> get lessonAuditLogBox => _lessonAuditLogBox!;

  static String courseNodesBoxName(String courseId) =>
      'course_${courseId}_nodes';
  static String courseProgressBoxName(String courseId) =>
      'course_${courseId}_progress';
  static String courseWritingBoxName(String courseId) =>
      'course_${courseId}_writing';

  /// Initializes Hive and opens global + previously installed course boxes.
  static Future<void> init([String? testDirectoryPath]) async {
    if (_initialized) return;
    if (testDirectoryPath != null) {
      Hive.init(testDirectoryPath);
    } else {
      await Hive.initFlutter();
    }

    _userProfileBox = await Hive.openBox<dynamic>(userProfileBoxName);
    _installedCoursesBox = await Hive.openBox<dynamic>(installedCoursesBoxName);
    _lessonAuditLogBox = await Hive.openBox<dynamic>(lessonAuditLogBoxName);

    for (final key in _installedCoursesBox!.keys) {
      if (key is String && key.isNotEmpty) {
        await openCourseBoxes(key);
      }
    }
    _initialized = true;
  }

  /// Opens isolated curriculum & progress boxes for a specific language pack.
  static Future<void> openCourseBoxes(String courseId) async {
    final nodesName = courseNodesBoxName(courseId);
    final progressName = courseProgressBoxName(courseId);
    final writingName = courseWritingBoxName(courseId);

    _scopedCourseBoxes[nodesName] = Hive.isBoxOpen(nodesName)
        ? Hive.box<dynamic>(nodesName)
        : await Hive.openBox<dynamic>(nodesName);
    _scopedCourseBoxes[progressName] = Hive.isBoxOpen(progressName)
        ? Hive.box<dynamic>(progressName)
        : await Hive.openBox<dynamic>(progressName);
    _scopedCourseBoxes[writingName] = Hive.isBoxOpen(writingName)
        ? Hive.box<dynamic>(writingName)
        : await Hive.openBox<dynamic>(writingName);
  }

  static Box<dynamic> courseNodesBox(String courseId) {
    final name = courseNodesBoxName(courseId);
    return _scopedCourseBoxes[name] ?? Hive.box<dynamic>(name);
  }

  static Box<dynamic> courseProgressBox(String courseId) {
    final name = courseProgressBoxName(courseId);
    return _scopedCourseBoxes[name] ?? Hive.box<dynamic>(name);
  }

  static Box<dynamic> courseWritingBox(String courseId) {
    final name = courseWritingBoxName(courseId);
    return _scopedCourseBoxes[name] ?? Hive.box<dynamic>(name);
  }

  /// Deletes isolated curriculum and/or progress boxes for an uninstalled course.
  static Future<void> deleteCourseBoxes(
    String courseId, {
    bool deleteProgress = true,
  }) async {
    final nodesName = courseNodesBoxName(courseId);
    _scopedCourseBoxes.remove(nodesName);
    if (Hive.isBoxOpen(nodesName)) {
      await Hive.box<dynamic>(nodesName).close();
    }
    await Hive.deleteBoxFromDisk(nodesName);

    if (deleteProgress) {
      final progressName = courseProgressBoxName(courseId);
      _scopedCourseBoxes.remove(progressName);
      if (Hive.isBoxOpen(progressName)) {
        await Hive.box<dynamic>(progressName).close();
      }
      await Hive.deleteBoxFromDisk(progressName);

      final writingName = courseWritingBoxName(courseId);
      _scopedCourseBoxes.remove(writingName);
      if (Hive.isBoxOpen(writingName)) {
        await Hive.box<dynamic>(writingName).close();
      }
      await Hive.deleteBoxFromDisk(writingName);
    }
  }

  /// Wipes all global and per-course boxes for a clean reset or test teardown.
  static Future<void> clearAllData() async {
    final courseIds =
        _installedCoursesBox?.keys.whereType<String>().toList() ?? [];
    for (final id in courseIds) {
      await deleteCourseBoxes(id, deleteProgress: true);
    }
    await _userProfileBox?.clear();
    await _installedCoursesBox?.clear();
    await _lessonAuditLogBox?.clear();
  }

  static Future<void> resetForTesting() async {
    await Hive.close();
    _userProfileBox = null;
    _installedCoursesBox = null;
    _lessonAuditLogBox = null;
    _scopedCourseBoxes.clear();
    _initialized = false;
  }
}
