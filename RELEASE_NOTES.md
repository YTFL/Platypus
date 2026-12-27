# Platypus Version 0.2.0 Release Notes

**Release Date:** December 27, 2026  
**Milestone:** v0.2.0 Writing Practice Studio Pre-release  
**Package ID:** `ytfl.platypus.app`  
**License:** GNU General Public License v3.0 (GPL-3.0)  

---

## Overview

Platypus **v0.2.0** introduces a full, language-agnostic **Writing Practice Studio** (upgrading the previous Kanji-only studio), adding **Hiragana**, **Katakana**, and **Kanji** writing systems with all Japanese forms (Gojuon, Dakuten/Handakuten, and Yoon combinations), interactive Genkouyoushi stroke-order grading, 2-stage character exercises, individual character progress bars, and anytime **Overall Review**.

---

## What's Changed in v0.2.0

### 1. Reusable Multi-Script Writing Studio
- **Dynamic 3-Tab Layout (`Hiragana`, `Katakana`, `Kanji`)**:
  - Upgraded `ScriptStudioView` and `LanguageAdapter` so any language pack can declare modular `writing_scripts` in `course.json` and render script tabs dynamically.
- **Minimal Character Tiles with Individual Progress Bars**:
  - Removed individual character explanations from the studio grid so each tile cleanly displays the character (+ optional Romaji) and its own progress bar (`0%` → `50%` Trace → `100%` Trace + Recall).
- **Anytime Overall Review**:
  - Replaced the `"CAUGHT UP"` lock with an **Overall Review** deck that unlocks as soon as at least one character's individual practice exercises are completed, letting learners drill all practiced characters anytime in shuffled Recall mode.

---

### 2. Complete Japanese Writing Packs (243 Characters)
- **Modular Split Stroke Packs (`courses/japanese/` v0.2.0)**:
  - **`writing_hiragana.json` (104 characters)**: 46 Basic Gojuon (`あ`–`ん`), 25 Dakuten & Handakuten (`が`–`ぽ`, e.g., `し → じ`), and 33 Yoon combinations (`きゃ`–`ぴょ`, e.g., `し + ゃ = しゃ`).
  - **`writing_katakana.json` (104 characters)**: 46 Basic Gojuon (`ア`–`ン`), 25 Dakuten & Handakuten (`ガ`–`ポ`), and 33 Yoon combinations (`キャ`–`ピョ`).
  - **`writing_kanji.json` (35 characters)**: All N5 Kanji across nodes 01–15 plus `僕` and `俺`.
- **On-Demand Delivery & Scoped Storage**:
  - `CoursePackService` downloads and caches each script file automatically (with lazy on-demand fetch for existing installs) and stores per-character mastery in an isolated Hive box (`course_<courseId>_writing`).

---

### 3. Pure-Dart Stroke Engine & 2-Stage Exercises
- **KanjiVG Vector Parser & Stroke Evaluator (`SvgStrokeParser`, `StrokeEvaluator`)**:
  - Parses normalized `0..109` SVG path vectors (`M/L/H/V/C/S/Q/T/Z`) and resamples user touch input via `Path.computeMetrics()` to validate stroke order, start/end direction (rejecting backwards strokes), and shape alignment.
- **Interactive Genkouyoushi Canvas (`StrokeCanvas`) & 2-Stage Flow (`WritingPracticeScreen`)**:
  - Tapping any character launches a **Trace → Recall** exercise (`Continue to Recall` after tracing, then freehand memory Recall), featuring ghost stroke guides, numbered terracotta start dots, step-by-step animated stroke-order replay, `Hint`/`Undo`/`Clear` controls, and Android Native TTS playback.
