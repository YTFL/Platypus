# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

---

## [0.6.2] - 2026-12-27

### Fixed
- **Conversation Lab Multi-Message TTS Queueing**:
  - Added `queue` (`TextToSpeech.QUEUE_ADD` vs `QUEUE_FLUSH`) and a `pendingSpeakQueue` list in Android `MainActivity.kt` and `NativeTtsService.speak(...)`.
  - Updated `ChatConversationScreen` (`_maybeAutoSpeakTurn`) to speak **every** partner message in a turn sequentially (instead of only the first message) and to queue partner replies cleanly after the user's sent reply rather than cutting it off.

---

## [0.6.1] - 2026-12-27

### Changed
- **Script-Scoped Overall Review in Writing Studio**:
  - Moved the **Overall Review** card directly below the script tab switcher in `ScriptStudioView` and scoped review counts and sessions strictly to the currently selected script tab (generalized for any language pack without explicit script names).

### Fixed
- **Course Update Race Condition & Staging Collisions**:
  - Deduplicated concurrent silent background updates and manual **Update Pack** taps per course via `_inFlightCourseUpdates` in `PlatypusController` (`app_providers.dart`).
  - Replaced shared `.staging` folder with unique per-call `.staging_<micros>` directories cleaned up in a `finally` block (`course_pack_service.dart`).
- **Faster, Resilient Course Pack Downloads**:
  - Added retry with exponential backoff (up to 3 attempts) for transient mobile Wi-Fi drops/5xx errors.
  - Switched sequential 75-node downloads to bounded parallel batches of 6.
  - Switched response parsing to explicit `utf8.decode(res.bodyBytes)` for guaranteed Unicode safety across proxies.
- **Instant Update Detection (Cache-Busting)**:
  - Appended timestamp query parameter (`_t`) and `Cache-Control: no-cache` headers to `update.json`, `catalog.json`, `course.json`, node files, `romanizer.json`, and writing pack requests to bypass GitHub CDN's 5-minute (`max-age=300`) cache.
- Added `[CourseUpdate]` error + stack-trace logging via `debugPrint` in `app_providers.dart`.

---

## [0.6.0] - 2026-12-27

### Added
- **Branching Text-Message Conversation Labs (Course `v2.0.0`)**:
  - Added language-agnostic `ConversationChat`, `ChatTurn`, `ChatMessage`, and `ChatOption` models (`CourseNode` / `ScreenItem.conversationChat`, `screen_type: "CONVERSATION_CHAT"`) reusable across any future language pack.
  - Built a messenger-style **Conversation Lab UI** (`ChatConversationScreen` + `ConversationLabSheet`): partner header with avatar/role and typing indicator, left/right chat bubbles with inline TTS & per-bubble **Translate** toggle, Romaji toggle, multiple correct replies with **real dialogue branching** and nuance labels, wrong-reply diagnostic feedback without locking progress, end-of-chat summary with first-try accuracy, **Next Conversation**, and **Try Another Branch** replay.
  - Rebuilt all **15 Conversation Labs** (`N5-NODE-05`–`N5-NODE-75`) from scratch with **5 topical branching chats each** (**75 chats**, **377 interactive turns**, **152 distinct endings**).
- **Strict Prior-Knowledge Boundary Validation**:
  - Added graph & knowledge-boundary checks to `common.py` and `audit_course.py` verifying zero untaught kanji and zero untaught katakana inside every Conversation Lab (and moved `ああ、そうですか` aizuchi instruction out of Lab 01 into `N5-NODE-02`).

### Changed
- **Writing-First Studio Rebalance**:
  - Rebalanced the 15-exercise character lesson in `WritingExerciseGenerator` from `12 recognition + 2 writing` to **`1 intro + 5 character recognition + 9 writing`** (**4× Guided Trace** + **5× Write from Memory**), keeping recognition drills strictly focused on recognizing that character while leaving stroke neatness ungraded.
  - Updated `buildReviewDeck` to include 2 memory writes alongside ear and reading checks per character.
- **No TTS on English Words & Latin Characters**:
  - Added `NativeTtsService.shouldSpeakForLocale(text, locale)` so non-Latin courses (Japanese, Korean, Chinese, Hindi, Arabic, etc.) never speak English words, translations, romaji, sound clues, or single Latin letters via TTS, while Latin-script courses continue speaking normally.
  - Hid speaker buttons on English/ASCII multiple-choice options in `LessonScreenRouter` and removed the `opt.length <= 4` TTS trigger in `WritingPracticeScreen`.

### Fixed
- Wrapped `completeLesson` Hive persistence writes in `Zone.root.run(...)` (`app_providers.dart`) to eliminate `FakeAsync`/Hive deadlocks in tests.
- Added missing `romanizer.json` overrides (`駐車禁止`, `新幹線`, `週末`, `止めて`, `賑やか`, `賑や`, `撮`, `無理`) for clean ruby annotations (`487` total overrides).

---

## [0.5.0] - 2026-12-27

### Added
- **Rebuilt 15-Exercise Writing Studio**:
  - Replaced the 2-step Trace/Recall drill with a rich **15-exercise character mastery lesson** (`WritingExerciseGenerator` + rebuilt `WritingPracticeScreen`): character introduction with English pronunciation cues, animated stroke preview, normal/`0.6x` TTS, tappable example words, audio ear checks, confusable discrimination, word spotting, context reading, Sattolo-shuffled match pairs, guided trace, and memory recall writing.
  - Enriched all **243 Japanese characters** (`104` Hiragana, `104` Katakana, `35` Kanji) with `pronunciation_hint` and `example_words`.
- **Pure Recognition-Only Dynamic Progress**:
  - Writing neatness is **never counted** toward accuracy or mastery — character progress dynamically reflects recognition accuracy (e.g. `9/10` = 90%, `6/12` = 50% until ≥ 70%).
- **Active Learning Days for Writing Studio**:
  - Completing Writing Studio sessions now increments **Active Learning Days** (non-punitive, once per calendar day) for both the active course and global profile.
- **Smart App Resume & Auto-Scroll to Current Node**:
  - Remembers the user's last active view (`lastActiveView` / `lastActiveLevelId`): reopens directly on **Writing Studio** if that was their last tab, or directly on their **Skill Path** auto-scrolled to their current active node!

### Changed
- Renamed all 15 lab titles to `Conversation Lab: <name>` (course pack `v1.0.1`) and updated unit-heading cleanup in `SkillPathView`.
- Clarified English context on 26 ambiguous `は` vs `が` question-word screens (`誰が`/`誰ですか`/`どなたですか`/`どれが`, course pack `v1.0.2`) so learners know when a question asks about identity/role (topic `は`, e.g. `田中さんは誰ですか`) versus identifying someone/something in a group (focus `が`, e.g. `誰が田中さんですか`).

---

## [0.4.0] - 2026-12-27

### Added
- **Complete 75-Node JLPT N5 Curriculum (`v1.0.0`)**:
  - Rebuilt the entire Japanese JLPT N5 course from scratch against `docs/curriculum/jlpt-n5-75-node-master-plan.md` across 15 batches: **75 nodes** (60 grammar + 15 zero-new-content Milestone Labs), **375 lessons**, **5,625 unique screens**, **318 unique core vocabulary entries**, and **237 unlocked kanji variants** across **217 distinct kanji characters**.
  - Added reproducible Python generator pipeline and deep QA validator (`tools/curriculum/japanese_n5/`).
- **Gateway Checkpoint Exams & Full JLPT N5 Mock Exam**:
  - Generated 5 Gateway Checkpoint Exams (`GW-N5-01`–`GW-N5-05`) and 1 official-format 91-item Full JLPT N5 Mock Exam (`MOCK-N5-FINAL`, 281 total exam questions) under `courses/japanese/exams/`.
  - Added `CourseExamIndexEntry` parsing in `CourseManifest`.
- **Reusable Pack-Driven `Romanizer` Engine**:
  - Removed hardcoded Japanese romaji tables (`japanese_romaji.dart`) from the app binary.
  - Added a language-agnostic `Romanizer` engine (`lib/core/languages/romanizer.dart`) driven by an optional per-course `romanizer.json` downloaded, validated, and cached with each course pack.
  - Added `courses/japanese/romanizer.json` (84 digraphs, 158 kana chars, 480 word/kanji overrides, declarative particle context rules).

### Fixed
- Fixed `びょ` romanization typo (`pyo` → `byo`).
- Normalized `locked_future_variants` (`reading_romaji`, `unlocks_at_node`) and `unlocked_compound_words` (`vocab_id`, `english`) across all 75 nodes to match strict Dart model deserialization.
- Fixed empty cloze option & leaked author notes, macrons in distractor options, and word-bank punctuation handling.
- Merged cleanly with `v0.2.0` (Writing Studio) and `v0.3.0` (Language Levels, Gate Tests, unit-gated Kanji, auto-updates).

---

## [0.3.0] - 2026-12-27

### Added
- **Language Levels Screen & Gate Test Progression (`LanguageLevelsView`)**:
  - Added `LanguageLevelDefinition` and language-specific level ladders (`JLPT N5–N1`, `CEFR A1–C2`, `HSK 1–6`, `TOPIK I–II`, `Prathamic–Visharad`) in `LanguageAdapter` / `LanguageRegistry`.
  - Added level-filtered `SkillPathView`, `isLevelUnlocked(...)`, persistent `unlockedLevels` in `InstalledCourseState`, and `onGateTestCompleted` Gate Test support in `LessonRunnerScreen` (70%+ pass threshold).
  - Added automatic `COMING SOON` detection for any level with zero installed nodes.

### Changed
- **Writing Studio Kanji Unit Grouping & Gating**:
  - Categorized Kanji in `ScriptStudioView` by Skill Path units (`Unit 1`, `Unit 2`, `Unit 3`, ...) and gated locked Kanji behind their corresponding Skill Path nodes.
  - Removed the numeric count badge from the `Writing Studio` tab button in `LanguageHubScreen`.
  - Removed course version labels from `LanguageSwitcherSheet` (`Your Languages`).
- **Automatic Background Language Updates & Launch App-Update Check**:
  - Updated `PlatypusController.checkCourseUpdates(silent: true)` to apply available language updates automatically in the background and refresh `activeWritingPack`.
  - Fixed `MainShellScreen` and `AppUpdateService.checkForUpdate` to wait for `HiveBoxes.init()` before checking GitHub releases on launch.

---

## [0.2.0] - 2026-12-27

### Added
- **Reusable Multi-Script Writing Studio**:
  - Added `WritingScriptSection`, `WritingCharacter`, `WritingPack`, and `WritingProgress` models in `lib/models/writing_stroke.dart`, plus `writing_scripts` manifest support in `CourseManifest`.
  - Added scoped Hive storage (`course_<courseId>_writing` in `HiveBoxes`), `CoursePackService.loadWritingPack` (supporting multi-file script packs + lazy on-demand fetch), and `recordWritingPractice` in `PlatypusController`.
- **Pure-Dart SVG Stroke Engine & Interactive Canvas**:
  - Implemented `SvgStrokeParser` (`M/L/H/V/C/S/Q/T/Z`) and `StrokeEvaluator` (`Path.computeMetrics()` resampling for stroke order, direction, and shape validation).
  - Built `StrokeCanvas` (Genkouyoushi 4-quadrant grid, ghost guides, numbered start badges, animated stroke-order replay, Brick Red error flash) and `WritingPracticeScreen` (2-stage **Trace → Recall** exercises, glyph peek, `Animate`/`Hint`/`Undo`/`Clear`, Android Native TTS).
- **Japanese Writing Packs (`courses/japanese/` v0.2.0 — 243 Characters)**:
  - Added `writing_hiragana.json` (104 chars: 46 Gojuon, 25 Dakuten/Handakuten, 33 Yoon combinations), `writing_katakana.json` (104 chars: 46 Gojuon, 25 Dakuten/Handakuten, 33 Yoon combinations), and `writing_kanji.json` (35 N5 Kanji including `僕` and `俺`) derived from KanjiVG (CC BY-SA 3.0).

### Changed
- **Writing Studio Overhaul (`ScriptStudioView`)**:
  - Upgraded `Kanji Studio` to `Writing Studio` with dynamic tabs (**Hiragana**, **Katakana**, **Kanji**) driven by `writing_scripts`.
  - Replaced character explanations with minimal character tiles + individual progress bars (`0%` → `50%` → `100%`).
  - Replaced `"CAUGHT UP"` gating with **Overall Review**, unlocked once at least 1 character's practice exercises are finished and available anytime in shuffled Recall mode.

---

## [0.1.0] - 2026-12-12

### Added
- **Modular 12-Language Registry & On-Demand Course Packs**:
  - Built language-agnostic `LanguageAdapter` and `LanguageRegistry` supporting 12 languages (`japanese` available at `v0.1.0` with 15 JLPT N5 nodes, 75 lessons, 1,125 screens; `chinese`, `korean`, `spanish`, `german`, `esperanto`, `hindi`, `telugu`, `kannada`, `tamil`, `arabic`, `urdu` marked Coming Soon).
  - Implemented `CoursePackService` to download, verify, and store course packs on demand from `YTFL/Platypus`, plus `LanguageSwitcherSheet` and `LanguagePickerScreen` (`Add Another Language`).
- **Independent Course Content Updater**:
  - Implemented `CourseUpdateService` and `CourseUpdateSheet` for automatic background checks and delta node updates without wiping user progress.
- **Skill Path & Direct Lesson Launch**:
  - Built `SkillPathView` grouping nodes into 5-node units (`Unit X: <Name>`) with locked/available/mastered states and direct tap-to-launch into `LessonRunnerScreen`.
- **Script / Kanji Studio & FSRS Spaced Repetition**:
  - Built `ScriptStudioView` with `Unlocked` and `Locked` dropdowns, stroke/radical/compound metadata, and tap-to-speak TTS.
  - Implemented `FsrsService` for spaced-repetition interval scheduling and due-review surfacing.
- **7-Modality Interactive Lesson Engine**:
  - Built `LessonSessionEngine` and `LessonScreenRouter` supporting `VOCAB_INTRO`, `SYNTAX_FORMULA`, `EXERCISE_MULTIPLE_CHOICE`, `EXERCISE_CLOZE`, `EXERCISE_WORD_BANK`, `EXERCISE_MATCH_PAIRS`, and `EXERCISE_CONVERSATIONAL_TURN`.
  - Added unseeded option shuffling, Sattolo's cycle derangement shuffle for Match Pairs, repeat-only exercise shuffling, flexible `です`-optional word-bank evaluation, and wrong-answer requeuing without 3-strike hints.
- **Per-Character Romaji (`RubyAnnotatedText`)**:
  - Added `JapaneseRomaji.segmentForRuby` and `RubyAnnotatedText` to render Hepburn ASCII Romaji directly beneath individual characters and kanji compounds across all 7 lesson views, including always-on N5 kanji readings (`僕`, `俺`, etc.) and a top-bar subtext toggle.
- **Android Native Text-to-Speech**:
  - Implemented `NativeTtsService` and `MainActivity.kt` (`ytfl.platypus.app/tts`, `ytfl.platypus.app/tts_events`) with normal/slow (`0.65x`) playback, speed multiplier (`0.70x`–`1.30x`), auto-play toggle, missing-voice detection, and cached locale/rate/pitch state.
- **First-Open Onboarding, Profile & Progress Persistence**:
  - Added `_UsernameOnboardingScreen` on first launch, Hive-backed persistence (`HiveBoxes`, `UserProfile`, `NodeProgress`, `LessonAuditEntry`), **Active Learning Days** (non-punitive, increments once per day), **Total XP**, equal-sized Profile stat cards, and Lesson Audit Log viewer.
- **Settings & Built-In GitHub App Self-Updater**:
  - Built `SettingsScreen` (Audio & Speech settings, course progress reset, `What's New` viewer, GitHub Issues link, and manual/automatic app update checks).
  - Implemented `AppUpdateService` (`ytfl.platypus.app/update`), `UpdateFullScreen`, and `FileProvider` APK installation.
- **Neutral Graphite & Terracotta UI & App Icons**:
  - Styled `PlatypusTheme` with Neutral Graphite (`#141517`, `#1E2023`, `#272A2E`) and Warm Terracotta (`#D46A43`), 3D bevel `TactileButton`/`TactileCard` components, 3-tab `FloatingCapsuleNav` (`Language`, `Profile`, `Settings`), and matching Graphite & Terracotta adaptive/round/splash app icons for `ytfl.platypus.app`.
