import 'dart:math' as math;

import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../../core/theme/platypus_theme.dart';
import '../../core/widgets/tactile_widgets.dart';
import '../../models/course_manifest.dart';
import '../../models/course_node.dart';
import '../../models/user_progress.dart';
import '../../models/writing_stroke.dart';
import '../../providers/app_providers.dart';
import '../writing/writing_practice_screen.dart';

/// Language-adaptive Script & Writing Practice Studio with per-character progress & Overall Review.
class ScriptStudioView extends ConsumerStatefulWidget {
  const ScriptStudioView({super.key});

  @override
  ConsumerState<ScriptStudioView> createState() => _ScriptStudioViewState();
}

class _ScriptStudioViewState extends ConsumerState<ScriptStudioView> {
  int _selectedScriptIdx = 0;
  bool _isLoadingPack = false;
  bool _requestedPackLoad = false;

  @override
  void initState() {
    super.initState();
    WidgetsBinding.instance.addPostFrameCallback((_) => _maybeLoadWritingPack());
  }

  Future<void> _maybeLoadWritingPack({bool force = false}) async {
    if ((_requestedPackLoad && !force) || !mounted) return;
    _requestedPackLoad = true;
    setState(() => _isLoadingPack = true);
    await ref.read(platypusProvider.notifier).ensureWritingPackLoaded();
    if (mounted) {
      setState(() => _isLoadingPack = false);
    }
  }

  void _openWritingSession(
    BuildContext context, {
    required List<WritingCharacter> characters,
    required WritingPack pack,
    required TtsEngineConfig ttsConfig,
    int initialIndex = 0,
    required String title,
    bool isReviewMode = false,
  }) {
    if (characters.isEmpty) return;
    Navigator.of(context).push(
      MaterialPageRoute<void>(
        builder: (_) => WritingPracticeScreen(
          characters: characters,
          allCharacters: pack.characters.values.toList(growable: false),
          viewBox: pack.viewBox,
          locale: ttsConfig.locale,
          speechRate: ttsConfig.speechRate,
          pitch: ttsConfig.pitch,
          initialIndex: initialIndex,
          title: title,
          isReviewMode: isReviewMode,
        ),
      ),
    );
  }

  @override
  Widget build(BuildContext context) {
    final state = ref.watch(platypusProvider);
    final manifest = state.activeManifest;
    final adapter = state.activeAdapter;
    if (manifest == null || adapter == null) return const SizedBox.shrink();

    final ttsConfig = manifest.ttsEngineConfig;
    final writingPack = state.activeWritingPack;
    final writingProgress = state.activeWritingProgress;

    final sections = manifest.writingScripts.isNotEmpty
        ? manifest.writingScripts
        : (writingPack?.scripts ?? const <WritingScriptSection>[]);
    final safeIdx =
        sections.isEmpty ? 0 : _selectedScriptIdx.clamp(0, sections.length - 1);
    final activeSection = sections.isEmpty ? null : sections[safeIdx];

    final allChars = writingPack?.characters.values.toList(growable: false) ??
        const <WritingCharacter>[];
    final unlockedKanjiSet = <String>{
      for (final node in state.activeNodes)
        if ((state.activeProgress[node.nodeId]?.status ?? NodeStatus.locked) !=
            NodeStatus.locked)
          for (final kv in node.unlockedKanjiVariants) kv.kanjiChar,
    };
    final masteredChars = (activeSection == null
            ? allChars
            : writingPack?.charactersForScript(activeSection.scriptId) ??
                const <WritingCharacter>[])
        .where((c) {
      if (activeSection?.layout == 'kanji_grid' &&
          !unlockedKanjiSet.contains(c.char)) {
        return false;
      }
      return writingProgress[c.char]?.isMastered ?? false;
    }).toList(growable: false);

    return ListView(
      padding: const EdgeInsets.fromLTRB(16, 6, 16, 110),
      children: [
        // Dynamic multi-script tabs (generalized for any language pack)
        if (sections.isNotEmpty) ...[
          Container(
            padding: const EdgeInsets.all(4),
            decoration: BoxDecoration(
              color: PlatypusTheme.surfaceCard,
              borderRadius: BorderRadius.circular(14),
              border: Border.all(color: PlatypusTheme.borderCrisp),
            ),
            child: Row(
              children: [
                for (var i = 0; i < sections.length; i++) ...[
                  if (i > 0) const SizedBox(width: 4),
                  Expanded(
                    child: _ScriptTabPill(
                      label: sections[i].title,
                      selected: safeIdx == i,
                      onTap: () => setState(() => _selectedScriptIdx = i),
                    ),
                  ),
                ],
              ],
            ),
          ),
          const SizedBox(height: 14),
        ],

        // Script-scoped Overall Review Card (positioned below the tab switcher)
        TactileCard(
          padding: const EdgeInsets.all(16),
          color: PlatypusTheme.surfaceCard,
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              Row(
                children: [
                  const Icon(
                    Icons.psychology_alt_rounded,
                    color: PlatypusTheme.brandTeal,
                    size: 20,
                  ),
                  const SizedBox(width: 8),
                  const Text(
                    'Overall Review',
                    style: TextStyle(
                      fontSize: 15,
                      fontWeight: FontWeight.w800,
                      color: PlatypusTheme.textPrimary,
                    ),
                  ),
                  const Spacer(),
                  Container(
                    padding:
                        const EdgeInsets.symmetric(horizontal: 8, vertical: 3),
                    decoration: BoxDecoration(
                      color: masteredChars.isNotEmpty
                          ? PlatypusTheme.brandTealSoft
                          : PlatypusTheme.surfaceInset,
                      borderRadius: BorderRadius.circular(999),
                      border: Border.all(
                        color: masteredChars.isNotEmpty
                            ? PlatypusTheme.brandTeal
                            : PlatypusTheme.borderCrisp,
                      ),
                    ),
                    child: Text(
                      '${masteredChars.length} READY',
                      style: TextStyle(
                        fontFamily: 'monospace',
                        fontSize: 10,
                        fontWeight: FontWeight.w700,
                        color: masteredChars.isNotEmpty
                            ? PlatypusTheme.brandTeal
                            : PlatypusTheme.textMuted,
                      ),
                    ),
                  ),
                ],
              ),
              const SizedBox(height: 8),
              Text(
                masteredChars.isEmpty
                    ? 'Finish individual character practice exercises below to unlock Overall Review.'
                    : '${masteredChars.length} practiced ${masteredChars.length == 1 ? 'character' : 'characters'} ready to review anytime.',
                style: const TextStyle(
                  fontSize: 13,
                  color: PlatypusTheme.textSecondary,
                  height: 1.4,
                ),
              ),
              const SizedBox(height: 12),
              TactileButton(
                label: masteredChars.isEmpty
                    ? 'Finish 1 Character to Unlock'
                    : 'Start Overall Review (${masteredChars.length})',
                icon: masteredChars.isEmpty
                    ? Icons.lock_outline_rounded
                    : Icons.play_arrow_rounded,
                backgroundColor: masteredChars.isEmpty
                    ? PlatypusTheme.surfaceElevated
                    : PlatypusTheme.brandTeal,
                bevelColor: masteredChars.isEmpty
                    ? PlatypusTheme.bevelDark
                    : PlatypusTheme.brandTealBevel,
                borderColor: masteredChars.isEmpty
                    ? PlatypusTheme.borderCrisp
                    : PlatypusTheme.borderHighlight,
                onPressed: masteredChars.isEmpty || writingPack == null
                    ? null
                    : () {
                        final shuffled =
                            List<WritingCharacter>.from(masteredChars)
                              ..shuffle(math.Random());
                        _openWritingSession(
                          context,
                          characters: shuffled,
                          pack: writingPack,
                          ttsConfig: ttsConfig,
                          title: 'Overall Review',
                          isReviewMode: true,
                        );
                      },
              ),
            ],
          ),
        ),
        const SizedBox(height: 14),

        if (_isLoadingPack && writingPack == null)
          const Padding(
            padding: EdgeInsets.symmetric(vertical: 32),
            child: Center(
              child: CircularProgressIndicator(color: PlatypusTheme.brandTeal),
            ),
          )
        else if (writingPack == null)
          TactileCard(
            padding: const EdgeInsets.all(16),
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                const Text(
                  'Writing pack not downloaded yet',
                  style: TextStyle(
                    fontSize: 15,
                    fontWeight: FontWeight.w800,
                    color: PlatypusTheme.textPrimary,
                  ),
                ),
                const SizedBox(height: 6),
                const Text(
                  'Connect to the internet and tap Retry to fetch the writing stroke files for this language.',
                  style: TextStyle(
                    fontSize: 13,
                    color: PlatypusTheme.textSecondary,
                  ),
                ),
                const SizedBox(height: 12),
                TactileButton(
                  label: 'Retry Download',
                  icon: Icons.download_rounded,
                  onPressed: () => _maybeLoadWritingPack(force: true),
                ),
              ],
            ),
          )
        else if (activeSection != null)
          _ScriptBody(
            section: activeSection,
            pack: writingPack,
            characters: writingPack.charactersForScript(activeSection.scriptId),
            progressByChar: writingProgress,
            nodes: state.activeNodes,
            nodeProgress: state.activeProgress,
            showSubtext: state.profile.showSubtext,
            onTapCharacter: (char) => _openWritingSession(
              context,
              characters: [char],
              pack: writingPack,
              ttsConfig: ttsConfig,
              title: 'Practice ${char.char}',
            ),
          ),
      ],
    );
  }
}

class _ScriptTabPill extends StatelessWidget {
  const _ScriptTabPill({
    required this.label,
    required this.selected,
    required this.onTap,
  });

  final String label;
  final bool selected;
  final VoidCallback onTap;

  @override
  Widget build(BuildContext context) {
    return GestureDetector(
      onTap: onTap,
      behavior: HitTestBehavior.opaque,
      child: AnimatedContainer(
        duration: const Duration(milliseconds: 140),
        padding: const EdgeInsets.symmetric(vertical: 9, horizontal: 8),
        decoration: BoxDecoration(
          color: selected ? PlatypusTheme.brandTealSoft : Colors.transparent,
          borderRadius: BorderRadius.circular(10),
          border: Border.all(
            color: selected ? PlatypusTheme.brandTeal : Colors.transparent,
          ),
        ),
        child: Text(
          label,
          textAlign: TextAlign.center,
          style: TextStyle(
            fontSize: 13,
            fontWeight: selected ? FontWeight.w800 : FontWeight.w600,
            color: selected
                ? PlatypusTheme.textPrimary
                : PlatypusTheme.textSecondary,
          ),
        ),
      ),
    );
  }
}

class _ScriptBody extends StatelessWidget {
  const _ScriptBody({
    required this.section,
    required this.pack,
    required this.characters,
    required this.progressByChar,
    required this.nodes,
    required this.nodeProgress,
    required this.showSubtext,
    required this.onTapCharacter,
  });

  final WritingScriptSection section;
  final WritingPack pack;
  final List<WritingCharacter> characters;
  final Map<String, WritingProgress> progressByChar;
  final List<CourseNode> nodes;
  final Map<String, NodeProgress> nodeProgress;
  final bool showSubtext;
  final ValueChanged<WritingCharacter> onTapCharacter;

  @override
  Widget build(BuildContext context) {
    if (characters.isEmpty) {
      return const TactileCard(
        padding: EdgeInsets.all(16),
        child: Text(
          'No characters available for this script yet.',
          style: TextStyle(fontSize: 13, color: PlatypusTheme.textSecondary),
        ),
      );
    }

    // Group characters by formGroup (`basic`, `dakuten`, `yoon`, `kanji`, etc.).
    final groups = <String, List<WritingCharacter>>{};
    for (final c in characters) {
      groups.putIfAbsent(c.formGroup, () => []).add(c);
    }

    // If `kana_matrix`, display Basic -> Dakuten & Handakuten -> Combinations (Yoon).
    if (section.layout == 'kana_matrix' || section.layout == 'gojuon_5col') {
      final order = ['basic', 'dakuten', 'yoon'];
      final orderedKeys = [
        for (final k in order)
          if (groups.containsKey(k)) k,
        for (final k in groups.keys)
          if (!order.contains(k)) k,
      ];

      return Column(
        crossAxisAlignment: CrossAxisAlignment.stretch,
        children: [
          for (final key in orderedKeys) ...[
            _FormSectionHeading(_formGroupLabel(key, groups[key]!.length)),
            const SizedBox(height: 8),
            _KanaGroupGrid(
              formGroup: key,
              characters: groups[key]!,
              progressByChar: progressByChar,
              showSubtext: showSubtext,
              onTapCharacter: onTapCharacter,
            ),
            const SizedBox(height: 16),
          ],
        ],
      );
    }

    // Kanji tab: categorize by Units and gate unlocked vs locked Kanji.
    if (section.layout == 'kanji_grid' && nodes.isNotEmpty) {
      final charByGlyph = {for (final c in characters) c.char: c};
      final units = <List<CourseNode>>[];
      for (var i = 0; i < nodes.length; i += 5) {
        units.add(nodes.sublist(i, math.min(i + 5, nodes.length)));
      }

      final seenKanji = <String>{};
      final unitBuckets = <({String title, List<({WritingCharacter char, bool unlocked, String lockReason})> items})>[];

      for (var u = 0; u < units.length; u++) {
        final unitNodes = units[u];
        final unitItems = <({WritingCharacter char, bool unlocked, String lockReason})>[];
        for (final node in unitNodes) {
          final isNodeUnlocked =
              (nodeProgress[node.nodeId]?.status ?? NodeStatus.locked) !=
                  NodeStatus.locked;
          for (final kv in node.unlockedKanjiVariants) {
            if (!seenKanji.add(kv.kanjiChar)) continue;
            final wc = charByGlyph[kv.kanjiChar];
            if (wc != null) {
              unitItems.add((
                char: wc,
                unlocked: isNodeUnlocked,
                lockReason: 'Unlock ${node.title} on the Skill Path to practice ${wc.char}.',
              ));
            }
          }
        }
        // Include extra node-1 pronouns (e.g. 僕/俺) in Unit 1 when Node 1 is unlocked.
        if (u == 0) {
          final firstNodeUnlocked = unitNodes.isNotEmpty &&
              (nodeProgress[unitNodes.first.nodeId]?.status ??
                      NodeStatus.locked) !=
                  NodeStatus.locked;
          for (final extra in const ['僕', '俺']) {
            if (seenKanji.add(extra) && charByGlyph.containsKey(extra)) {
              unitItems.add((
                char: charByGlyph[extra]!,
                unlocked: firstNodeUnlocked,
                lockReason: 'Start Unit 1 on the Skill Path to practice $extra.',
              ));
            }
          }
        }
        if (unitItems.isNotEmpty) {
          final rawLast = unitNodes.last.title.trim();
          final cleaned = rawLast
              .replaceFirst(
                RegExp(
                  r'^Conversation\s+Milestone\s+Lab\s+\d+\s*:\s*',
                  caseSensitive: false,
                ),
                '',
              )
              .trim();
          final heading = cleaned.isEmpty
              ? 'Unit ${u + 1}'
              : 'Unit ${u + 1}: $cleaned';
          unitBuckets.add((title: heading, items: unitItems));
        }
      }

      return Column(
        crossAxisAlignment: CrossAxisAlignment.stretch,
        children: [
          for (final bucket in unitBuckets) ...[
            _FormSectionHeading('${bucket.title.toUpperCase()} • ${bucket.items.length}'),
            const SizedBox(height: 8),
            GridView.builder(
              shrinkWrap: true,
              physics: const NeverScrollableScrollPhysics(),
              itemCount: bucket.items.length,
              gridDelegate: const SliverGridDelegateWithFixedCrossAxisCount(
                crossAxisCount: 4,
                mainAxisSpacing: 10,
                crossAxisSpacing: 10,
                childAspectRatio: 0.86,
              ),
              itemBuilder: (_, idx) {
                final entry = bucket.items[idx];
                return _CharacterProgressTile(
                  character: entry.char,
                  progress: progressByChar[entry.char.char],
                  showSubtext: showSubtext,
                  isLocked: !entry.unlocked,
                  onTap: () {
                    if (!entry.unlocked) {
                      ScaffoldMessenger.of(context)
                        ..clearSnackBars()
                        ..showSnackBar(SnackBar(content: Text(entry.lockReason)));
                      return;
                    }
                    onTapCharacter(entry.char);
                  },
                );
              },
            ),
            const SizedBox(height: 16),
          ],
        ],
      );
    }

    // Generic fallback character grid: minimal character + individual progress bar only.
    return GridView.builder(
      shrinkWrap: true,
      physics: const NeverScrollableScrollPhysics(),
      itemCount: characters.length,
      gridDelegate: const SliverGridDelegateWithFixedCrossAxisCount(
        crossAxisCount: 4,
        mainAxisSpacing: 10,
        crossAxisSpacing: 10,
        childAspectRatio: 0.86,
      ),
      itemBuilder: (_, idx) {
        final ch = characters[idx];
        return _CharacterProgressTile(
          character: ch,
          progress: progressByChar[ch.char],
          showSubtext: showSubtext,
          onTap: () => onTapCharacter(ch),
        );
      },
    );
  }

  String _formGroupLabel(String key, int count) {
    return switch (key) {
      'basic' => 'BASIC (GOJUON) • $count',
      'dakuten' => 'DAKUTEN & HANDAKUTEN (か→が / し→じ / は→ば・ぱ) • $count',
      'yoon' => 'COMBINATIONS (し+ゃ = しゃ) • $count',
      _ => '${key.toUpperCase()} • $count',
    };
  }
}

class _FormSectionHeading extends StatelessWidget {
  const _FormSectionHeading(this.text);

  final String text;

  @override
  Widget build(BuildContext context) {
    return Text(
      text,
      style: const TextStyle(
        fontFamily: 'monospace',
        fontSize: 10.5,
        fontWeight: FontWeight.w800,
        letterSpacing: 0.7,
        color: PlatypusTheme.textSecondary,
      ),
    );
  }
}

class _KanaGroupGrid extends StatelessWidget {
  const _KanaGroupGrid({
    required this.formGroup,
    required this.characters,
    required this.progressByChar,
    required this.showSubtext,
    required this.onTapCharacter,
  });

  final String formGroup;
  final List<WritingCharacter> characters;
  final Map<String, WritingProgress> progressByChar;
  final bool showSubtext;
  final ValueChanged<WritingCharacter> onTapCharacter;

  @override
  Widget build(BuildContext context) {
    final rows = _groupRows(characters);
    final isYoon = formGroup == 'yoon';
    final colIndices = isYoon ? const [0, 2, 4] : const [0, 1, 2, 3, 4];

    return Column(
      children: [
        for (final rowChars in rows) ...[
          _MatrixRow(
            rowCharacters: rowChars,
            colIndices: colIndices,
            progressByChar: progressByChar,
            showSubtext: showSubtext,
            onTapCharacter: onTapCharacter,
          ),
          const SizedBox(height: 8),
        ],
      ],
    );
  }

  List<List<WritingCharacter>> _groupRows(List<WritingCharacter> chars) {
    final orderedKeys = <String>[];
    final buckets = <String, List<WritingCharacter>>{};
    for (final c in chars) {
      final key = c.row ?? 'misc';
      if (!buckets.containsKey(key)) {
        orderedKeys.add(key);
        buckets[key] = [];
      }
      buckets[key]!.add(c);
    }
    return [for (final k in orderedKeys) buckets[k]!];
  }
}

class _MatrixRow extends StatelessWidget {
  const _MatrixRow({
    required this.rowCharacters,
    required this.colIndices,
    required this.progressByChar,
    required this.showSubtext,
    required this.onTapCharacter,
  });

  final List<WritingCharacter> rowCharacters;
  final List<int> colIndices;
  final Map<String, WritingProgress> progressByChar;
  final bool showSubtext;
  final ValueChanged<WritingCharacter> onTapCharacter;

  @override
  Widget build(BuildContext context) {
    final byCol = <int, WritingCharacter>{};
    for (var i = 0; i < rowCharacters.length; i++) {
      final c = rowCharacters[i];
      final col = c.col ?? i;
      byCol[col] = c;
    }

    return Row(
      children: [
        for (var i = 0; i < colIndices.length; i++) ...[
          if (i > 0) const SizedBox(width: 8),
          Expanded(
            child: byCol[colIndices[i]] == null
                ? const SizedBox(height: 76)
                : SizedBox(
                    height: 76,
                    child: _CharacterProgressTile(
                      character: byCol[colIndices[i]]!,
                      progress: progressByChar[byCol[colIndices[i]]!.char],
                      showSubtext: showSubtext,
                      onTap: () => onTapCharacter(byCol[colIndices[i]]!),
                    ),
                  ),
          ),
        ],
      ],
    );
  }
}

/// Minimal character tile showing only the character (+ optional romaji) and its individual progress bar.
class _CharacterProgressTile extends StatelessWidget {
  const _CharacterProgressTile({
    required this.character,
    required this.progress,
    required this.showSubtext,
    required this.onTap,
    this.isLocked = false,
  });

  final WritingCharacter character;
  final WritingProgress? progress;
  final bool showSubtext;
  final VoidCallback onTap;
  final bool isLocked;

  @override
  Widget build(BuildContext context) {
    final ratio = isLocked ? 0.0 : (progress?.completionRatio ?? 0.0);
    final mastered = !isLocked && (progress?.isMastered ?? false);

    return InkWell(
      onTap: onTap,
      borderRadius: BorderRadius.circular(12),
      child: Container(
        padding: const EdgeInsets.fromLTRB(6, 8, 6, 7),
        decoration: BoxDecoration(
          color: isLocked
              ? PlatypusTheme.surfaceInset
              : mastered
                  ? PlatypusTheme.brandTealSoft
                  : PlatypusTheme.surfaceCard,
          borderRadius: BorderRadius.circular(12),
          border: Border.all(
            color: isLocked
                ? PlatypusTheme.borderCrisp.withValues(alpha: 0.6)
                : mastered
                    ? PlatypusTheme.brandTeal
                    : ratio > 0
                        ? PlatypusTheme.borderHighlight
                        : PlatypusTheme.borderCrisp,
          ),
        ),
        child: Stack(
          children: [
            Column(
              mainAxisAlignment: MainAxisAlignment.spaceBetween,
              children: [
                Expanded(
                  child: Center(
                    child: FittedBox(
                      fit: BoxFit.scaleDown,
                      child: Column(
                        mainAxisSize: MainAxisSize.min,
                        children: [
                          Text(
                            character.char,
                            style: TextStyle(
                              fontSize: 22,
                              fontWeight: FontWeight.w800,
                              color: isLocked
                                  ? PlatypusTheme.textMuted
                                  : PlatypusTheme.textPrimary,
                            ),
                          ),
                          if (showSubtext && character.romaji.isNotEmpty)
                            Text(
                              character.romaji,
                              maxLines: 1,
                              overflow: TextOverflow.ellipsis,
                              style: TextStyle(
                                fontFamily: 'monospace',
                                fontSize: 10,
                                fontWeight: FontWeight.w600,
                                color: isLocked
                                    ? PlatypusTheme.textMuted
                                    : PlatypusTheme.textSecondary,
                              ),
                            ),
                        ],
                      ),
                    ),
                  ),
                ),
                const SizedBox(height: 5),
                ClipRRect(
                  borderRadius: BorderRadius.circular(999),
                  child: LinearProgressIndicator(
                    value: ratio,
                    minHeight: 4,
                    backgroundColor: PlatypusTheme.surfaceInset,
                    color: mastered
                        ? PlatypusTheme.brandTeal
                        : PlatypusTheme.xpMustard,
                  ),
                ),
              ],
            ),
            if (isLocked)
              const Positioned(
                top: 0,
                right: 0,
                child: Icon(
                  Icons.lock_outline_rounded,
                  size: 13,
                  color: PlatypusTheme.textMuted,
                ),
              ),
          ],
        ),
      ),
    );
  }
}
