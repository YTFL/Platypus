# Platypus Version 0.4.0 Release Notes

**Release Date:** December 27, 2026  
**Milestone:** v0.4.0 Pre-release  
**Package ID:** `ytfl.platypus.app`  
**License:** GNU General Public License v3.0 (GPL-3.0)  

---

## Overview

Platypus **v0.4.0** ships the **complete, rebuilt JLPT N5 75-node curriculum (`v1.0.0`)** with **5,625 unique screens**, **5 Gateway Checkpoint Exams**, and a **91-item Full JLPT N5 Mock Exam** — alongside a new **reusable, pack-driven `Romanizer` engine** that moves transliteration tables completely out of the app binary and into downloadable course packs. Everything from `v0.2.0` (Writing Studio) and `v0.3.0` (Language Levels, Gate Tests, unit-gated Kanji, and auto-updates) is preserved.

---

## Highlights

### 1. Complete Rebuilt JLPT N5 Curriculum (`v1.0.0`)
- **75 Nodes** (`60` grammar nodes + `15` zero-new-content Conversation Milestone Labs) across **15 batches**
- **375 Lessons × 15 Screens = 5,625 Unique Screens** with strict modality purity (`L1`–`L5`), pure Hiragana `target_sentence_kana`, base ASCII Hepburn romaji (no macrons), and atomic word-bank tokens with `僕`/`俺` pronoun synonyms
- **318 Core Vocabulary Entries** (proper Katakana loanword policy) and **237 Kanji Variants** across **217 distinct kanji**
- Original master plan saved verbatim in `docs/curriculum/jlpt-n5-75-node-master-plan.md`, with reproducible Python generators and deep audits under `tools/curriculum/japanese_n5/`

### 2. Gateway Exams & Full JLPT N5 Mock Exam (`281 Questions`)
- **5 Gateway Checkpoint Exams**: `GW-N5-01` (30 Q), `GW-N5-02` (35 Q), `GW-N5-03` (40 Q), `GW-N5-04` (40 Q), `GW-N5-05` (45 Q)
- **Full JLPT N5 Mock Exam (`MOCK-N5-FINAL`)**: 91 items across Vocabulary (35), Grammar & Reading (32), and Native Android TTS Listening (24)
- Indexed in `courses/japanese/course.json` and parsed by `CourseManifest`

### 3. General Pack-Driven `Romanizer` Engine
- Removed hardcoded `japanese_romaji.dart` from the Flutter binary
- Added reusable `Romanizer` (`lib/core/languages/romanizer.dart`) supporting `multi_char_map`, `char_map`, `word_overrides`, gemination, prolonged marks, bracket preservation, and declarative `context_rules` for **any** language
- Shipped `courses/japanese/romanizer.json` downloaded and cached per course pack in Hive (`__romanizer__`)

### 4. Bug Fixes & Verification
- Fixed `びょ` → `byo`, empty cloze options, leaked author notes, distractor macrons, and Dart model fields (`locked_future_variants`, `unlocked_compound_words`)
- Verified with `flutter analyze` (0 issues), `audit_course.py` (0 errors, 0 warnings), and full 75-node / 5,625-screen simulated learner playthrough tests

---

## Installation
Download `app-release.apk` from this GitHub Pre-release and install it on your Android device (or update directly from `Settings -> App Updates`).

---

For full history see `CHANGELOG.md`.
