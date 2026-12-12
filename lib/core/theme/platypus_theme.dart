import 'package:flutter/material.dart';

/// Fixed dark-slate 2008 tactile palette combining Floating UI and Minimalist UI.
/// Strictly excludes neon hues and glowing shadows.
abstract final class PlatypusTheme {
  static const Color canvasBg = Color(0xFF121820);
  static const Color surfaceCard = Color(0xFF1C242F);
  static const Color surfaceElevated = Color(0xFF232D3B);
  static const Color surfaceInset = Color(0xFF161D27);
  static const Color borderCrisp = Color(0xFF313F52);
  static const Color borderHighlight = Color(0xFF3D4E66);
  static const Color bevelDark = Color(0xFF0C1117);

  static const Color brandTeal = Color(0xFF23879E);
  static const Color brandTealBevel = Color(0xFF165766);
  static const Color brandTealSoft = Color(0xFF18303A);

  static const Color activeDaysSage = Color(0xFF4E9A7A);
  static const Color activeDaysBg = Color(0xFF192A23);
  static const Color activeDaysBorder = Color(0xFF2E5947);

  static const Color xpMustard = Color(0xFFC9982E);
  static const Color xpBg = Color(0xFF292317);
  static const Color xpBorder = Color(0xFF5A471E);

  static const Color crownAmber = Color(0xFFB88635);
  static const Color crownBg = Color(0xFF272118);
  static const Color crownBorder = Color(0xFF523F1F);

  static const Color successSage = Color(0xFF3B9660);
  static const Color successBevel = Color(0xFF235C3A);
  static const Color successBg = Color(0xFF182920);

  static const Color errorBrick = Color(0xFFC45353);
  static const Color errorBevel = Color(0xFF782F2F);
  static const Color errorBg = Color(0xFF2B1B1D);

  static const Color textPrimary = Color(0xFFEAEFF5);
  static const Color textSecondary = Color(0xFF99A7B8);
  static const Color textMuted = Color(0xFF637285);

  /// Neutral diffuse drop shadow for floating cards and capsule nav.
  static List<BoxShadow> get floatingShadow => [
        BoxShadow(
          color: Colors.black.withValues(alpha: 0.24),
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
