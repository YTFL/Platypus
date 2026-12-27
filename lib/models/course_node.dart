import 'course_manifest.dart';

/// Models for `node_*.json` (`3.0.0-hive` curriculum node files).
class NodePacing {
  const NodePacing({
    required this.pedagogicalFocus,
    required this.estimatedCompletionMinutes,
    required this.baseXpReward,
    required this.masteryThresholdReps,
    required this.reviewIntervalsHours,
  });

  factory NodePacing.fromJson(Map<String, dynamic> json) {
    final rawIntervals =
        json['review_intervals_hours'] as List<dynamic>? ?? const [];
    return NodePacing(
      pedagogicalFocus: json['pedagogical_focus'] as String? ?? '',
      estimatedCompletionMinutes:
          (json['estimated_completion_minutes'] as num?)?.toInt() ?? 0,
      baseXpReward: (json['base_xp_reward'] as num?)?.toInt() ?? 0,
      masteryThresholdReps:
          (json['mastery_threshold_reps'] as num?)?.toInt() ?? 0,
      reviewIntervalsHours:
          rawIntervals.map((e) => (e as num).toInt()).toList(growable: false),
    );
  }

  final String pedagogicalFocus;
  final int estimatedCompletionMinutes;
  final int baseXpReward;
  final int masteryThresholdReps;
  final List<int> reviewIntervalsHours;
}

class GrammarSummary {
  const GrammarSummary({
    required this.ruleId,
    required this.name,
    required this.syntaxPattern,
    required this.explanation,
    required this.particleMechanics,
  });

  factory GrammarSummary.fromJson(Map<String, dynamic> json) {
    return GrammarSummary(
      ruleId: json['rule_id'] as String? ?? '',
      name: json['name'] as String? ?? '',
      syntaxPattern: json['syntax_pattern'] as String? ?? '',
      explanation: json['explanation'] as String? ?? '',
      particleMechanics: json['particle_mechanics'] as String? ?? '',
    );
  }

  final String ruleId;
  final String name;
  final String syntaxPattern;
  final String explanation;
  final String particleMechanics;
}

class CoreVocabItem {
  const CoreVocabItem({
    required this.vocabId,
    required this.surfaceText,
    required this.kanji,
    required this.romaji,
    required this.english,
    required this.partOfSpeech,
    required this.pitchAccent,
  });

  factory CoreVocabItem.fromJson(Map<String, dynamic> json) {
    return CoreVocabItem(
      vocabId: json['vocab_id'] as String,
      surfaceText: json['surface_text'] as String,
      kanji: json['kanji'] as String?,
      romaji: json['romaji'] as String? ?? '',
      english: json['english'] as String? ?? '',
      partOfSpeech: json['part_of_speech'] as String? ?? '',
      pitchAccent: json['pitch_accent'] as String? ?? '',
    );
  }

  final String vocabId;
  final String surfaceText;
  final String? kanji;
  final String romaji;
  final String english;
  final String partOfSpeech;
  final String pitchAccent;
}

class UnlockedCompoundWord {
  const UnlockedCompoundWord({
    required this.vocabId,
    required this.kanji,
    required this.kana,
    required this.romaji,
    required this.english,
  });

  factory UnlockedCompoundWord.fromJson(Map<String, dynamic> json) {
    return UnlockedCompoundWord(
      vocabId: json['vocab_id'] as String,
      kanji: json['kanji'] as String,
      kana: json['kana'] as String,
      romaji: json['romaji'] as String,
      english: json['english'] as String,
    );
  }

  final String vocabId;
  final String kanji;
  final String kana;
  final String romaji;
  final String english;
}

class LockedFutureVariant {
  const LockedFutureVariant({
    required this.variantId,
    required this.readingKana,
    required this.readingRomaji,
    required this.readingType,
    required this.unlocksAtNode,
  });

  factory LockedFutureVariant.fromJson(Map<String, dynamic> json) {
    return LockedFutureVariant(
      variantId: json['variant_id'] as String,
      readingKana: json['reading_kana'] as String,
      readingRomaji: json['reading_romaji'] as String,
      readingType: json['reading_type'] as String,
      unlocksAtNode: json['unlocks_at_node'] as String,
    );
  }

  final String variantId;
  final String readingKana;
  final String readingRomaji;
  final String readingType;
  final String unlocksAtNode;
}

class StudioExerciseAllocation {
  const StudioExerciseAllocation({
    required this.totalExercises,
    required this.strokeWritingExercises,
    required this.recognitionAndUsageExercises,
  });

  factory StudioExerciseAllocation.fromJson(Map<String, dynamic> json) {
    return StudioExerciseAllocation(
      totalExercises: (json['total_exercises'] as num?)?.toInt() ?? 0,
      strokeWritingExercises:
          (json['stroke_writing_exercises'] as num?)?.toInt() ?? 0,
      recognitionAndUsageExercises:
          (json['recognition_and_usage_exercises'] as num?)?.toInt() ?? 0,
    );
  }

  final int totalExercises;
  final int strokeWritingExercises;
  final int recognitionAndUsageExercises;
}

class KanjiVariant {
  const KanjiVariant({
    required this.kanjiId,
    required this.kanjiChar,
    required this.strokeCount,
    required this.radical,
    required this.unlockNodeId,
    required this.variantId,
    required this.readingType,
    required this.readingKana,
    required this.readingRomaji,
    required this.variantMeaning,
    required this.unlockedCompoundWords,
    required this.lockedFutureVariants,
    required this.studioExerciseAllocation,
  });

  factory KanjiVariant.fromJson(Map<String, dynamic> json) {
    final rawCompounds =
        json['unlocked_compound_words'] as List<dynamic>? ?? const [];
    final rawLocked =
        json['locked_future_variants'] as List<dynamic>? ?? const [];
    return KanjiVariant(
      kanjiId: json['kanji_id'] as String,
      kanjiChar: json['kanji_char'] as String,
      strokeCount: (json['stroke_count'] as num).toInt(),
      radical: json['radical'] as String,
      unlockNodeId: json['unlock_node_id'] as String,
      variantId: json['variant_id'] as String,
      readingType: json['reading_type'] as String,
      readingKana: json['reading_kana'] as String,
      readingRomaji: json['reading_romaji'] as String,
      variantMeaning: json['variant_meaning'] as String,
      unlockedCompoundWords: rawCompounds
          .map((e) => UnlockedCompoundWord.fromJson(e as Map<String, dynamic>))
          .toList(growable: false),
      lockedFutureVariants: rawLocked
          .map((e) => LockedFutureVariant.fromJson(e as Map<String, dynamic>))
          .toList(growable: false),
      studioExerciseAllocation: StudioExerciseAllocation.fromJson(
        json['studio_exercise_allocation'] as Map<String, dynamic>? ??
            const {},
      ),
    );
  }

  final String kanjiId;
  final String kanjiChar;
  final int strokeCount;
  final String radical;
  final String unlockNodeId;
  final String variantId;
  final String readingType;
  final String readingKana;
  final String readingRomaji;
  final String variantMeaning;
  final List<UnlockedCompoundWord> unlockedCompoundWords;
  final List<LockedFutureVariant> lockedFutureVariants;
  final StudioExerciseAllocation studioExerciseAllocation;
}

class ScreenMistakePolicy {
  const ScreenMistakePolicy({
    required this.maxStrikesBeforeSolution,
    required this.countsTowardAccuracyAfterSolution,
  });

  factory ScreenMistakePolicy.fromJson(Map<String, dynamic> json) {
    return ScreenMistakePolicy(
      maxStrikesBeforeSolution:
          (json['max_strikes_before_solution'] as num?)?.toInt() ?? 3,
      countsTowardAccuracyAfterSolution:
          json['counts_toward_accuracy_after_solution'] as bool? ?? false,
    );
  }

  final int maxStrikesBeforeSolution;
  final bool countsTowardAccuracyAfterSolution;
}

class MistakeLoopConfig {
  const MistakeLoopConfig({
    required this.requeueOnError,
    required this.showDiagnosticOnStrikes1And2,
    required this.showHintOnStrikes1And2,
    required this.solutionRevealStrikeThreshold,
    required this.requeueAfterSolutionReveal,
    required this.incrementWordAccuracyIfRevealed,
  });

  factory MistakeLoopConfig.fromJson(Map<String, dynamic> json) {
    return MistakeLoopConfig(
      requeueOnError: json['requeue_on_error'] as bool? ?? true,
      showDiagnosticOnStrikes1And2:
          json['show_diagnostic_explanation_on_strike_1_and_2'] as bool? ??
              true,
      showHintOnStrikes1And2:
          json['show_hint_on_strike_1_and_2'] as bool? ?? true,
      solutionRevealStrikeThreshold:
          (json['solution_reveal_strike_threshold'] as num?)?.toInt() ?? 3,
      requeueAfterSolutionReveal:
          json['requeue_after_solution_reveal'] as bool? ?? true,
      incrementWordAccuracyIfRevealed:
          json['increment_word_accuracy_if_solution_revealed'] as bool? ??
              false,
    );
  }

  final bool requeueOnError;
  final bool showDiagnosticOnStrikes1And2;
  final bool showHintOnStrikes1And2;
  final int solutionRevealStrikeThreshold;
  final bool requeueAfterSolutionReveal;
  final bool incrementWordAccuracyIfRevealed;
}

class WordBankToken {
  const WordBankToken({required this.id, required this.text});

  factory WordBankToken.fromJson(Map<String, dynamic> json) {
    return WordBankToken(
      id: json['id'] as String,
      text: json['text'] as String,
    );
  }

  final String id;
  final String text;
}

class MatchPairItem {
  const MatchPairItem({
    required this.id,
    required this.japanese,
    required this.romaji,
    required this.english,
  });

  factory MatchPairItem.fromJson(Map<String, dynamic> json) {
    return MatchPairItem(
      id: json['id'] as String,
      japanese: json['japanese'] as String,
      romaji: json['romaji'] as String? ?? '',
      english: json['english'] as String,
    );
  }

  final String id;
  final String japanese;
  final String romaji;
  final String english;
}

class ConversationalDialogue {
  const ConversationalDialogue({
    required this.scenario,
    required this.partnerName,
    required this.partnerSpeechSurface,
    required this.partnerSpeechKanji,
    required this.partnerTranslation,
    required this.userRolePrompt,
  });

  factory ConversationalDialogue.fromJson(Map<String, dynamic> json) {
    return ConversationalDialogue(
      scenario: json['scenario'] as String? ?? '',
      partnerName: json['partner_name'] as String? ?? '',
      partnerSpeechSurface: json['partner_speech_surface'] as String? ?? '',
      partnerSpeechKanji: json['partner_speech_kanji'] as String? ?? '',
      partnerTranslation: json['partner_translation'] as String? ?? '',
      userRolePrompt: json['user_role_prompt'] as String? ?? '',
    );
  }

  final String scenario;
  final String partnerName;
  final String partnerSpeechSurface;
  final String partnerSpeechKanji;
  final String partnerTranslation;
  final String userRolePrompt;
}

/// A single text message bubble inside a branching [ConversationChat].
class ChatMessage {
  const ChatMessage({
    required this.sender,
    required this.text,
    this.kana,
    this.romaji,
    this.translation,
  });

  factory ChatMessage.fromJson(Map<String, dynamic> json) {
    return ChatMessage(
      sender: json['sender'] as String? ?? 'partner',
      text: json['text'] as String? ?? '',
      kana: json['kana'] as String?,
      romaji: json['romaji'] as String?,
      translation: json['translation'] as String?,
    );
  }

  final String sender;
  final String text;
  final String? kana;
  final String? romaji;
  final String? translation;

  String get speechText => (kana != null && kana!.isNotEmpty) ? kana! : text;
}

/// A selectable user reply inside a [ChatTurn], supporting multiple correct replies
/// and per-option dialogue branching via [nextTurnId].
class ChatOption {
  const ChatOption({
    required this.id,
    required this.text,
    this.kana,
    this.romaji,
    this.translation,
    required this.quality,
    this.branchLabel,
    this.feedback,
    this.nextTurnId,
  });

  factory ChatOption.fromJson(Map<String, dynamic> json) {
    return ChatOption(
      id: json['id'] as String? ?? '',
      text: json['text'] as String? ?? '',
      kana: json['kana'] as String?,
      romaji: json['romaji'] as String?,
      translation: json['translation'] as String?,
      quality: json['quality'] as String? ?? 'wrong',
      branchLabel: json['branch_label'] as String?,
      feedback: json['feedback'] as String?,
      nextTurnId: json['next_turn_id'] as String?,
    );
  }

  final String id;
  final String text;
  final String? kana;
  final String? romaji;
  final String? translation;
  final String quality;
  final String? branchLabel;
  final String? feedback;
  final String? nextTurnId;

  bool get isCorrect => quality == 'correct';
  String get speechText => (kana != null && kana!.isNotEmpty) ? kana! : text;
}

/// A single node in a branching [ConversationChat] state graph.
class ChatTurn {
  const ChatTurn({
    required this.messages,
    this.prompt,
    this.options = const [],
    this.isEnd = false,
    this.endSummary,
  });

  factory ChatTurn.fromJson(Map<String, dynamic> json) {
    final rawMsgs = json['messages'] as List<dynamic>? ?? const [];
    final rawOpts = json['options'] as List<dynamic>? ?? const [];
    return ChatTurn(
      messages: rawMsgs
          .map((e) => ChatMessage.fromJson(e as Map<String, dynamic>))
          .toList(growable: false),
      prompt: json['prompt'] as String?,
      options: rawOpts
          .map((e) => ChatOption.fromJson(e as Map<String, dynamic>))
          .toList(growable: false),
      isEnd: json['is_end'] as bool? ?? false,
      endSummary: json['end_summary'] as String?,
    );
  }

  final List<ChatMessage> messages;
  final String? prompt;
  final List<ChatOption> options;
  final bool isEnd;
  final String? endSummary;
}

/// Language-agnostic branching text-message conversation used inside Conversation Labs.
class ConversationChat {
  const ConversationChat({
    required this.chatId,
    required this.topic,
    required this.scenario,
    required this.partnerName,
    this.partnerAvatar,
    this.partnerRole,
    required this.startTurnId,
    required this.turns,
  });

  factory ConversationChat.fromJson(Map<String, dynamic> json) {
    final rawTurns = json['turns'] as Map<String, dynamic>? ?? const {};
    return ConversationChat(
      chatId: json['chat_id'] as String? ?? '',
      topic: json['topic'] as String? ?? '',
      scenario: json['scenario'] as String? ?? '',
      partnerName: json['partner_name'] as String? ?? '',
      partnerAvatar: json['partner_avatar'] as String?,
      partnerRole: json['partner_role'] as String?,
      startTurnId: json['start_turn_id'] as String? ?? '',
      turns: rawTurns.map(
        (k, v) => MapEntry(k, ChatTurn.fromJson(v as Map<String, dynamic>)),
      ),
    );
  }

  final String chatId;
  final String topic;
  final String scenario;
  final String partnerName;
  final String? partnerAvatar;
  final String? partnerRole;
  final String startTurnId;
  final Map<String, ChatTurn> turns;

  int get totalEndings => turns.values.where((t) => t.isEnd).length;
}

/// Polymorphic screen item dispatched by `screenType`.
class ScreenItem {
  const ScreenItem({
    required this.screenId,
    required this.screenType,
    this.prompt,
    this.headline,
    this.explanation,
    this.grammarExplanation,
    this.defaultDiagnostic,
    this.hint,
    this.sentenceWithBlank,
    this.correctAnswer,
    this.options = const [],
    this.distractorNotes = const {},
    this.tokens = const [],
    this.acceptableTokenSequences = const [],
    this.acceptableAnswers = const [],
    this.pairs = const [],
    this.conversationalDialogue,
    this.conversationChat,
    this.targetSentenceJa,
    this.targetSentenceKana,
    this.targetSentenceRomaji,
    this.targetSentenceEn,
    this.vocabRef,
    this.vocabRefs = const [],
    this.kanjiVariantRefs = const [],
    this.mistakePolicy,
  });

  factory ScreenItem.fromJson(Map<String, dynamic> json) {
    final rawOptions = json['options'] as List<dynamic>? ?? const [];
    final rawDistractors =
        json['distractor_notes'] as Map<String, dynamic>? ?? const {};
    final rawTokens = json['tokens'] as List<dynamic>? ?? const [];
    final rawSequences =
        json['acceptable_token_sequences'] as List<dynamic>? ?? const [];
    final rawAnswers =
        json['acceptable_answers'] as List<dynamic>? ?? const [];
    final rawPairs = json['pairs'] as List<dynamic>? ?? const [];
    final rawDialogue = json['conversational_dialogue'] as Map<String, dynamic>?;
    final rawChat = json['conversation_chat'] as Map<String, dynamic>?;

    return ScreenItem(
      screenId: json['screen_id'] as String,
      screenType: json['screen_type'] as String,
      prompt: json['prompt'] as String?,
      headline: json['headline'] as String?,
      explanation: json['explanation'] as String?,
      grammarExplanation: json['grammar_explanation'] as String?,
      defaultDiagnostic: json['default_diagnostic'] as String?,
      hint: json['hint'] as String?,
      sentenceWithBlank: json['sentence_with_blank'] as String?,
      correctAnswer: json['correct_answer'] as String?,
      options: rawOptions.cast<String>(),
      distractorNotes:
          rawDistractors.map((k, v) => MapEntry(k, v as String)),
      tokens: rawTokens
          .map((e) => WordBankToken.fromJson(e as Map<String, dynamic>))
          .toList(growable: false),
      acceptableTokenSequences: rawSequences
          .map((seq) => (seq as List<dynamic>).cast<String>())
          .toList(growable: false),
      acceptableAnswers: rawAnswers.cast<String>(),
      pairs: rawPairs
          .map((e) => MatchPairItem.fromJson(e as Map<String, dynamic>))
          .toList(growable: false),
      conversationalDialogue: rawDialogue == null
          ? null
          : ConversationalDialogue.fromJson(rawDialogue),
      conversationChat: rawChat == null
          ? null
          : ConversationChat.fromJson(rawChat),
      targetSentenceJa: json['target_sentence_ja'] as String?,
      targetSentenceKana: json['target_sentence_kana'] as String?,
      targetSentenceRomaji: json['target_sentence_romaji'] as String?,
      targetSentenceEn: json['target_sentence_en'] as String?,
      vocabRef: json['vocab_ref'] as String?,
      vocabRefs: (json['vocab_refs'] as List<dynamic>? ?? const []).cast<String>(),
      kanjiVariantRefs:
          (json['kanji_variant_refs'] as List<dynamic>? ?? const [])
              .cast<String>(),
      mistakePolicy: json['mistake_policy'] == null
          ? null
          : ScreenMistakePolicy.fromJson(
              json['mistake_policy'] as Map<String, dynamic>,
            ),
    );
  }

  final String screenId;
  final String screenType;
  final String? prompt;
  final String? headline;
  final String? explanation;
  final String? grammarExplanation;
  final String? defaultDiagnostic;
  final String? hint;
  final String? sentenceWithBlank;
  final String? correctAnswer;
  final List<String> options;
  final Map<String, String> distractorNotes;
  final List<WordBankToken> tokens;
  final List<List<String>> acceptableTokenSequences;
  final List<String> acceptableAnswers;
  final List<MatchPairItem> pairs;
  final ConversationalDialogue? conversationalDialogue;
  final ConversationChat? conversationChat;
  final String? targetSentenceJa;
  final String? targetSentenceKana;
  final String? targetSentenceRomaji;
  final String? targetSentenceEn;
  final String? vocabRef;
  final List<String> vocabRefs;
  final List<String> kanjiVariantRefs;
  final ScreenMistakePolicy? mistakePolicy;
}

class CourseLesson {
  const CourseLesson({
    required this.lessonId,
    required this.lessonNumber,
    required this.modality,
    required this.title,
    required this.xpReward,
    required this.totalScreens,
    required this.screens,
  });

  factory CourseLesson.fromJson(Map<String, dynamic> json) {
    final rawScreens = json['screens'] as List<dynamic>? ?? const [];
    return CourseLesson(
      lessonId: json['lesson_id'] as String,
      lessonNumber: (json['lesson_number'] as num).toInt(),
      modality: json['modality'] as String? ?? '',
      title: json['title'] as String,
      xpReward: (json['xp_reward'] as num?)?.toInt() ?? 0,
      totalScreens: (json['total_screens'] as num?)?.toInt() ?? rawScreens.length,
      screens: rawScreens
          .map((e) => ScreenItem.fromJson(e as Map<String, dynamic>))
          .toList(growable: false),
    );
  }

  final String lessonId;
  final int lessonNumber;
  final String modality;
  final String title;
  final int xpReward;
  final int totalScreens;
  final List<ScreenItem> screens;

  bool get isConversationChat =>
      screens.isNotEmpty && screens.first.conversationChat != null;

  ConversationChat? get conversationChat =>
      isConversationChat ? screens.first.conversationChat : null;
}

class CourseNode {
  const CourseNode({
    required this.schemaVersion,
    required this.nodeId,
    required this.slug,
    required this.title,
    required this.jlptLevel,
    required this.tierLevel,
    required this.displayOrder,
    required this.isConversationMilestoneLab,
    required this.ttsEngineConfig,
    required this.latinSubtextConfig,
    required this.prerequisites,
    required this.pacing,
    required this.grammarSummary,
    required this.coreVocabulary,
    required this.unlockedKanjiVariants,
    required this.mistakeLoopConfig,
    required this.lessons,
  });

  factory CourseNode.fromJson(Map<String, dynamic> json) {
    final rawVocab = json['core_vocabulary'] as List<dynamic>? ?? const [];
    final rawKanji =
        json['unlocked_kanji_variants'] as List<dynamic>? ?? const [];
    final rawLessons = json['lessons'] as List<dynamic>? ?? const [];
    return CourseNode(
      schemaVersion: json['schema_version'] as String,
      nodeId: json['node_id'] as String,
      slug: json['slug'] as String,
      title: json['title'] as String,
      jlptLevel: json['jlpt_level'] as String? ?? '',
      tierLevel: (json['tier_level'] as num?)?.toInt() ?? 1,
      displayOrder: (json['display_order'] as num?)?.toInt() ?? 0,
      isConversationMilestoneLab:
          json['is_conversation_milestone_lab'] as bool? ?? false,
      ttsEngineConfig: TtsEngineConfig.fromJson(
        json['tts_engine_config'] as Map<String, dynamic>? ?? const {},
      ),
      latinSubtextConfig: LatinSubtextConfig.fromJson(
        json['latin_subtext_config'] as Map<String, dynamic>? ?? const {},
      ),
      prerequisites:
          (json['prerequisites'] as List<dynamic>? ?? const []).cast<String>(),
      pacing: NodePacing.fromJson(
        json['pacing'] as Map<String, dynamic>? ?? const {},
      ),
      grammarSummary: GrammarSummary.fromJson(
        json['grammar_summary'] as Map<String, dynamic>? ?? const {},
      ),
      coreVocabulary: rawVocab
          .map((e) => CoreVocabItem.fromJson(e as Map<String, dynamic>))
          .toList(growable: false),
      unlockedKanjiVariants: rawKanji
          .map((e) => KanjiVariant.fromJson(e as Map<String, dynamic>))
          .toList(growable: false),
      mistakeLoopConfig: MistakeLoopConfig.fromJson(
        json['mistake_loop_config'] as Map<String, dynamic>? ?? const {},
      ),
      lessons: rawLessons
          .map((e) => CourseLesson.fromJson(e as Map<String, dynamic>))
          .toList(growable: false),
    );
  }

  final String schemaVersion;
  final String nodeId;
  final String slug;
  final String title;
  final String jlptLevel;
  final int tierLevel;
  final int displayOrder;
  final bool isConversationMilestoneLab;
  final TtsEngineConfig ttsEngineConfig;
  final LatinSubtextConfig latinSubtextConfig;
  final List<String> prerequisites;
  final NodePacing pacing;
  final GrammarSummary grammarSummary;
  final List<CoreVocabItem> coreVocabulary;
  final List<KanjiVariant> unlockedKanjiVariants;
  final MistakeLoopConfig mistakeLoopConfig;
  final List<CourseLesson> lessons;
}
