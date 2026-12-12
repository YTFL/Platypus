# Platypus Version 0.1.0 Release Notes

**Release Date:** December 12, 2026  
**Milestone:** v0.1.0 Initial Pre-release  
**Package ID:** `ytfl.platypus.app`  
**License:** GNU General Public License v3.0 (GPL-3.0)  

---

## Overview

Platypus **v0.1.0** is the initial pre-release of the offline-first, modular Android language learning engine. Built with a language-agnostic core (`LanguageAdapter`), it ships with a 12-language registry (starting with **Japanese JLPT N5 v0.1.0**: 15 nodes, 75 lessons, 1,125 screens), on-demand GitHub course pack downloads and delta updates, Android Native Text-to-Speech, FSRS spaced-repetition scheduling, and a retro-2008 **Neutral Graphite & Terracotta** tactile UI.

---

## What's Included in v0.1.0

### 1. Modular 12-Language Registry & On-Demand Course Packs
- **Multi-Language Core (`LanguageAdapter`)**:
  - Language-agnostic architecture supporting independent scripts, subtext overlays, and TTS configurations per language.
  - Ships with **Japanese (`v0.1.0`)** ready to download on demand from `YTFL/Platypus`, plus 11 upcoming courses (`chinese`, `korean`, `spanish`, `german`, `esperanto`, `hindi`, `telugu`, `kannada`, `tamil`, `arabic`, `urdu`) marked as Coming Soon.
- **Course Switcher & Language Management**:
  - Switch between installed languages directly from the top header bar (`LanguageSwitcherSheet`) or add/remove packs from `Profile -> My Languages`.

### 2. Independent Course Content Updater
- **Automatic Delta Updates**:
  - Checks `YTFL/Platypus` for course content updates independently of the app binary (`CourseUpdateService`).
  - Downloads and updates only changed nodes (`CoursePackService`) without wiping Active Learning Days, XP, or FSRS progress.

### 3. Skill Path (`Unit X: <Name>`) & Direct Lesson Launch
- **Winding Skill Path (`SkillPathView`)**:
  - Organizes nodes into 5-node units (`Unit 1: Identity & Belongings`, `Unit 2: ...`, etc.) with locked, available, and mastered states.
  - Tapping an unlocked node launches the next incomplete lesson directly without intermediate modal clutter.

### 4. Script / Kanji Studio & FSRS Spaced Repetition
- **Kanji Studio (`ScriptStudioView`)**:
  - Displays unlocked and locked kanji in collapsible dropdowns (`Unlocked` / `Locked`) with stroke counts, radicals, meanings, compound words, and tap-to-speak Android TTS.
- **FSRS Memory Scheduling (`FsrsService`)**:
  - Schedules due review sessions per node and surfaces a quick-review launcher when cards are due.

### 5. 7-Modality Interactive Lesson Engine
- **Lesson Modalities (`LessonScreenRouter`)**:
  - Supports `VOCAB_INTRO`, `SYNTAX_FORMULA`, `EXERCISE_MULTIPLE_CHOICE`, `EXERCISE_CLOZE`, `EXERCISE_WORD_BANK`, `EXERCISE_MATCH_PAIRS`, and `EXERCISE_CONVERSATIONAL_TURN`.
- **Smart Shuffling & Flexible Evaluation**:
  - Randomizes MCQ, Cloze, and Conversational Turn options on every run.
  - Uses **Sattolo's cycle shuffle** in Match Pairs so no Japanese card can sit directly across from its English match.
  - Preserves JSON lesson order on the first attempt and shuffles exercises on repeats/reviews.
  - Accepts affirmative `です`-optional word-bank answers (e.g., both `わたしはあめりかじんです` and `わたしはあめりかじん`) and requeues wrong answers for retry without 3-strike hints.

### 6. Per-Character Romaji (`RubyAnnotatedText`)
- **Always-On Character/Compound Annotations**:
  - Renders Hepburn ASCII Romaji directly beneath individual kana, mora, and kanji compounds across all 7 lesson screens.
  - Includes full N5 kanji/compound fallback readings (including `僕` `boku` and `俺` `ore`) so Romaji renders whether a character is unlocked or locked, with a top-bar toggle to show/hide subtext.

### 7. Android Native Text-to-Speech
- **Zero-Bloat Device TTS (`NativeTtsService` & `MainActivity.kt`)**:
  - Uses Android's built-in `TextToSpeech` engine (`ytfl.platypus.app/tts`) with normal and slow (`0.65x`) playback, configurable speed multiplier (`0.70x`–`1.30x`), auto-play toggle, and cached locale/rate/pitch state to prevent short-word syllable clipping.
  - Detects missing voice data and links directly to Android TTS voice installation.

### 8. First-Open Username Onboarding, Profile & Non-Punitive Progress
- **First-Open Onboarding**:
  - Prompts new learners to set a username on first launch (`_UsernameOnboardingScreen`) and allows editing it anytime from `Profile`.
- **Non-Punitive Progress Tracking**:
  - Tracks **Active Learning Days** (increments once per calendar day on lesson completion, never resets on missed days), **Total XP**, per-language stats in equal-sized cards, and a **Lesson Audit Log**.

### 9. Settings & Built-In GitHub App Self-Updater
- **Settings (`SettingsScreen`)**:
  - Configure Android TTS voice/speed/auto-play, reset active course progress, view `What's New`, report bugs on GitHub Issues, and check for app updates.
- **In-App APK Updater (`AppUpdateService`)**:
  - Checks `update.json` and GitHub Releases (`YTFL/Platypus`), displays release notes in `UpdateFullScreen`, downloads the APK with live progress, and launches the Android package installer (`FileProvider`).

### 10. Neutral Graphite & Terracotta Retro-2008 UI
- **Tactile Dark Design (`PlatypusTheme`)**:
  - Neutral dark graphite surfaces (`#141517`, `#1E2023`, `#272A2E`) with warm terracotta accents (`#D46A43`), 3D bevel buttons (`TactileButton`), a 3-tab floating capsule navigation bar (`Language`, `Profile`, `Settings`), and matching Graphite & Terracotta adaptive/round/splash app icons.
