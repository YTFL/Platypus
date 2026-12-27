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
import '../settings/settings_screen.dart';

/// Root shell coordinating onboarding vs 3-tab Floating Capsule navigation.
class MainShellScreen extends ConsumerStatefulWidget {
  const MainShellScreen({super.key});

  @override
  ConsumerState<MainShellScreen> createState() => _MainShellScreenState();
}

class _MainShellScreenState extends ConsumerState<MainShellScreen> {
  int _currentTab = 0;
  bool _launchUpdateChecked = false;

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

    if (!state.isLoading && !_launchUpdateChecked) {
      WidgetsBinding.instance.addPostFrameCallback((_) => _runSilentUpdateCheck());
    }

    if (state.isLoading) {
      return const Scaffold(
        body: Center(
          child: CircularProgressIndicator(color: PlatypusTheme.brandTeal),
        ),
      );
    }

    if (!state.profile.hasSetUsername) {
      return const _UsernameOnboardingScreen();
    }

    if (!state.hasInstalledCourse) {
      return const LanguagePickerScreen();
    }

    return Scaffold(
      body: Stack(
        children: [
          IndexedStack(
            index: _currentTab,
            children: const [
              LanguageHubScreen(),
              ProfileScreen(),
              SettingsScreen(),
            ],
          ),
          Align(
            alignment: Alignment.bottomCenter,
            child: SafeArea(
              top: false,
              child: FloatingCapsuleNav(
                currentIndex: _currentTab,
                showSettingsBadge: appUpdateState.availableUpdate != null,
                onSelected: (index) => setState(() => _currentTab = index),
              ),
            ),
          ),
        ],
      ),
    );
  }
}

class _UsernameOnboardingScreen extends ConsumerStatefulWidget {
  const _UsernameOnboardingScreen();

  @override
  ConsumerState<_UsernameOnboardingScreen> createState() =>
      _UsernameOnboardingScreenState();
}

class _UsernameOnboardingScreenState
    extends ConsumerState<_UsernameOnboardingScreen> {
  final TextEditingController _controller = TextEditingController();
  bool _saving = false;

  @override
  void dispose() {
    _controller.dispose();
    super.dispose();
  }

  Future<void> _submit() async {
    final name = _controller.text.trim();
    if (name.isEmpty || _saving) return;
    setState(() => _saving = true);
    await ref
        .read(platypusProvider.notifier)
        .updatePreferences(displayName: name);
    if (mounted) {
      setState(() => _saving = false);
    }
  }

  @override
  Widget build(BuildContext context) {
    final canContinue = _controller.text.trim().isNotEmpty && !_saving;
    return Scaffold(
      body: SafeArea(
        child: Center(
          child: SingleChildScrollView(
            padding: const EdgeInsets.all(24),
            child: ConstrainedBox(
              constraints: const BoxConstraints(maxWidth: 420),
              child: TactileCard(
                padding: const EdgeInsets.all(22),
                child: Column(
                  mainAxisSize: MainAxisSize.min,
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    Row(
                      children: [
                        Container(
                          width: 46,
                          height: 46,
                          padding: const EdgeInsets.all(6),
                          decoration: BoxDecoration(
                            color: PlatypusTheme.surfaceInset,
                            borderRadius: BorderRadius.circular(12),
                            border:
                                Border.all(color: PlatypusTheme.borderCrisp),
                          ),
                          child: Image.asset(
                            'assets/icon/icon_transparent.png',
                            fit: BoxFit.contain,
                            errorBuilder: (context, error, stackTrace) =>
                                const Icon(
                              Icons.person_rounded,
                              color: PlatypusTheme.brandTeal,
                            ),
                          ),
                        ),
                        const SizedBox(width: 12),
                        const Expanded(
                          child: Text(
                            'Welcome to Platypus',
                            style: TextStyle(
                              fontSize: 20,
                              fontWeight: FontWeight.w800,
                              color: PlatypusTheme.textPrimary,
                            ),
                          ),
                        ),
                      ],
                    ),
                    const SizedBox(height: 12),
                    const Text(
                      'Choose a username for your local learner profile.',
                      style: TextStyle(
                        fontSize: 13,
                        height: 1.4,
                        color: PlatypusTheme.textSecondary,
                      ),
                    ),
                    const SizedBox(height: 16),
                    TextField(
                      controller: _controller,
                      maxLength: 32,
                      textInputAction: TextInputAction.done,
                      onChanged: (_) => setState(() {}),
                      onSubmitted: (_) => _submit(),
                      decoration: InputDecoration(
                        hintText: 'Enter your username',
                        filled: true,
                        fillColor: PlatypusTheme.surfaceInset,
                        border: OutlineInputBorder(
                          borderRadius: BorderRadius.circular(12),
                          borderSide:
                              const BorderSide(color: PlatypusTheme.borderCrisp),
                        ),
                        enabledBorder: OutlineInputBorder(
                          borderRadius: BorderRadius.circular(12),
                          borderSide:
                              const BorderSide(color: PlatypusTheme.borderCrisp),
                        ),
                      ),
                    ),
                    const SizedBox(height: 12),
                    TactileButton(
                      label: _saving ? 'Saving...' : 'Continue',
                      onPressed: canContinue ? _submit : null,
                    ),
                  ],
                ),
              ),
            ),
          ),
        ),
      ),
    );
  }
}
