import 'package:flutter/material.dart';

/// Fixed retro-2008 neutral graphite & terracotta palette combining Floating UI and Minimalist UI.
/// Strictly excludes cool blues, neon hues, and glowing shadows.
abstract final class PlatypusTheme {
  static const Color canvasBg = Color(0xFF141517);
  static const Color surfaceCard = Color(0xFF1E2023);
  static const Color surfaceElevated = Color(0xFF272A2E);
  static const Color surfaceInset = Color(0xFF17181B);
  static const Color borderCrisp = Color(0xFF383C42);
  static const Color borderHighlight = Color(0xFF4D525A);
  static const Color bevelDark = Color(0xFF0C0D0F);

  static const Color brandTeal = Color(0xFFD46A43);
  static const Color brandTealBevel = Color(0xFF8F4124);
  static const Color brandTealSoft = Color(0xFF2E1E18);

  static const Color activeDaysSage = Color(0xFFE28A68);
  static const Color activeDaysBg = Color(0xFF281C17);
  static const Color activeDaysBorder = Color(0xFF5A372A);

  static const Color xpMustard = Color(0xFFE6B89C);
  static const Color xpBg = Color(0xFF261F1B);
  static const Color xpBorder = Color(0xFF543F34);

  static const Color crownAmber = Color(0xFFE6B89C);
  static const Color crownBg = Color(0xFF261F1B);
  static const Color crownBorder = Color(0xFF543F34);

  static const Color successSage = Color(0xFFD46A43);
  static const Color successBevel = Color(0xFF8F4124);
  static const Color successBg = Color(0xFF2E1E18);

  static const Color errorBrick = Color(0xFFB84A39);
  static const Color errorBevel = Color(0xFF732A1F);
  static const Color errorBg = Color(0xFF2B1815);

  static const Color textPrimary = Color(0xFFF2F0EC);
  static const Color textSecondary = Color(0xFFA7ABB3);
  static const Color textMuted = Color(0xFF70757E);

  /// Neutral diffuse drop shadow for floating cards and capsule nav.
  static List<BoxShadow> get floatingShadow => [
        BoxShadow(
          color: Colors.black.withValues(alpha: 0.28),
          blurRadius: 20,
          offset: const Offset(0, 10),
        ),
      ];

  static ThemeData dark() {
    const colorScheme = ColorScheme.dark(
      primary: brandTeal,
      onPrimary: textPrimary,
      secondary: activeDaysSage,
      onSecondary: textPrimary,
      surface: surfaceCard,
      onSurface: textPrimary,
      error: errorBrick,
      onError: textPrimary,
      outline: borderCrisp,
    );

    return ThemeData(
      useMaterial3: true,
      brightness: Brightness.dark,
      colorScheme: colorScheme,
      scaffoldBackgroundColor: canvasBg,
      appBarTheme: const AppBarTheme(
        backgroundColor: canvasBg,
        foregroundColor: textPrimary,
        elevation: 0,
        scrolledUnderElevation: 0,
        centerTitle: false,
      ),
      dividerTheme: const DividerThemeData(
        color: borderCrisp,
        thickness: 1,
        space: 1,
      ),
      snackBarTheme: SnackBarThemeData(
        behavior: SnackBarBehavior.floating,
        backgroundColor: surfaceElevated,
        contentTextStyle: const TextStyle(color: textPrimary, fontSize: 13),
        shape: RoundedRectangleBorder(
          borderRadius: BorderRadius.circular(12),
          side: const BorderSide(color: borderCrisp),
        ),
      ),
      dialogTheme: DialogThemeData(
        backgroundColor: surfaceCard,
        shape: RoundedRectangleBorder(
          borderRadius: BorderRadius.circular(18),
          side: const BorderSide(color: borderCrisp),
        ),
      ),
      bottomSheetTheme: const BottomSheetThemeData(
        backgroundColor: Colors.transparent,
        elevation: 0,
      ),
    );
  }
}
