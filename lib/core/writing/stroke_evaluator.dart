import 'dart:math' as math;
import 'dart:ui';

import 'svg_stroke_parser.dart';

class StrokeEvaluationResult {
  const StrokeEvaluationResult({
    required this.accepted,
    required this.accuracy,
    this.feedback,
  });

  final bool accepted;
  final double accuracy;
  final String? feedback;
}

/// Validates finger/stylus stroke order, direction, and shape against SVG stroke data.
abstract final class StrokeEvaluator {
  static const int _sampleCount = 32;

  /// Evaluates [userPointsCanvas] (in canvas coordinates) against [referenceSvgPath] (`0..viewBox`).
  static StrokeEvaluationResult evaluate({
    required List<Offset> userPointsCanvas,
    required String referenceSvgPath,
    required Size canvasSize,
    double viewBox = 109.0,
    bool strictRecall = false,
  }) {
    if (userPointsCanvas.length < 2 || canvasSize.width <= 0 || canvasSize.height <= 0) {
      return const StrokeEvaluationResult(
        accepted: false,
        accuracy: 0.0,
        feedback: 'Draw the full stroke smoothly.',
      );
    }

    final sx = viewBox / canvasSize.width;
    final sy = viewBox / canvasSize.height;
    final userNorm = [
      for (final p in userPointsCanvas) Offset(p.dx * sx, p.dy * sy),
    ];

    final userResampled = _resamplePolyline(userNorm, _sampleCount);
    final userLen = _polylineLength(userNorm);
    if (userLen < 6.0 || userResampled.isEmpty) {
      return const StrokeEvaluationResult(
        accepted: false,
        accuracy: 0.0,
        feedback: 'Stroke too short — draw across the guide.',
      );
    }

    final refPath = SvgStrokeParser.parseNormalizedPath(referenceSvgPath);
    final refResampled = _samplePath(refPath, _sampleCount);
    if (refResampled.isEmpty) {
      return const StrokeEvaluationResult(accepted: true, accuracy: 1.0);
    }

    final refLen = _polylineLength(refResampled);
    final startTolerance = strictRecall ? 30.0 : 26.0;
    final endTolerance = strictRecall ? 32.0 : 28.0;
    final meanTolerance = strictRecall ? 22.0 : 19.0;
    final maxTolerance = strictRecall ? 38.0 : 34.0;

    final startDist = (userResampled.first - refResampled.first).distance;
    final endDist = (userResampled.last - refResampled.last).distance;

    // Detect reversed stroke direction cleanly.
    final revStartDist = (userResampled.first - refResampled.last).distance;
    final revEndDist = (userResampled.last - refResampled.first).distance;
    if (revStartDist + revEndDist + 10.0 < startDist + endDist) {
      return const StrokeEvaluationResult(
        accepted: false,
        accuracy: 0.0,
        feedback: 'Follow the stroke direction from the numbered dot.',
      );
    }

    if (startDist > startTolerance || endDist > endTolerance) {
      return const StrokeEvaluationResult(
        accepted: false,
        accuracy: 0.0,
        feedback: 'Check stroke order and starting position.',
      );
    }

    // Reject drastically shorter or longer scribbles.
    if (refLen > 12.0 && (userLen < refLen * 0.42 || userLen > refLen * 2.15)) {
      return const StrokeEvaluationResult(
        accepted: false,
        accuracy: 0.0,
        feedback: 'Match the length of the guide stroke.',
      );
    }

    var sumDist = 0.0;
    var maxDist = 0.0;
    for (var i = 0; i < _sampleCount; i++) {
      final d = (userResampled[i] - refResampled[i]).distance;
      sumDist += d;
      if (d > maxDist) maxDist = d;
    }
    final meanDist = sumDist / _sampleCount;

    if (meanDist > meanTolerance || maxDist > maxTolerance) {
      return const StrokeEvaluationResult(
        accepted: false,
        accuracy: 0.0,
        feedback: 'Trace closer to the stroke shape.',
      );
    }

    final accuracy = (1.0 - (meanDist / (meanTolerance * 1.4))).clamp(0.4, 1.0);
    return StrokeEvaluationResult(accepted: true, accuracy: accuracy);
  }

  static List<Offset> _samplePath(Path path, int count) {
    final metrics = path.computeMetrics().toList(growable: false);
    if (metrics.isEmpty) return const [];
    final total = metrics.fold<double>(0.0, (acc, m) => acc + m.length);
    if (total <= 0) return const [];

    final samples = <Offset>[];
    for (var i = 0; i < count; i++) {
      final target = (count == 1) ? 0.0 : (total * i / (count - 1));
      var remaining = target;
      Offset? found;
      for (final m in metrics) {
        if (remaining <= m.length || identical(m, metrics.last)) {
          final clamped = remaining.clamp(0.0, m.length);
          found = m.getTangentForOffset(clamped)?.position;
          break;
        }
        remaining -= m.length;
      }
      if (found != null) samples.add(found);
    }
    return samples;
  }

  static List<Offset> _resamplePolyline(List<Offset> points, int count) {
    if (points.isEmpty) return const [];
    final total = _polylineLength(points);
    if (total <= 0) return List<Offset>.filled(count, points.first);

    final out = <Offset>[points.first];
    final step = total / math.max(1, count - 1);
    var accum = 0.0;
    var prev = points.first;

    for (var i = 1; i < points.length; i++) {
      var curr = points[i];
      var segLen = (curr - prev).distance;
      while (accum + segLen >= step && out.length < count) {
        final t = segLen == 0 ? 0.0 : (step - accum) / segLen;
        final interpolated = Offset(
          prev.dx + t * (curr.dx - prev.dx),
          prev.dy + t * (curr.dy - prev.dy),
        );
        out.add(interpolated);
        prev = interpolated;
        segLen = (curr - prev).distance;
        accum = 0.0;
      }
      accum += segLen;
      prev = curr;
    }

    while (out.length < count) {
      out.add(points.last);
    }
    return out;
  }

  static double _polylineLength(List<Offset> points) {
    var total = 0.0;
    for (var i = 1; i < points.length; i++) {
      total += (points[i] - points[i - 1]).distance;
    }
    return total;
  }
}
