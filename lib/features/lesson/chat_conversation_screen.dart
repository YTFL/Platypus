import 'dart:async';
import 'dart:math' as math;

import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../../core/languages/language_adapter.dart';
import '../../core/theme/platypus_theme.dart';
import '../../core/widgets/tactile_widgets.dart';
import '../../models/course_node.dart';
import '../../providers/app_providers.dart';
import '../../services/fsrs_service.dart';
import '../../services/native_tts_service.dart';

/// Entry displayed inside the scrollable text-message thread.
class _ThreadEntry {
  const _ThreadEntry({
    required this.isUser,
    required this.text,
    this.kana,
    this.romaji,
    this.translation,
    this.note,
    this.branchLabel,
  });

  final bool isUser;
  final String text;
  final String? kana;
  final String? romaji;
  final String? translation;
  final String? note;
  final String? branchLabel;

  String get speechText => (kana != null && kana!.isNotEmpty) ? kana! : text;
}

/// Interactive branching text-message conversation screen for Conversation Labs.
/// Fully language-agnostic: renders any [ConversationChat] graph bundled in a course pack.
class ChatConversationScreen extends ConsumerStatefulWidget {
  const ChatConversationScreen({
    super.key,
    required this.node,
    required this.lesson,
    this.isFsrsReview = false,
    this.onGateTestCompleted,
  });

  final CourseNode node;
  final CourseLesson lesson;
  final bool isFsrsReview;
  final Future<void> Function(double accuracy)? onGateTestCompleted;

  @override
  ConsumerState<ChatConversationScreen> createState() =>
      _ChatConversationScreenState();
}

class _ChatConversationScreenState
    extends ConsumerState<ChatConversationScreen> {
  late ConversationChat _chat;
  late Stopwatch _stopwatch;
  final ScrollController _scrollController = ScrollController();

  final List<_ThreadEntry> _thread = [];
  final Set<int> _revealedTranslations = {};
  final Set<String> _wrongOptionIds = {};
  final Set<String> _firstTryFailedTurns = {};

  String? _currentTurnId;
  List<ChatOption> _shuffledOptions = const [];
  String? _wrongFeedback;
  bool _isPartnerTyping = false;
  bool _isFinished = false;
  bool _isSaving = false;
  bool _didRecordCompletion = false;
  int _turnsAnswered = 0;
  int _firstTryCorrectTurns = 0;
  LessonCompletionOutcome? _completionOutcome;
  Timer? _typingTimer;

  @override
  void initState() {
    super.initState();
    _chat = widget.lesson.conversationChat!;
    _stopwatch = Stopwatch()..start();
    _startConversation();
  }

  @override
  void dispose() {
    _typingTimer?.cancel();
    _scrollController.dispose();
    NativeTtsService.instance.stop();
    super.dispose();
  }

  void _startConversation() {
    _typingTimer?.cancel();
    _thread.clear();
    _revealedTranslations.clear();
    _wrongOptionIds.clear();
    _firstTryFailedTurns.clear();
    _wrongFeedback = null;
    _isPartnerTyping = false;
    _isFinished = false;
    _turnsAnswered = 0;
    _firstTryCorrectTurns = 0;
    _currentTurnId = _chat.startTurnId;
    _stopwatch = Stopwatch()..start();

    final startTurn = _chat.turns[_chat.startTurnId];
    if (startTurn != null) {
      _appendTurnMessages(startTurn);
      _prepareOptionsForTurn(startTurn);
      if (startTurn.isEnd) {
        _finishConversation();
      } else {
        WidgetsBinding.instance.addPostFrameCallback((_) {
          _maybeAutoSpeakTurn(startTurn, queueAfterCurrent: false);
        });
      }
    }
    _scrollToBottom();
  }

  void _appendTurnMessages(ChatTurn turn) {
    for (final msg in turn.messages) {
      _thread.add(
        _ThreadEntry(
          isUser: msg.sender == 'user',
          text: msg.text,
          kana: msg.kana,
          romaji: msg.romaji,
          translation: msg.translation,
        ),
      );
    }
  }

  void _prepareOptionsForTurn(ChatTurn turn) {
    _wrongOptionIds.clear();
    _wrongFeedback = null;
    if (turn.isEnd || turn.options.isEmpty) {
      _shuffledOptions = const [];
      return;
    }
    _shuffledOptions = List<ChatOption>.from(turn.options)
      ..shuffle(math.Random());
  }

  Future<void> _maybeAutoSpeakTurn(
    ChatTurn turn, {
    bool queueAfterCurrent = false,
  }) async {
    if (!mounted) return;
    final state = ref.read(platypusProvider);
    if (!state.profile.autoPlayTts || turn.messages.isEmpty) return;

    final partnerMessages = turn.messages
        .where((m) => m.sender == 'partner' && m.speechText.trim().isNotEmpty)
        .toList(growable: false);
    for (var i = 0; i < partnerMessages.length; i++) {
      if (!mounted) return;
      await _speak(
        partnerMessages[i].speechText,
        queue: queueAfterCurrent || i > 0,
      );
    }
  }

  Future<void> _speak(
    String text, {
    bool slow = false,
    bool queue = false,
  }) async {
    if (text.trim().isEmpty) return;
    final state = ref.read(platypusProvider);
    final ttsConfig = widget.node.ttsEngineConfig;
    final rate = ttsConfig.speechRate *
        state.profile.ttsSpeedMultiplier *
        (slow ? 0.65 : 1.0);
    final status = await NativeTtsService.instance.speak(
      text,
      locale: ttsConfig.locale,
      speechRate: rate,
      pitch: ttsConfig.pitch,
      queue: queue,
    );
    if (mounted &&
        (status == TtsVoiceStatus.missingData ||
            status == TtsVoiceStatus.unsupported)) {
      ScaffoldMessenger.of(context)
        ..clearSnackBars()
        ..showSnackBar(
          SnackBar(
            content: Text(
              'Android TTS voice for ${ttsConfig.locale} is missing on this device.',
            ),
            action: SnackBarAction(
              label: 'Install Voice',
              onPressed: () => NativeTtsService.instance.openInstallTtsData(),
            ),
          ),
        );
    }
  }

  void _scrollToBottom() {
    WidgetsBinding.instance.addPostFrameCallback((_) {
      if (!mounted || !_scrollController.hasClients) return;
      _scrollController.animateTo(
        _scrollController.position.maxScrollExtent + 120,
        duration: const Duration(milliseconds: 240),
        curve: Curves.easeOutCubic,
      );
    });
  }

  double get _accuracyRate {
    if (_turnsAnswered == 0) return 1.0;
    return (_firstTryCorrectTurns / _turnsAnswered).clamp(0.0, 1.0);
  }

  void _handleOptionTap(ChatOption option) {
    if (_isPartnerTyping || _isFinished) return;
    final turnId = _currentTurnId;
    if (turnId == null) return;

    if (!option.isCorrect) {
      if (_wrongOptionIds.contains(option.id)) return;
      setState(() {
        _wrongOptionIds.add(option.id);
        _firstTryFailedTurns.add(turnId);
        _wrongFeedback = (option.feedback != null &&
                option.feedback!.trim().isNotEmpty)
            ? option.feedback!
            : 'That reply does not fit this situation. Try another option.';
      });
      _scrollToBottom();
      return;
    }

    // Valid reply selected (supports multiple correct options & branching!).
    final currentTurn = _chat.turns[turnId];
    final validCount = currentTurn?.options.where((o) => o.isCorrect).length ?? 1;
    final wasFirstTry = !_firstTryFailedTurns.contains(turnId);

    String? note = option.feedback?.trim();
    if (validCount > 1 && (note == null || note.isEmpty)) {
      note = 'Multiple replies work here — your reply opened this branch.';
    }

    setState(() {
      _turnsAnswered++;
      if (wasFirstTry) _firstTryCorrectTurns++;
      _wrongFeedback = null;
      _wrongOptionIds.clear();
      _shuffledOptions = const [];
      _thread.add(
        _ThreadEntry(
          isUser: true,
          text: option.text,
          kana: option.kana,
          romaji: option.romaji,
          translation: option.translation,
          note: note,
          branchLabel: option.branchLabel,
        ),
      );
      _isPartnerTyping = true;
    });
    _speak(option.speechText);
    _scrollToBottom();

    final nextId = option.nextTurnId;
    final nextTurn = nextId != null ? _chat.turns[nextId] : null;

    _typingTimer?.cancel();
    _typingTimer = Timer(const Duration(milliseconds: 360), () {
      if (!mounted) return;
      if (nextTurn == null) {
        setState(() {
          _isPartnerTyping = false;
          _isFinished = true;
        });
        _finishConversation();
        return;
      }

      setState(() {
        _isPartnerTyping = false;
        _currentTurnId = nextId;
        _appendTurnMessages(nextTurn);
        if (nextTurn.isEnd || nextTurn.options.isEmpty) {
          _isFinished = true;
          _shuffledOptions = const [];
        } else {
          _prepareOptionsForTurn(nextTurn);
        }
      });
      _maybeAutoSpeakTurn(nextTurn, queueAfterCurrent: true);
      _scrollToBottom();
      if (_isFinished) {
        _finishConversation();
      }
    });
  }

  Future<void> _finishConversation() async {
    if (_didRecordCompletion || _isSaving) return;
    _didRecordCompletion = true;
    _stopwatch.stop();
    setState(() => _isSaving = true);

    final controller = ref.read(platypusProvider.notifier);
    if (widget.onGateTestCompleted != null) {
      await widget.onGateTestCompleted!(_accuracyRate);
      if (mounted) setState(() => _isSaving = false);
      return;
    }

    if (widget.isFsrsReview) {
      await controller.completeReviewForNode(
        node: widget.node,
        accuracyRate: _accuracyRate,
      );
      if (mounted) setState(() => _isSaving = false);
      return;
    }

    final outcome = await controller.completeLesson(
      node: widget.node,
      lesson: widget.lesson,
      accuracyRate: _accuracyRate,
      durationSeconds: math.max(1, _stopwatch.elapsed.inSeconds),
    );
    if (mounted) {
      setState(() {
        _isSaving = false;
        _completionOutcome = outcome;
      });
      _scrollToBottom();
    }
  }

  CourseLesson? _findNextLesson() {
    final idx = widget.node.lessons
        .indexWhere((l) => l.lessonNumber == widget.lesson.lessonNumber);
    if (idx < 0 || idx + 1 >= widget.node.lessons.length) return null;
    final next = widget.node.lessons[idx + 1];
    return next.isConversationChat ? next : null;
  }

  @override
  Widget build(BuildContext context) {
    final state = ref.watch(platypusProvider);
    final adapter = state.activeAdapter;
    if (adapter == null) {
      return const Scaffold(body: Center(child: CircularProgressIndicator()));
    }

    final currentTurn =
        _currentTurnId != null ? _chat.turns[_currentTurnId!] : null;
    final avatarChar = (_chat.partnerAvatar != null &&
            _chat.partnerAvatar!.trim().isNotEmpty)
        ? _chat.partnerAvatar!.trim()
        : (_chat.partnerName.isNotEmpty ? _chat.partnerName[0] : '?');
    final showSubtext = state.profile.showSubtext;
    final nextLesson = _findNextLesson();

    return Scaffold(
      body: SafeArea(
        child: Column(
          children: [
            // Messenger-style Top Bar
            Container(
              padding: const EdgeInsets.fromLTRB(8, 10, 14, 10),
              decoration: const BoxDecoration(
                color: PlatypusTheme.surfaceCard,
                border: Border(
                  bottom: BorderSide(color: PlatypusTheme.borderCrisp),
                ),
              ),
              child: Row(
                children: [
                  IconButton(
                    icon: const Icon(Icons.close_rounded),
                    onPressed: () => Navigator.of(context).pop(),
                  ),
                  Container(
                    width: 38,
                    height: 38,
                    alignment: Alignment.center,
                    decoration: BoxDecoration(
                      color: PlatypusTheme.brandTealSoft,
                      shape: BoxShape.circle,
                      border: Border.all(
                        color: PlatypusTheme.brandTeal,
                        width: 1.4,
                      ),
                    ),
                    child: Text(
                      avatarChar,
                      style: const TextStyle(
                        fontSize: 15,
                        fontWeight: FontWeight.w800,
                        color: PlatypusTheme.brandTeal,
                      ),
                    ),
                  ),
                  const SizedBox(width: 10),
                  Expanded(
                    child: Column(
                      crossAxisAlignment: CrossAxisAlignment.start,
                      children: [
                        Text(
                          _chat.partnerName,
                          maxLines: 1,
                          overflow: TextOverflow.ellipsis,
                          style: const TextStyle(
                            fontSize: 15,
                            fontWeight: FontWeight.w800,
                            color: PlatypusTheme.textPrimary,
                          ),
                        ),
                        const SizedBox(height: 1),
                        Text(
                          _isPartnerTyping
                              ? 'Typing...'
                              : (_chat.partnerRole?.isNotEmpty == true
                                  ? '${_chat.partnerRole} • ${_chat.topic}'
                                  : _chat.topic),
                          maxLines: 1,
                          overflow: TextOverflow.ellipsis,
                          style: TextStyle(
                            fontSize: 11.5,
                            fontWeight: _isPartnerTyping
                                ? FontWeight.w700
                                : FontWeight.w500,
                            color: _isPartnerTyping
                                ? PlatypusTheme.brandTeal
                                : PlatypusTheme.textSecondary,
                          ),
                        ),
                      ],
                    ),
                  ),
                  if (widget.node.latinSubtextConfig.supportsRomajiRubyOverlay)
                    InkWell(
                      onTap: () => ref
                          .read(platypusProvider.notifier)
                          .updatePreferences(showSubtext: !showSubtext),
                      borderRadius: BorderRadius.circular(8),
                      child: Container(
                        padding: const EdgeInsets.symmetric(
                          horizontal: 8,
                          vertical: 5,
                        ),
                        decoration: BoxDecoration(
                          color: showSubtext
                              ? PlatypusTheme.brandTealSoft
                              : PlatypusTheme.surfaceElevated,
                          borderRadius: BorderRadius.circular(8),
                          border: Border.all(
                            color: showSubtext
                                ? PlatypusTheme.brandTeal
                                : PlatypusTheme.borderCrisp,
                          ),
                        ),
                        child: Text(
                          adapter.subtextToggleLabel,
                          style: TextStyle(
                            fontSize: 11,
                            fontWeight: FontWeight.w700,
                            color: showSubtext
                                ? PlatypusTheme.brandTeal
                                : PlatypusTheme.textMuted,
                          ),
                        ),
                      ),
                    ),
                ],
              ),
            ),

            // Message Thread
            Expanded(
              child: ListView(
                controller: _scrollController,
                padding: const EdgeInsets.fromLTRB(16, 14, 16, 20),
                children: [
                  // Context header pill
                  Center(
                    child: Container(
                      margin: const EdgeInsets.only(bottom: 16),
                      padding: const EdgeInsets.symmetric(
                        horizontal: 14,
                        vertical: 10,
                      ),
                      decoration: BoxDecoration(
                        color: PlatypusTheme.surfaceInset,
                        borderRadius: BorderRadius.circular(14),
                        border: Border.all(color: PlatypusTheme.borderCrisp),
                      ),
                      child: Column(
                        children: [
                          Text(
                            'CHAT ${widget.lesson.lessonNumber} OF ${widget.node.lessons.length} • ${_chat.topic.toUpperCase()}',
                            textAlign: TextAlign.center,
                            style: const TextStyle(
                              fontFamily: 'monospace',
                              fontSize: 10,
                              fontWeight: FontWeight.w800,
                              letterSpacing: 0.8,
                              color: PlatypusTheme.brandTeal,
                            ),
                          ),
                          if (_chat.scenario.isNotEmpty) ...[
                            const SizedBox(height: 4),
                            Text(
                              _chat.scenario,
                              textAlign: TextAlign.center,
                              style: const TextStyle(
                                fontSize: 12.5,
                                color: PlatypusTheme.textSecondary,
                                height: 1.35,
                              ),
                            ),
                          ],
                        ],
                      ),
                    ),
                  ),

                  for (var i = 0; i < _thread.length; i++)
                    _ChatBubble(
                      index: i,
                      entry: _thread[i],
                      avatarChar: avatarChar,
                      node: widget.node,
                      adapter: adapter,
                      showSubtext: showSubtext,
                      showTranslation: _revealedTranslations.contains(i),
                      onToggleTranslation: () {
                        setState(() {
                          if (_revealedTranslations.contains(i)) {
                            _revealedTranslations.remove(i);
                          } else {
                            _revealedTranslations.add(i);
                          }
                        });
                      },
                      onSpeak: () => _speak(_thread[i].speechText),
                      onSpeakSlow: () =>
                          _speak(_thread[i].speechText, slow: true),
                    ),

                  if (_isPartnerTyping) _TypingBubble(avatarChar: avatarChar),

                  if (_isFinished) ...[
                    const SizedBox(height: 12),
                    _ChatSummaryCard(
                      summaryText: currentTurn?.endSummary ??
                          'Conversation complete! Try another branch next time.',
                      turnsAnswered: _turnsAnswered,
                      accuracyRate: _accuracyRate,
                      xpEarned: widget.lesson.xpReward,
                      totalEndings: _chat.totalEndings,
                      earnedActiveDay:
                          _completionOutcome?.earnedActiveDayToday ?? false,
                      isSaving: _isSaving,
                      hasNextChat: nextLesson != null,
                      onReplay: () => setState(_startConversation),
                      onNextChat: nextLesson == null
                          ? null
                          : () {
                              Navigator.of(context).pushReplacement(
                                MaterialPageRoute<void>(
                                  builder: (_) => ChatConversationScreen(
                                    node: widget.node,
                                    lesson: nextLesson,
                                  ),
                                ),
                              );
                            },
                      onDone: () => Navigator.of(context).pop(),
                    ),
                  ],
                ],
              ),
            ),

            // Bottom Reply Composer Tray
            if (!_isFinished && !_isPartnerTyping && currentTurn != null)
              Container(
                width: double.infinity,
                padding: const EdgeInsets.fromLTRB(14, 12, 14, 14),
                decoration: const BoxDecoration(
                  color: PlatypusTheme.surfaceCard,
                  border: Border(
                    top: BorderSide(color: PlatypusTheme.borderCrisp),
                  ),
                ),
                child: Column(
                  mainAxisSize: MainAxisSize.min,
                  crossAxisAlignment: CrossAxisAlignment.stretch,
                  children: [
                    if (_wrongFeedback != null)
                      Container(
                        margin: const EdgeInsets.only(bottom: 10),
                        padding: const EdgeInsets.symmetric(
                          horizontal: 12,
                          vertical: 9,
                        ),
                        decoration: BoxDecoration(
                          color: PlatypusTheme.errorBg,
                          borderRadius: BorderRadius.circular(12),
                          border: Border.all(color: PlatypusTheme.errorBrick),
                        ),
                        child: Row(
                          crossAxisAlignment: CrossAxisAlignment.start,
                          children: [
                            const Icon(
                              Icons.info_outline_rounded,
                              size: 16,
                              color: PlatypusTheme.errorBrick,
                            ),
                            const SizedBox(width: 8),
                            Expanded(
                              child: Text(
                                _wrongFeedback!,
                                style: const TextStyle(
                                  fontSize: 12.5,
                                  color: PlatypusTheme.textPrimary,
                                  height: 1.35,
                                ),
                              ),
                            ),
                          ],
                        ),
                      ),
                    if (currentTurn.prompt != null &&
                        currentTurn.prompt!.isNotEmpty) ...[
                      Text(
                        currentTurn.prompt!,
                        style: const TextStyle(
                          fontSize: 12.5,
                          fontWeight: FontWeight.w700,
                          color: PlatypusTheme.textSecondary,
                        ),
                      ),
                      const SizedBox(height: 8),
                    ],
                    ConstrainedBox(
                      constraints: const BoxConstraints(maxHeight: 260),
                      child: SingleChildScrollView(
                        child: Column(
                          children: [
                            for (final opt in _shuffledOptions)
                              Padding(
                                padding: const EdgeInsets.only(bottom: 8),
                                child: _ReplyOptionTile(
                                  option: opt,
                                  node: widget.node,
                                  adapter: adapter,
                                  showSubtext: showSubtext,
                                  markedWrong: _wrongOptionIds.contains(opt.id),
                                  hintHighlight: _wrongOptionIds.length >= 2 &&
                                      opt.isCorrect,
                                  onTap: () => _handleOptionTap(opt),
                                  onSpeak: () => _speak(opt.speechText),
                                ),
                              ),
                          ],
                        ),
                      ),
                    ),
                  ],
                ),
              ),
          ],
        ),
      ),
    );
  }
}

class _ChatBubble extends StatelessWidget {
  const _ChatBubble({
    required this.index,
    required this.entry,
    required this.avatarChar,
    required this.node,
    required this.adapter,
    required this.showSubtext,
    required this.showTranslation,
    required this.onToggleTranslation,
    required this.onSpeak,
    required this.onSpeakSlow,
  });

  final int index;
  final _ThreadEntry entry;
  final String avatarChar;
  final CourseNode node;
  final LanguageAdapter adapter;
  final bool showSubtext;
  final bool showTranslation;
  final VoidCallback onToggleTranslation;
  final VoidCallback onSpeak;
  final VoidCallback onSpeakSlow;

  @override
  Widget build(BuildContext context) {
    final isUser = entry.isUser;
    final bubbleColor =
        isUser ? PlatypusTheme.brandTealSoft : PlatypusTheme.surfaceCard;
    final borderColor =
        isUser ? PlatypusTheme.brandTeal : PlatypusTheme.borderCrisp;
    final radius = BorderRadius.only(
      topLeft: const Radius.circular(16),
      topRight: const Radius.circular(16),
      bottomLeft: Radius.circular(isUser ? 16 : 4),
      bottomRight: Radius.circular(isUser ? 4 : 16),
    );

    final bubble = ConstrainedBox(
      constraints: const BoxConstraints(maxWidth: 290),
      child: Container(
        padding: const EdgeInsets.fromLTRB(13, 10, 13, 9),
        decoration: BoxDecoration(
          color: bubbleColor,
          borderRadius: radius,
          border: Border.all(color: borderColor, width: 1.15),
        ),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            RubyAnnotatedText(
              text: entry.text,
              adapter: adapter,
              node: node,
              showSubtext: showSubtext,
              textStyle: const TextStyle(
                fontSize: 16,
                fontWeight: FontWeight.w700,
                color: PlatypusTheme.textPrimary,
                height: 1.4,
              ),
            ),
            if (showTranslation &&
                entry.translation != null &&
                entry.translation!.isNotEmpty) ...[
              const SizedBox(height: 6),
              Container(
                padding: const EdgeInsets.only(top: 5),
                decoration: const BoxDecoration(
                  border: Border(
                    top: BorderSide(color: PlatypusTheme.borderCrisp, width: 0.8),
                  ),
                ),
                child: Text(
                  entry.translation!,
                  style: const TextStyle(
                    fontSize: 12.5,
                    color: PlatypusTheme.textSecondary,
                    height: 1.3,
                  ),
                ),
              ),
            ],
            const SizedBox(height: 6),
            Row(
              mainAxisSize: MainAxisSize.min,
              children: [
                InkWell(
                  onTap: onSpeak,
                  onLongPress: onSpeakSlow,
                  borderRadius: BorderRadius.circular(6),
                  child: const Padding(
                    padding: EdgeInsets.all(2),
                    child: Icon(
                      Icons.volume_up_rounded,
                      size: 16,
                      color: PlatypusTheme.brandTeal,
                    ),
                  ),
                ),
                if (entry.translation != null &&
                    entry.translation!.isNotEmpty) ...[
                  const SizedBox(width: 10),
                  InkWell(
                    key: Key('chat_translate_$index'),
                    onTap: onToggleTranslation,
                    borderRadius: BorderRadius.circular(6),
                    child: Text(
                      showTranslation ? 'Hide EN' : 'Translate',
                      style: const TextStyle(
                        fontSize: 11,
                        fontWeight: FontWeight.w700,
                        color: PlatypusTheme.textMuted,
                      ),
                    ),
                  ),
                ],
                if (isUser) ...[
                  const SizedBox(width: 10),
                  const Icon(
                    Icons.done_all_rounded,
                    size: 14,
                    color: PlatypusTheme.activeDaysSage,
                  ),
                ],
              ],
            ),
          ],
        ),
      ),
    );

    return Padding(
      padding: const EdgeInsets.only(bottom: 10),
      child: Column(
        crossAxisAlignment:
            isUser ? CrossAxisAlignment.end : CrossAxisAlignment.start,
        children: [
          Row(
            mainAxisAlignment:
                isUser ? MainAxisAlignment.end : MainAxisAlignment.start,
            crossAxisAlignment: CrossAxisAlignment.end,
            children: [
              if (!isUser) ...[
                Container(
                  width: 28,
                  height: 28,
                  margin: const EdgeInsets.only(right: 8, bottom: 2),
                  alignment: Alignment.center,
                  decoration: BoxDecoration(
                    color: PlatypusTheme.surfaceElevated,
                    shape: BoxShape.circle,
                    border: Border.all(color: PlatypusTheme.borderCrisp),
                  ),
                  child: Text(
                    avatarChar,
                    style: const TextStyle(
                      fontSize: 11,
                      fontWeight: FontWeight.w800,
                      color: PlatypusTheme.textSecondary,
                    ),
                  ),
                ),
              ],
              Flexible(child: bubble),
            ],
          ),
          if (isUser && (entry.note != null && entry.note!.isNotEmpty))
            Padding(
              padding: const EdgeInsets.only(top: 4, right: 4, left: 40),
              child: Container(
                padding:
                    const EdgeInsets.symmetric(horizontal: 9, vertical: 4),
                decoration: BoxDecoration(
                  color: PlatypusTheme.surfaceInset,
                  borderRadius: BorderRadius.circular(8),
                  border: Border.all(color: PlatypusTheme.borderCrisp),
                ),
                child: Text(
                  entry.branchLabel != null && entry.branchLabel!.isNotEmpty
                      ? '✓ ${entry.branchLabel}: ${entry.note!}'
                      : '✓ ${entry.note!}',
                  textAlign: TextAlign.right,
                  style: const TextStyle(
                    fontSize: 11,
                    color: PlatypusTheme.activeDaysSage,
                    height: 1.25,
                  ),
                ),
              ),
            ),
        ],
      ),
    );
  }
}

class _TypingBubble extends StatelessWidget {
  const _TypingBubble({required this.avatarChar});

  final String avatarChar;

  @override
  Widget build(BuildContext context) {
    return Padding(
      padding: const EdgeInsets.only(bottom: 10),
      child: Row(
        crossAxisAlignment: CrossAxisAlignment.end,
        children: [
          Container(
            width: 28,
            height: 28,
            margin: const EdgeInsets.only(right: 8, bottom: 2),
            alignment: Alignment.center,
            decoration: BoxDecoration(
              color: PlatypusTheme.surfaceElevated,
              shape: BoxShape.circle,
              border: Border.all(color: PlatypusTheme.borderCrisp),
            ),
            child: Text(
              avatarChar,
              style: const TextStyle(
                fontSize: 11,
                fontWeight: FontWeight.w800,
                color: PlatypusTheme.textSecondary,
              ),
            ),
          ),
          Container(
            padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 10),
            decoration: BoxDecoration(
              color: PlatypusTheme.surfaceCard,
              borderRadius: const BorderRadius.only(
                topLeft: Radius.circular(16),
                topRight: Radius.circular(16),
                bottomRight: Radius.circular(16),
                bottomLeft: Radius.circular(4),
              ),
              border: Border.all(color: PlatypusTheme.borderCrisp),
            ),
            child: const Text(
              '• • •',
              style: TextStyle(
                fontSize: 14,
                fontWeight: FontWeight.w800,
                letterSpacing: 2,
                color: PlatypusTheme.textMuted,
              ),
            ),
          ),
        ],
      ),
    );
  }
}

class _ReplyOptionTile extends StatelessWidget {
  const _ReplyOptionTile({
    required this.option,
    required this.node,
    required this.adapter,
    required this.showSubtext,
    required this.markedWrong,
    required this.hintHighlight,
    required this.onTap,
    required this.onSpeak,
  });

  final ChatOption option;
  final CourseNode node;
  final LanguageAdapter adapter;
  final bool showSubtext;
  final bool markedWrong;
  final bool hintHighlight;
  final VoidCallback onTap;
  final VoidCallback onSpeak;

  @override
  Widget build(BuildContext context) {
    final bg = markedWrong
        ? PlatypusTheme.errorBg
        : hintHighlight
            ? PlatypusTheme.brandTealSoft
            : PlatypusTheme.surfaceElevated;
    final border = markedWrong
        ? PlatypusTheme.errorBrick
        : hintHighlight
            ? PlatypusTheme.brandTeal
            : PlatypusTheme.borderCrisp;

    return Opacity(
      opacity: markedWrong ? 0.6 : 1.0,
      child: TactileCard(
        key: Key('chat_opt_${option.id}'),
        padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 11),
        radius: 14,
        color: bg,
        borderColor: border,
        onTap: markedWrong ? null : onTap,
        child: Row(
          children: [
            Expanded(
              child: RubyAnnotatedText(
                text: option.text,
                adapter: adapter,
                node: node,
                showSubtext: showSubtext,
                textStyle: const TextStyle(
                  fontSize: 14.5,
                  fontWeight: FontWeight.w700,
                  color: PlatypusTheme.textPrimary,
                  height: 1.35,
                ),
              ),
            ),
            const SizedBox(width: 8),
            if (markedWrong)
              const Icon(
                Icons.close_rounded,
                size: 18,
                color: PlatypusTheme.errorBrick,
              )
            else
              InkWell(
                onTap: onSpeak,
                borderRadius: BorderRadius.circular(18),
                child: const Padding(
                  padding: EdgeInsets.all(4),
                  child: Icon(
                    Icons.volume_up_rounded,
                    size: 18,
                    color: PlatypusTheme.textMuted,
                  ),
                ),
              ),
          ],
        ),
      ),
    );
  }
}

class _ChatSummaryCard extends StatelessWidget {
  const _ChatSummaryCard({
    required this.summaryText,
    required this.turnsAnswered,
    required this.accuracyRate,
    required this.xpEarned,
    required this.totalEndings,
    required this.earnedActiveDay,
    required this.isSaving,
    required this.hasNextChat,
    required this.onReplay,
    required this.onNextChat,
    required this.onDone,
  });

  final String summaryText;
  final int turnsAnswered;
  final double accuracyRate;
  final int xpEarned;
  final int totalEndings;
  final bool earnedActiveDay;
  final bool isSaving;
  final bool hasNextChat;
  final VoidCallback onReplay;
  final VoidCallback? onNextChat;
  final VoidCallback onDone;

  @override
  Widget build(BuildContext context) {
    final pct = (accuracyRate * 100).round();
    return TactileCard(
      padding: const EdgeInsets.all(16),
      color: PlatypusTheme.surfaceCard,
      borderColor: PlatypusTheme.brandTeal,
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.stretch,
        children: [
          Row(
            children: [
              Container(
                padding: const EdgeInsets.all(8),
                decoration: BoxDecoration(
                  color: PlatypusTheme.brandTealSoft,
                  borderRadius: BorderRadius.circular(12),
                  border: Border.all(color: PlatypusTheme.brandTeal),
                ),
                child: const Icon(
                  Icons.forum_rounded,
                  size: 18,
                  color: PlatypusTheme.brandTeal,
                ),
              ),
              const SizedBox(width: 10),
              const Expanded(
                child: Text(
                  'Conversation Complete',
                  style: TextStyle(
                    fontSize: 16,
                    fontWeight: FontWeight.w800,
                    color: PlatypusTheme.textPrimary,
                  ),
                ),
              ),
            ],
          ),
          const SizedBox(height: 10),
          Text(
            summaryText,
            style: const TextStyle(
              fontSize: 13,
              color: PlatypusTheme.textSecondary,
              height: 1.35,
            ),
          ),
          const SizedBox(height: 12),
          Row(
            children: [
              _StatChip(label: 'TURNS', value: '$turnsAnswered'),
              const SizedBox(width: 8),
              _StatChip(label: 'ACCURACY', value: '$pct%'),
              const SizedBox(width: 8),
              _StatChip(label: 'XP', value: '+$xpEarned'),
            ],
          ),
          if (earnedActiveDay) ...[
            const SizedBox(height: 10),
            Container(
              padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 6),
              decoration: BoxDecoration(
                color: PlatypusTheme.activeDaysBg,
                borderRadius: BorderRadius.circular(10),
                border: Border.all(color: PlatypusTheme.activeDaysBorder),
              ),
              child: const Text(
                'Active Learning Day counted!',
                textAlign: TextAlign.center,
                style: TextStyle(
                  fontSize: 12,
                  fontWeight: FontWeight.w700,
                  color: PlatypusTheme.activeDaysSage,
                ),
              ),
            ),
          ],
          const SizedBox(height: 14),
          if (isSaving)
            const Center(
              child: Padding(
                padding: EdgeInsets.all(6),
                child: CircularProgressIndicator(),
              ),
            )
          else ...[
            if (hasNextChat && onNextChat != null) ...[
              TactileButton(
                label: 'Next Conversation',
                icon: Icons.arrow_forward_rounded,
                onPressed: onNextChat,
              ),
              const SizedBox(height: 8),
            ] else ...[
              TactileButton(
                label: 'Done',
                icon: Icons.check_rounded,
                onPressed: onDone,
              ),
              const SizedBox(height: 8),
            ],
            Row(
              children: [
                Expanded(
                  child: TactileButton(
                    label: totalEndings > 1 ? 'Try Another Branch' : 'Replay',
                    icon: Icons.replay_rounded,
                    backgroundColor: PlatypusTheme.surfaceElevated,
                    bevelColor: PlatypusTheme.bevelDark,
                    borderColor: PlatypusTheme.borderCrisp,
                    height: 42,
                    onPressed: onReplay,
                  ),
                ),
                if (hasNextChat) ...[
                  const SizedBox(width: 8),
                  Expanded(
                    child: TactileButton(
                      label: 'Back to Path',
                      backgroundColor: PlatypusTheme.surfaceElevated,
                      bevelColor: PlatypusTheme.bevelDark,
                      borderColor: PlatypusTheme.borderCrisp,
                      height: 42,
                      onPressed: onDone,
                    ),
                  ),
                ],
              ],
            ),
          ],
        ],
      ),
    );
  }
}

class _StatChip extends StatelessWidget {
  const _StatChip({required this.label, required this.value});

  final String label;
  final String value;

  @override
  Widget build(BuildContext context) {
    return Expanded(
      child: Container(
        padding: const EdgeInsets.symmetric(vertical: 8),
        decoration: BoxDecoration(
          color: PlatypusTheme.surfaceInset,
          borderRadius: BorderRadius.circular(10),
          border: Border.all(color: PlatypusTheme.borderCrisp),
        ),
        child: Column(
          children: [
            Text(
              value,
              style: const TextStyle(
                fontSize: 15,
                fontWeight: FontWeight.w800,
                color: PlatypusTheme.textPrimary,
              ),
            ),
            const SizedBox(height: 2),
            Text(
              label,
              style: const TextStyle(
                fontFamily: 'monospace',
                fontSize: 9.5,
                fontWeight: FontWeight.w700,
                color: PlatypusTheme.textMuted,
              ),
            ),
          ],
        ),
      ),
    );
  }
}
