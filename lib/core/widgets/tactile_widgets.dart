import 'package:flutter/material.dart';

import '../../models/course_node.dart';
import '../languages/language_adapter.dart';
import '../theme/platypus_theme.dart';

/// Detached floating island card with 1px structural border and soft neutral shadow.
class TactileCard extends StatelessWidget {
  const TactileCard({
    super.key,
    required this.child,
    this.padding = const EdgeInsets.all(16),
    this.margin = EdgeInsets.zero,
    this.color = PlatypusTheme.surfaceCard,
    this.borderColor = PlatypusTheme.borderCrisp,
    this.bevelColor,
    this.radius = 18,
    this.onTap,
  });

  final Widget child;
  final EdgeInsetsGeometry padding;
  final EdgeInsetsGeometry margin;
  final Color color;
  final Color borderColor;
  final Color? bevelColor;
  final double radius;
  final VoidCallback? onTap;

  @override
  Widget build(BuildContext context) {
    final outerBox = Container(
      margin: margin,
      decoration: BoxDecoration(
        color: bevelColor ?? PlatypusTheme.bevelDark,
        borderRadius: BorderRadius.circular(radius),
        boxShadow: PlatypusTheme.floatingShadow,
      ),
      padding: EdgeInsets.only(bottom: bevelColor != null ? 3 : 2),
      child: Container(
        decoration: BoxDecoration(
          color: color,
          borderRadius: BorderRadius.circular(radius),
          border: Border.all(color: borderColor, width: 1.2),
        ),
        child: ClipRRect(
          borderRadius: BorderRadius.circular(radius - 1),
          child: Material(
            color: Colors.transparent,
            child: onTap == null
                ? Padding(padding: padding, child: child)
                : InkWell(
                    onTap: onTap,
                    child: Padding(padding: padding, child: child),
                  ),
          ),
        ),
      ),
    );
    return outerBox;
  }
}

/// 2008-style chunky physical bevel button that depresses on tap without glow.
class TactileButton extends StatefulWidget {
  const TactileButton({
    super.key,
    required this.label,
    required this.onPressed,
    this.icon,
    this.backgroundColor = PlatypusTheme.brandTeal,
    this.bevelColor = PlatypusTheme.brandTealBevel,
    this.borderColor = PlatypusTheme.borderHighlight,
    this.foregroundColor = PlatypusTheme.textPrimary,
    this.height = 48,
    this.radius = 14,
    this.expanded = true,
  });

  final String label;
  final VoidCallback? onPressed;
  final IconData? icon;
  final Color backgroundColor;
  final Color bevelColor;
  final Color borderColor;
  final Color foregroundColor;
  final double height;
  final double radius;
  final bool expanded;

  @override
  State<TactileButton> createState() => _TactileButtonState();
}

class _TactileButtonState extends State<TactileButton> {
  bool _pressed = false;

  @override
  Widget build(BuildContext context) {
    final enabled = widget.onPressed != null;
    final bg = enabled ? widget.backgroundColor : PlatypusTheme.surfaceElevated;
    final bevel = enabled ? widget.bevelColor : PlatypusTheme.bevelDark;
    final fg = enabled ? widget.foregroundColor : PlatypusTheme.textMuted;
    final lip = _pressed && enabled ? 1.0 : 4.0;
    final topPad = _pressed && enabled ? 3.0 : 0.0;

    final content = AnimatedContainer(
      duration: const Duration(milliseconds: 80),
      curve: Curves.easeOut,
      height: widget.height + 4,
      padding: EdgeInsets.only(top: topPad),
      child: Container(
        decoration: BoxDecoration(
          color: bevel,
          borderRadius: BorderRadius.circular(widget.radius),
        ),
        padding: EdgeInsets.only(bottom: lip),
        child: Container(
          decoration: BoxDecoration(
            color: bg,
            borderRadius: BorderRadius.circular(widget.radius),
            border: Border.all(
              color: enabled
                  ? widget.borderColor.withValues(alpha: 0.45)
                  : PlatypusTheme.borderCrisp,
              width: 1,
            ),
          ),
          padding: const EdgeInsets.symmetric(horizontal: 18),
          child: Row(
            mainAxisSize:
                widget.expanded ? MainAxisSize.max : MainAxisSize.min,
            mainAxisAlignment: MainAxisAlignment.center,
            children: [
              if (widget.icon != null) ...[
                Icon(widget.icon, size: 18, color: fg),
                const SizedBox(width: 8),
              ],
              Flexible(
                child: Text(
                  widget.label,
                  maxLines: 1,
                  overflow: TextOverflow.ellipsis,
                  style: TextStyle(
                    color: fg,
                    fontWeight: FontWeight.w700,
                    fontSize: 14,
                    letterSpacing: 0.2,
                  ),
                ),
              ),
            ],
          ),
        ),
      ),
    );

    return GestureDetector(
      onTapDown: enabled ? (_) => setState(() => _pressed = true) : null,
      onTapUp: enabled
          ? (_) {
              setState(() => _pressed = false);
              widget.onPressed?.call();
            }
          : null,
      onTapCancel: enabled ? () => setState(() => _pressed = false) : null,
      child: Semantics(
        button: true,
        enabled: enabled,
        label: widget.label,
        child: content,
      ),
    );
  }
}

/// Centered floating pill navigation bar for the 3-tab shell (Floating UI).
class FloatingCapsuleNav extends StatelessWidget {
  const FloatingCapsuleNav({
    super.key,
    required this.currentIndex,
    required this.onSelected,
    this.showSettingsBadge = false,
  });

  final int currentIndex;
  final ValueChanged<int> onSelected;
  final bool showSettingsBadge;

  @override
  Widget build(BuildContext context) {
    return Container(
      margin: const EdgeInsets.only(bottom: 18, left: 16, right: 16),
      padding: const EdgeInsets.all(6),
      decoration: BoxDecoration(
        color: PlatypusTheme.surfaceElevated,
        borderRadius: BorderRadius.circular(999),
        border: Border.all(color: PlatypusTheme.borderCrisp, width: 1.2),
        boxShadow: PlatypusTheme.floatingShadow,
      ),
      child: Row(
        mainAxisSize: MainAxisSize.min,
        children: [
          _NavCapsuleItem(
            icon: Icons.explore_rounded,
            label: 'Language',
            selected: currentIndex == 0,
            onTap: () => onSelected(0),
          ),
          const SizedBox(width: 4),
          _NavCapsuleItem(
            icon: Icons.person_rounded,
            label: 'Profile',
            selected: currentIndex == 1,
            onTap: () => onSelected(1),
          ),
          const SizedBox(width: 4),
          _NavCapsuleItem(
            icon: Icons.settings_rounded,
            label: 'Settings',
            selected: currentIndex == 2,
            showDot: showSettingsBadge,
            onTap: () => onSelected(2),
          ),
        ],
      ),
    );
  }
}

class _NavCapsuleItem extends StatelessWidget {
  const _NavCapsuleItem({
    required this.icon,
    required this.label,
    required this.selected,
    required this.onTap,
    this.showDot = false,
  });

  final IconData icon;
  final String label;
  final bool selected;
  final VoidCallback onTap;
  final bool showDot;

  @override
  Widget build(BuildContext context) {
    return GestureDetector(
      onTap: onTap,
      behavior: HitTestBehavior.opaque,
      child: AnimatedContainer(
        duration: const Duration(milliseconds: 160),
        curve: Curves.easeOut,
        padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 10),
        decoration: BoxDecoration(
          color: selected ? PlatypusTheme.brandTealSoft : Colors.transparent,
          borderRadius: BorderRadius.circular(999),
          border: Border.all(
            color: selected
                ? PlatypusTheme.brandTeal.withValues(alpha: 0.7)
                : Colors.transparent,
          ),
        ),
        child: Row(
          mainAxisSize: MainAxisSize.min,
          children: [
            Stack(
              clipBehavior: Clip.none,
              children: [
                Icon(
                  icon,
                  size: 20,
                  color: selected
                      ? PlatypusTheme.textPrimary
                      : PlatypusTheme.textSecondary,
                ),
                if (showDot)
                  Positioned(
                    right: -3,
                    top: -2,
                    child: Container(
                      width: 8,
                      height: 8,
                      decoration: const BoxDecoration(
                        color: PlatypusTheme.xpMustard,
                        shape: BoxShape.circle,
                      ),
                    ),
                  ),
              ],
            ),
            const SizedBox(width: 8),
            Text(
              label,
              style: TextStyle(
                color: selected
                    ? PlatypusTheme.textPrimary
                    : PlatypusTheme.textSecondary,
                fontWeight: selected ? FontWeight.w700 : FontWeight.w600,
                fontSize: 13,
              ),
            ),
          ],
        ),
      ),
    );
  }
}

/// Crisp 2008 typographic language stamp avoiding Unicode flag emojis.
class LanguageEmblemStamp extends StatelessWidget {
  const LanguageEmblemStamp({
    super.key,
    required this.scriptGlyph,
    required this.code,
    required this.accentColor,
    this.size = 44,
    this.isAvailable = true,
  });

  final String scriptGlyph;
  final String code;
  final Color accentColor;
  final double size;
  final bool isAvailable;

  @override
  Widget build(BuildContext context) {
    final tint = isAvailable ? accentColor : PlatypusTheme.textMuted;
    return Container(
      width: size,
      height: size,
      decoration: BoxDecoration(
        color: PlatypusTheme.bevelDark,
        borderRadius: BorderRadius.circular(12),
      ),
      padding: const EdgeInsets.only(bottom: 2.5),
      child: Container(
        decoration: BoxDecoration(
          color: isAvailable
              ? Color.alphaBlend(
                  tint.withValues(alpha: 0.16),
                  PlatypusTheme.surfaceElevated,
                )
              : PlatypusTheme.surfaceInset,
          borderRadius: BorderRadius.circular(11),
          border: Border.all(
            color: isAvailable
                ? tint.withValues(alpha: 0.55)
                : PlatypusTheme.borderCrisp,
            width: 1.2,
          ),
        ),
        child: Column(
          mainAxisAlignment: MainAxisAlignment.center,
          children: [
            Text(
              scriptGlyph,
              style: TextStyle(
                color: isAvailable
                    ? PlatypusTheme.textPrimary
                    : PlatypusTheme.textSecondary,
                fontWeight: FontWeight.w800,
                fontSize: size * 0.34,
                height: 1.05,
              ),
            ),
            const SizedBox(height: 1),
            Text(
              code,
              style: TextStyle(
                fontFamily: 'monospace',
                color: isAvailable ? tint : PlatypusTheme.textMuted,
                fontWeight: FontWeight.w700,
                fontSize: size * 0.21,
                height: 1.0,
                letterSpacing: 0.4,
              ),
            ),
          ],
        ),
      ),
    );
  }
}

/// Compact counter pill used in the Language tab top header bar.
class CounterPill extends StatelessWidget {
  const CounterPill({
    super.key,
    required this.icon,
    required this.value,
    required this.accentColor,
    required this.bgColor,
    required this.borderColor,
    this.subLabel,
    this.tooltip,
    this.onTap,
  });

  final IconData icon;
  final String value;
  final Color accentColor;
  final Color bgColor;
  final Color borderColor;
  final String? subLabel;
  final String? tooltip;
  final VoidCallback? onTap;

  @override
  Widget build(BuildContext context) {
    final pill = InkWell(
      onTap: onTap,
      borderRadius: BorderRadius.circular(999),
      child: Container(
        padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 6),
        decoration: BoxDecoration(
          color: bgColor,
          borderRadius: BorderRadius.circular(999),
          border: Border.all(color: borderColor, width: 1.2),
        ),
        child: Row(
          mainAxisSize: MainAxisSize.min,
          children: [
            Icon(icon, size: 15, color: accentColor),
            const SizedBox(width: 5),
            Text(
              value,
              style: const TextStyle(
                color: PlatypusTheme.textPrimary,
                fontWeight: FontWeight.w800,
                fontSize: 13,
              ),
            ),
            if (subLabel != null) ...[
              const SizedBox(width: 4),
              Text(
                subLabel!,
                style: const TextStyle(
                  fontFamily: 'monospace',
                  color: PlatypusTheme.textSecondary,
                  fontWeight: FontWeight.w600,
                  fontSize: 10,
                ),
              ),
            ],
          ],
        ),
      ),
    );

    if (tooltip == null) return pill;
    return Tooltip(message: tooltip!, child: pill);
  }
}

/// Subtle 2px buoyant hover motion for floating header illustrations.
class FloatingBuoyant extends StatefulWidget {
  const FloatingBuoyant({super.key, required this.child});

  final Widget child;

  @override
  State<FloatingBuoyant> createState() => _FloatingBuoyantState();
}

class _FloatingBuoyantState extends State<FloatingBuoyant>
    with SingleTickerProviderStateMixin {
  late final AnimationController _controller;

  @override
  void initState() {
    super.initState();
    _controller = AnimationController(
      vsync: this,
      duration: const Duration(milliseconds: 2800),
    )..repeat(reverse: true);
  }

  @override
  void dispose() {
    _controller.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    return AnimatedBuilder(
      animation: _controller,
      builder: (context, child) {
        final offset = Curves.easeInOut.transform(_controller.value) * 4 - 2;
        return Transform.translate(offset: Offset(0, offset), child: child);
      },
      child: widget.child,
    );
  }
}

/// Renders target-language text with per-character/unit ruby subtext directly underneath.
class RubyAnnotatedText extends StatelessWidget {
  const RubyAnnotatedText({
    super.key,
    required this.text,
    required this.adapter,
    required this.showSubtext,
    required this.textStyle,
    this.node,
    this.rubyStyle,
    this.alignment = WrapAlignment.start,
  });

  final String text;
  final LanguageAdapter adapter;
  final CourseNode? node;
  final bool showSubtext;
  final TextStyle textStyle;
  final TextStyle? rubyStyle;
  final WrapAlignment alignment;

  @override
  Widget build(BuildContext context) {
    if (!showSubtext) {
      return Text(
        text,
        textDirection: adapter.textDirection,
        style: textStyle,
      );
    }

    final segments = adapter.rubySegments(
      text,
      node: node,
      showSubtext: showSubtext,
    );
    final effectiveRubyStyle = rubyStyle ??
        const TextStyle(
          fontFamily: 'monospace',
          fontSize: 10,
          height: 1.15,
          color: PlatypusTheme.textSecondary,
        );

    return Wrap(
      alignment: alignment,
      crossAxisAlignment: WrapCrossAlignment.start,
      textDirection: adapter.textDirection,
      spacing: 2,
      runSpacing: 6,
      children: [
        for (final seg in segments)
          Column(
            mainAxisSize: MainAxisSize.min,
            children: [
              Text(seg.text, style: textStyle),
              const SizedBox(height: 1),
              Text(seg.ruby ?? '', style: effectiveRubyStyle),
            ],
          ),
      ],
    );
  }
}
