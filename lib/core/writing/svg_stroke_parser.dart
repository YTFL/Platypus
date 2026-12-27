import 'dart:typed_data';
import 'dart:ui';

/// Pure-Dart parser converting SVG path `d` strings (M/L/H/V/C/S/Q/Z) into Flutter [Path]s.
abstract final class SvgStrokeParser {
  static final RegExp _tokenRegex = RegExp(
    r'([MmLlHhVvCcSsQqTtZz])|([+-]?(?:\d+\.?\d*|\.\d+)(?:[eE][+-]?\d+)?)',
  );

  /// Parses an SVG path string in `0..viewBox` coordinates (KanjiVG defaults to 109).
  static Path parseNormalizedPath(String d) {
    final path = Path();
    if (d.trim().isEmpty) return path;

    final tokens = <String>[
      for (final m in _tokenRegex.allMatches(d)) m.group(0)!,
    ];
    if (tokens.isEmpty) return path;

    var i = 0;
    var cmd = '';
    var cx = 0.0;
    var cy = 0.0;
    var sx = 0.0;
    var sy = 0.0;
    var lastCtrlX = 0.0;
    var lastCtrlY = 0.0;
    var lastCmd = '';

    bool hasNumber() => i < tokens.length && double.tryParse(tokens[i]) != null;
    double nextNum() => double.parse(tokens[i++]);

    while (i < tokens.length) {
      if (double.tryParse(tokens[i]) == null) {
        cmd = tokens[i++];
      } else if (cmd.isEmpty) {
        break;
      }

      switch (cmd) {
        case 'M':
        case 'm':
          final rel = cmd == 'm';
          var first = true;
          while (hasNumber()) {
            var x = nextNum();
            var y = hasNumber() ? nextNum() : 0.0;
            if (rel && !(first && lastCmd.isEmpty)) {
              x += cx;
              y += cy;
            } else if (rel) {
              x += cx;
              y += cy;
            }
            if (first) {
              path.moveTo(x, y);
              sx = x;
              sy = y;
              first = false;
            } else {
              path.lineTo(x, y);
            }
            cx = x;
            cy = y;
            lastCmd = cmd;
            lastCtrlX = cx;
            lastCtrlY = cy;
          }
          cmd = rel ? 'l' : 'L';
        case 'L':
        case 'l':
          final rel = cmd == 'l';
          while (hasNumber()) {
            var x = nextNum();
            var y = hasNumber() ? nextNum() : 0.0;
            if (rel) {
              x += cx;
              y += cy;
            }
            path.lineTo(x, y);
            cx = x;
            cy = y;
            lastCmd = cmd;
            lastCtrlX = cx;
            lastCtrlY = cy;
          }
        case 'H':
        case 'h':
          final rel = cmd == 'h';
          while (hasNumber()) {
            var x = nextNum();
            if (rel) x += cx;
            path.lineTo(x, cy);
            cx = x;
            lastCmd = cmd;
            lastCtrlX = cx;
            lastCtrlY = cy;
          }
        case 'V':
        case 'v':
          final rel = cmd == 'v';
          while (hasNumber()) {
            var y = nextNum();
            if (rel) y += cy;
            path.lineTo(cx, y);
            cy = y;
            lastCmd = cmd;
            lastCtrlX = cx;
            lastCtrlY = cy;
          }
        case 'C':
        case 'c':
          final rel = cmd == 'c';
          while (hasNumber()) {
            var x1 = nextNum();
            var y1 = hasNumber() ? nextNum() : 0.0;
            var x2 = hasNumber() ? nextNum() : 0.0;
            var y2 = hasNumber() ? nextNum() : 0.0;
            var x = hasNumber() ? nextNum() : 0.0;
            var y = hasNumber() ? nextNum() : 0.0;
            if (rel) {
              x1 += cx;
              y1 += cy;
              x2 += cx;
              y2 += cy;
              x += cx;
              y += cy;
            }
            path.cubicTo(x1, y1, x2, y2, x, y);
            lastCtrlX = x2;
            lastCtrlY = y2;
            cx = x;
            cy = y;
            lastCmd = cmd;
          }
        case 'S':
        case 's':
          final rel = cmd == 's';
          while (hasNumber()) {
            final isCubic = lastCmd == 'C' ||
                lastCmd == 'c' ||
                lastCmd == 'S' ||
                lastCmd == 's';
            final x1 = isCubic ? (2 * cx - lastCtrlX) : cx;
            final y1 = isCubic ? (2 * cy - lastCtrlY) : cy;
            var x2 = nextNum();
            var y2 = hasNumber() ? nextNum() : 0.0;
            var x = hasNumber() ? nextNum() : 0.0;
            var y = hasNumber() ? nextNum() : 0.0;
            if (rel) {
              x2 += cx;
              y2 += cy;
              x += cx;
              y += cy;
            }
            path.cubicTo(x1, y1, x2, y2, x, y);
            lastCtrlX = x2;
            lastCtrlY = y2;
            cx = x;
            cy = y;
            lastCmd = cmd;
          }
        case 'Q':
        case 'q':
          final rel = cmd == 'q';
          while (hasNumber()) {
            var x1 = nextNum();
            var y1 = hasNumber() ? nextNum() : 0.0;
            var x = hasNumber() ? nextNum() : 0.0;
            var y = hasNumber() ? nextNum() : 0.0;
            if (rel) {
              x1 += cx;
              y1 += cy;
              x += cx;
              y += cy;
            }
            path.quadraticBezierTo(x1, y1, x, y);
            lastCtrlX = x1;
            lastCtrlY = y1;
            cx = x;
            cy = y;
            lastCmd = cmd;
          }
        case 'T':
        case 't':
          final rel = cmd == 't';
          while (hasNumber()) {
            final isQuad = lastCmd == 'Q' ||
                lastCmd == 'q' ||
                lastCmd == 'T' ||
                lastCmd == 't';
            final x1 = isQuad ? (2 * cx - lastCtrlX) : cx;
            final y1 = isQuad ? (2 * cy - lastCtrlY) : cy;
            var x = nextNum();
            var y = hasNumber() ? nextNum() : 0.0;
            if (rel) {
              x += cx;
              y += cy;
            }
            path.quadraticBezierTo(x1, y1, x, y);
            lastCtrlX = x1;
            lastCtrlY = y1;
            cx = x;
            cy = y;
            lastCmd = cmd;
          }
        case 'Z':
        case 'z':
          path.close();
          cx = sx;
          cy = sy;
          lastCmd = cmd;
          lastCtrlX = cx;
          lastCtrlY = cy;
        default:
          i++;
      }
    }

    return path;
  }

  /// Scales a normalized `0..viewBox` [Path] onto [canvasSize].
  static Path parseScaledPath(
    String d, {
    required Size canvasSize,
    double viewBox = 109.0,
  }) {
    final normalized = parseNormalizedPath(d);
    final sx = canvasSize.width / viewBox;
    final sy = canvasSize.height / viewBox;
    final matrix = <double>[
      sx, 0, 0, 0,
      0, sy, 0, 0,
      0, 0, 1, 0,
      0, 0, 0, 1,
    ];
    return normalized.transform(
      Float64List.fromList(matrix),
    );
  }

  /// Extracts the starting point of an SVG stroke in normalized `0..viewBox` coordinates.
  static Offset? extractStartPoint(String d) {
    final path = parseNormalizedPath(d);
    for (final metric in path.computeMetrics()) {
      final tangent = metric.getTangentForOffset(0);
      if (tangent != null) return tangent.position;
    }
    return null;
  }
}
