import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../../core/theme/platypus_theme.dart';
import '../../core/widgets/tactile_widgets.dart';
import '../../models/app_update_model.dart';
import '../../providers/app_providers.dart';
import '../language/language_hub_screen.dart';
import '../onboarding/language_picker_screen.dart';
import '../profile/profile_screen.dart';
import '../profile/update_screen.dart';

/// Root shell coordinating onboarding vs 2-tab Floating Capsule navigation.
class MainShellScreen extends ConsumerStatefulWidget {
  const MainShellScreen({super.key});

  @override
  ConsumerState<MainShellScreen> createState() => _MainShellScreenState();
}

class _MainShellScreenState extends ConsumerState<MainShellScreen> {
  int _currentTab = 0;
  bool _launchUpdateChecked = false;

  @override
  void initState() {
    super.initState();
    WidgetsBinding.instance.addPostFrameCallback((_) => _runSilentUpdateCheck());
  }

  Future<void> _runSilentUpdateCheck() async {
    if (_launchUpdateChecked) return;
    _launchUpdateChecked = true;
    final update =
        await ref.read(appUpdateProvider.notifier).checkSilentlyOnLaunch();
    if (!mounted || update == null) return;
    _openAppUpdateScreen(update);
  }

  void _openAppUpdateScreen(AppUpdate update) {
    Navigator.of(context).push(
      MaterialPageRoute<void>(
        builder: (_) => UpdateFullScreen(update: update),
      ),
    );
  }

  @override
  Widget build(BuildContext context) {
    final state = ref.watch(platypusProvider);
    final appUpdateState = ref.watch(appUpdateProvider);

    if (state.isLoading) {
      return const Scaffold(
        body: Center(
          child: CircularProgressIndicator(color: PlatypusTheme.brandTeal),
        ),
      );
    }

    if (!state.hasInstalledCourse) {
      return const LanguagePickerScreen();
    }

    final hasProfileBadge = state.availableCourseUpdates.isNotEmpty ||
        appUpdateState.availableUpdate != null;

    return Scaffold(
      body: Stack(
        children: [
          IndexedStack(
            index: _currentTab,
            children: const [
              LanguageHubScreen(),
              ProfileScreen(),
            ],
          ),
          Align(
            alignment: Alignment.bottomCenter,
            child: SafeArea(
              top: false,
              child: FloatingCapsuleNav(
                currentIndex: _currentTab,
                showProfileBadge: hasProfileBadge,
                onSelected: (index) => setState(() => _currentTab = index),
              ),
            ),
          ),
        ],
      ),
    );
  }
}
