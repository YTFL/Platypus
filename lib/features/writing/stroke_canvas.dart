import 'dart:async';

import 'package:flutter/material.dart';

import '../../core/theme/platypus_theme.dart';
import '../../core/writing/stroke_evaluator.dart';
import '../../core/writing/svg_stroke_parser.dart';
import '../../models/writing_stroke.dart';

/// Language-agnostic interactive Genkouyoushi writing canvas with stroke grading & replay.
class StrokeCanvas extends StatefulWidget {
  const StrokeCanvas({
    super.key,
    required this.character,
    required this.completedStrokes,
    required this.showGuide,
    required this.strictRecall,
    required this.onStrokeAccepted,
    required this.onStrokeRejected,
    this.viewBox = 109.0,
    this.replayProgress,
  });

  final WritingCharacter character;
  final int completedStrokes;
  final bool showGuide;
  final bool strictRecall;
  final double viewBox;
  final double? replayProgress;
  final void Function(int strokeIndex, double accuracy) onStrokeAccepted;
  final void Function(String feedback) onStrokeRejected;

  @override
  State<StrokeCanvas> createState() => _StrokeCanvasState();
}

class _StrokeCanvasState extends State<StrokeCanvas> {
  List<Offset> _activePoints = const [];
  List<Offset> _rejectedPoints = const [];
  Timer? _rejectTimer;
  Size _canvasSize = Size.zero;

  bool get _isComplete =>
      widget.completedStrokes >= widget.character.strokeCount;
  bool get _isReplaying => widget.replayProgress != null;

  @override
  void didUpdateWidget(covariant StrokeCanvas oldWidget) {
    super.didUpdateWidget(oldWidget);
    if (oldWidget.character.char != widget.character.char ||
        widget.completedStrokes == 0 && oldWidget.completedStrokes > 0) {
      _activePoints = const [];
      _rejectedPoints = const [];
    }
  }

  @override
  void dispose() {
    _rejectTimer?.cancel();
    super.dispose();
  }

  void _onPanStart(DragStartDetails details) {
    if (_isComplete || _isReplaying) return;
    _rejectTimer?.cancel();
    setState(() {
      _rejectedPoints = const [];
      _activePoints = [details.localPosition];
    });
  }

  void _onPanUpdate(DragUpdateDetails details) {
    if (_isComplete || _isReplaying || _activePoints.isEmpty) return;
    final pos = details.localPosition;
    // Clamp inside the canvas bounds cleanly.
    final clamped = Offset(
      pos.dx.clamp(0.0, _canvasSize.width),
      pos.dy.clamp(0.0, _canvasSize.height),
    );
    setState(() {
      _activePoints = [..._activePoints, clamped];
    });
  }

  void _onPanEnd(DragEndDetails details) {
    if (_isComplete || _isReplaying || _activePoints.isEmpty) return;
    final drawn = _activePoints;
    setState(() => _activePoints = const []);

    if (widget.completedStrokes >= widget.character.strokes.length) return;
    final expectedPath = widget.character.strokes[widget.completedStrokes];
    final eval = StrokeEvaluator.evaluate(
      userPointsCanvas: drawn,
      referenceSvgPath: expectedPath,
      canvasSize: _canvasSize,
      viewBox: widget.viewBox,
      strictRecall: widget.strictRecall,
    );

    if (eval.accepted) {
      widget.onStrokeAccepted(widget.completedStrokes, eval.accuracy);
    } else {
      setState(() => _rejectedPoints = drawn);
      _rejectTimer?.cancel();
      _rejectTimer = Timer(const Duration(milliseconds: 450), () {
        if (mounted) setState(() => _rejectedPoints = const []);
      });
      widget.onStrokeRejected(
        eval.feedback ?? 'Check stroke order and direction.',
      );
    }
  }

  @override
  Widget build(BuildContext context) {
    return AspectRatio(
      aspectRatio: 1,
      child: LayoutBuilder(
        builder: (context, constraints) {
          _canvasSize = Size(constraints.maxWidth, constraints.maxHeight);
          return Container(
            decoration: BoxDecoration(
              color: PlatypusTheme.surfaceInset,
              borderRadius: BorderRadius.circular(20),
              border: Border.all(
                color: _isComplete
                    ? PlatypusTheme.brandTeal
                    : PlatypusTheme.borderCrisp,
                width: 2,
              ),
              boxShadow: PlatypusTheme.floatingShadow,
            ),
            child: ClipRRect(
              borderRadius: BorderRadius.circular(18),
              child: GestureDetector(
                behavior: HitTestBehavior.opaque,
                onPanStart: _onPanStart,
                onPanUpdate: _onPanUpdate,
                onPanEnd: _onPanEnd,
                child: CustomPaint(
                  size: _canvasSize,
                  painter: _StrokeCanvasPainter(
                    character: widget.character,
                    viewBox: widget.viewBox,
                    completedStrokes: widget.completedStrokes,
                    showGuide: widget.showGuide,
                    activePoints: _activePoints,
                    rejectedPoints: _rejectedPoints,
                    replayProgress: widget.replayProgress,
                  ),
                ),
              ),
            ),
          );
        },
      ),
    );
  }
}

class _StrokeCanvasPainter extends CustomPainter {
  _StrokeCanvasPainter({
    required this.character,
    required this.viewBox,
    required this.completedStrokes,
    required this.showGuide,
    required this.activePoints,
    required this.rejectedPoints,
    required this.replayProgress,
  });

  final WritingCharacter character;
  final double viewBox;
  final int completedStrokes;
  final bool showGuide;
  final List<Offset> activePoints;
  final List<Offset> rejectedPoints;
  final double? replayProgress;

  @override
  void paint(Canvas canvas, Size size) {
    _drawGenkouyoushiGrid(canvas, size);

    final strokeWidth = (size.width * 0.052).clamp(6.0, 18.0);
    final strokes = character.strokes;

    if (replayProgress != null) {
      _drawReplay(canvas, size, strokes, strokeWidth, replayProgress!);
      return;
    }

    // 1. Ghost outline + active next stroke guide
    if (showGuide) {
      for (var i = 0; i < strokes.length; i++) {
        if (i < completedStrokes) continue;
        final path = SvgStrokeParser.parseScaledPath(
          strokes[i],
          canvasSize: size,
          viewBox: viewBox,
        );
        final isNext = i == completedStrokes;
        final paint = Paint()
          ..style = PaintingStyle.stroke
          ..strokeWidth = strokeWidth
          ..strokeCap = StrokeCap.round
          ..strokeJoin = StrokeJoin.round
          ..color = isNext
              ? PlatypusTheme.brandTeal.withValues(alpha: 0.38)
              : PlatypusTheme.textMuted.withValues(alpha: 0.22);
        canvas.drawPath(path, paint);
      }
    }

    // 2. Completed canonical strokes
    final completedPaint = Paint()
      ..style = PaintingStyle.stroke
      ..strokeWidth = strokeWidth
      ..strokeCap = StrokeCap.round
      ..strokeJoin = StrokeJoin.round
      ..color = PlatypusTheme.textPrimary;

    for (var i = 0; i < completedStrokes && i < strokes.length; i++) {
      final path = SvgStrokeParser.parseScaledPath(
        strokes[i],
        canvasSize: size,
        viewBox: viewBox,
      );
      canvas.drawPath(path, completedPaint);
    }

    // 3. Numbered terracotta badge at the start of the active stroke
    if (showGuide && completedStrokes < strokes.length) {
      final normStart =
          SvgStrokeParser.extractStartPoint(strokes[completedStrokes]);
      if (normStart != null) {
        final center = Offset(
          normStart.dx * size.width / viewBox,
          normStart.dy * size.height / viewBox,
        );
        _drawStartBadge(canvas, center, completedStrokes + 1);
      }
    }

    // 4. Rejected stroke flash
    if (rejectedPoints.length >= 2) {
      _drawPolyline(
        canvas,
        rejectedPoints,
        Paint()
          ..style = PaintingStyle.stroke
          ..strokeWidth = strokeWidth * 0.9
          ..strokeCap = StrokeCap.round
          ..strokeJoin = StrokeJoin.round
          ..color = PlatypusTheme.errorBrick.withValues(alpha: 0.85),
      );
    }

    // 5. Live user ink stroke
    if (activePoints.length >= 2) {
      _drawPolyline(
        canvas,
        activePoints,
        Paint()
          ..style = PaintingStyle.stroke
          ..strokeWidth = strokeWidth
          ..strokeCap = StrokeCap.round
          ..strokeJoin = StrokeJoin.round
          ..color = PlatypusTheme.brandTeal,
      );
    }
  }

  void _drawReplay(
    Canvas canvas,
    Size size,
    List<String> strokes,
    double strokeWidth,
    double progress,
  ) {
    // Faint full reference beneath animated stroke replay
    final ghostPaint = Paint()
      ..style = PaintingStyle.stroke
      ..strokeWidth = strokeWidth
      ..strokeCap = StrokeCap.round
      ..strokeJoin = StrokeJoin.round
      ..color = PlatypusTheme.textMuted.withValues(alpha: 0.18);
    for (final d in strokes) {
      canvas.drawPath(
        SvgStrokeParser.parseScaledPath(d, canvasSize: size, viewBox: viewBox),
        ghostPaint,
      );
    }

    final donePaint = Paint()
      ..style = PaintingStyle.stroke
      ..strokeWidth = strokeWidth
      ..strokeCap = StrokeCap.round
      ..strokeJoin = StrokeJoin.round
      ..color = PlatypusTheme.textPrimary;

    final activePaint = Paint()
      ..style = PaintingStyle.stroke
      ..strokeWidth = strokeWidth
      ..strokeCap = StrokeCap.round
      ..strokeJoin = StrokeJoin.round
      ..color = PlatypusTheme.brandTeal;

    final wholeIndex = progress.floor();
    final frac = (progress - wholeIndex).clamp(0.0, 1.0);

    for (var i = 0; i < strokes.length; i++) {
      final fullPath = SvgStrokeParser.parseScaledPath(
        strokes[i],
        canvasSize: size,
        viewBox: viewBox,
      );
      if (i < wholeIndex) {
        canvas.drawPath(fullPath, donePaint);
      } else if (i == wholeIndex) {
        final metrics = fullPath.computeMetrics().toList(growable: false);
        final totalLen = metrics.fold<double>(0.0, (a, m) => a + m.length);
        var remaining = totalLen * frac;
        Offset? nib;
        for (final m in metrics) {
          if (remaining <= 0) break;
          final take = remaining.clamp(0.0, m.length);
          canvas.drawPath(m.extractPath(0, take), activePaint);
          nib = m.getTangentForOffset(take)?.position;
          remaining -= m.length;
        }
        if (nib != null) {
          canvas.drawCircle(
            nib,
            strokeWidth * 0.42,
            Paint()..color = PlatypusTheme.textPrimary,
          );
        }
        break;
      }
    }
  }

  void _drawGenkouyoushiGrid(Canvas canvas, Size size) {
    final gridPaint = Paint()
      ..style = PaintingStyle.stroke
      ..strokeWidth = 1.0
      ..color = PlatypusTheme.borderCrisp.withValues(alpha: 0.55);

    final halfW = size.width / 2;
    final halfH = size.height / 2;
    _drawDashedLine(canvas, Offset(halfW, 0), Offset(halfW, size.height), gridPaint);
    _drawDashedLine(canvas, Offset(0, halfH), Offset(size.width, halfH), gridPaint);

    // Inner safe-zone guide frame (matching standard KanjiVG margin)
    final pad = size.width * 0.12;
    final inner = Rect.fromLTRB(pad, pad, size.width - pad, size.height - pad);
    canvas.drawRect(
      inner,
      Paint()
        ..style = PaintingStyle.stroke
        ..strokeWidth = 0.8
        ..color = PlatypusTheme.borderCrisp.withValues(alpha: 0.3),
    );
  }

  void _drawDashedLine(Canvas canvas, Offset start, Offset end, Paint paint) {
    const dash = 6.0;
    const gap = 5.0;
    final delta = end - start;
    final len = delta.distance;
    if (len == 0) return;
    final dir = delta / len;
    var dist = 0.0;
    while (dist < len) {
      final p1 = start + dir * dist;
      final p2 = start + dir * (dist + dash).clamp(0.0, len);
      canvas.drawLine(p1, p2, paint);
      dist += dash + gap;
    }
  }

  void _drawStartBadge(Canvas canvas, Offset center, int number) {
    final bg = Paint()..color = PlatypusTheme.brandTeal;
    final ring = Paint()
      ..style = PaintingStyle.stroke
      ..strokeWidth = 1.5
      ..color = PlatypusTheme.textPrimary;
    canvas.drawCircle(center, 11, bg);
    canvas.drawCircle(center, 11, ring);

    final tp = TextPainter(
      text: TextSpan(
        text: '$number',
        style: const TextStyle(
          fontFamily: 'monospace',
          fontSize: 11,
          fontWeight: FontWeight.w800,
          color: PlatypusTheme.textPrimary,
        ),
      ),
      textDirection: TextDirection.ltr,
    )..layout();
    tp.paint(canvas, center - Offset(tp.width / 2, tp.height / 2));
  }

  void _drawPolyline(Canvas canvas, List<Offset> points, Paint paint) {
    final path = Path()..moveTo(points.first.dx, points.first.dy);
    for (var i = 1; i < points.length; i++) {
      final prev = points[i - 1];
      final curr = points[i];
      final mid = Offset((prev.dx + curr.dx) / 2, (prev.dy + curr.dy) / 2);
      path.quadraticBezierTo(prev.dx, prev.dy, mid.dx, mid.dy);
    }
    path.lineTo(points.last.dx, points.last.dy);
    canvas.drawPath(path, paint);
  }

  @override
  bool shouldRepaint(covariant _StrokeCanvasPainter oldDelegate) {
    return oldDelegate.character.char != character.char ||
        oldDelegate.completedStrokes != completedStrokes ||
        oldDelegate.showGuide != showGuide ||
        oldDelegate.activePoints != activePoints ||
        oldDelegate.rejectedPoints != rejectedPoints ||
        oldDelegate.replayProgress != replayProgress;
  }
}
