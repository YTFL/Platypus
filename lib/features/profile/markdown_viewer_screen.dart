import 'package:flutter/material.dart';
import 'package:flutter/services.dart' show rootBundle;
import 'package:flutter_markdown_plus/flutter_markdown_plus.dart';
import 'package:url_launcher/url_launcher.dart';

import '../../core/theme/platypus_theme.dart';
import '../../services/app_update_service.dart';

/// Reads bundled markdown or plain-text documents (`RELEASE_NOTES.md`, policies, `LICENSE`).
class MarkdownViewerScreen extends StatefulWidget {
  const MarkdownViewerScreen({
    super.key,
    required this.title,
    required this.assetPath,
    this.sanitizeReleaseNotes = false,
  });

  final String title;
  final String assetPath;
  final bool sanitizeReleaseNotes;

  @override
  State<MarkdownViewerScreen> createState() => _MarkdownViewerScreenState();
}

class _MarkdownViewerScreenState extends State<MarkdownViewerScreen> {
  late final Future<String> _contentFuture = _load();

  Future<String> _load() async {
    final raw = await rootBundle.loadString(widget.assetPath);
    if (widget.sanitizeReleaseNotes) {
      return AppUpdateService.sanitizeReleaseNotes(raw);
    }
    return raw;
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: Text(
          widget.title,
          style: const TextStyle(fontWeight: FontWeight.w800),
        ),
      ),
      body: FutureBuilder<String>(
        future: _contentFuture,
        builder: (context, snapshot) {
          if (snapshot.connectionState == ConnectionState.waiting) {
            return const Center(child: CircularProgressIndicator());
          }
          if (snapshot.hasError || !snapshot.hasData) {
            return const Center(
              child: Text(
                'Failed to load document.',
                style: TextStyle(color: PlatypusTheme.textSecondary),
              ),
            );
          }
          return Markdown(
            data: snapshot.data!,
            selectable: true,
            softLineBreak: true,
            padding: const EdgeInsets.all(20),
            styleSheet: MarkdownStyleSheet.fromTheme(Theme.of(context)).copyWith(
              p: const TextStyle(
                fontSize: 14,
                height: 1.55,
                color: PlatypusTheme.textSecondary,
              ),
              h1: const TextStyle(
                fontSize: 20,
                fontWeight: FontWeight.w800,
                color: PlatypusTheme.textPrimary,
              ),
              h2: const TextStyle(
                fontSize: 16,
                fontWeight: FontWeight.w700,
                color: PlatypusTheme.brandTeal,
              ),
              listBullet: const TextStyle(
                color: PlatypusTheme.brandTeal,
                fontWeight: FontWeight.bold,
              ),
              code: const TextStyle(
                fontFamily: 'monospace',
                fontSize: 12,
                backgroundColor: PlatypusTheme.surfaceCard,
                color: PlatypusTheme.textPrimary,
              ),
            ),
            onTapLink: (text, href, title) async {
              if (href != null && href.trim().isNotEmpty) {
                final uri = Uri.tryParse(href.trim());
                if (uri != null) {
                  await launchUrl(uri, mode: LaunchMode.externalApplication);
                }
              }
            },
          );
        },
      ),
    );
  }
}
