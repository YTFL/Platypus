import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

import 'core/theme/platypus_theme.dart';
import 'features/home/main_shell_screen.dart';

void main() {
  WidgetsFlutterBinding.ensureInitialized();
  runApp(const ProviderScope(child: PlatypusApp()));
}

/// Root widget for the unbloated Platypus Android language learning engine.
class PlatypusApp extends StatelessWidget {
  const PlatypusApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'Platypus',
      debugShowCheckedModeBanner: false,
      theme: PlatypusTheme.dark(),
      home: const MainShellScreen(),
    );
  }
}
