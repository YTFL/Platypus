# Platypus Version 0.5.0 Release Notes

**Release Date:** December 27, 2026  
**Milestone:** v0.5.0 Pre-release  
**Package ID:** `ytfl.platypus.app`  
**License:** GNU General Public License v3.0 (GPL-3.0)  

---

## Overview

Platypus **v0.5.0** rebuilds the **Writing Studio** from scratch into a **15-exercise character mastery experience** with English pronunciation cues, example words, and pure recognition-based progress (no writing neatness penalty), counts Writing Studio practice toward **Active Learning Days**, and **smartly resumes** right where you left off — either directly in **Writing Studio** or auto-scrolled to your **current node in the Skill Path**.

---

## Highlights

### 1. Rebuilt 15-Exercise Writing Studio
- **Character Introduction first**: large hero glyph, romaji/meaning, English pronunciation cue (e.g. `Like "a" in "father"`), animated stroke preview, normal/`0.6x` Android TTS, and tappable example words
- **15 varied exercises per character**: intro, audio ear checks, glyph reading, English sound-clue matching, guided trace, word spotting, Sattolo-shuffled match pairs, confusable look-alikes, context reading, recognition checks, and memory recall writing
- **All 243 Japanese characters enriched** (`104` Hiragana, `104` Katakana, `35` Kanji) via pack-driven JSON (`pronunciation_hint` + `example_words`)

### 2. Pure Recognition Accuracy (Zero Neatness Penalty)
- Stroke tracing and recall writing verify completion only — writing neatness **never** lowers your accuracy score
- Dynamic per-character progress reflects true recognition accuracy (`9/10` = **90%**, `6/12` = **50%** until ≥ 70% mastered)
- Wrong recognition answers requeue automatically for honest retry mastery

### 3. Active Learning Days & Smart App Resume
- Completing Writing Studio lessons now increments **Active Learning Days** (once per calendar day, non-punitive)
- Re-opening Platypus automatically returns you to **Writing Studio** if you were last there, or straight into your active **Skill Path** auto-scrolled to your **current node**

### 4. Curriculum Polish (`v1.0.2`)
- Renamed all 15 lab titles from `Conversation Milestone Lab X: <name>` to **`Conversation Lab: <name>`**
- Clarified English context on 26 `は` vs `が` question-word screens (`田中さんは誰ですか` = asking identity/role vs `誰が田中さんですか` = identifying someone in a group, and `どれが` vs topic `は`)

---

## Installation
Download `app-release.apk` from this GitHub Pre-release and install it on your Android device (or update directly from `Settings -> App Updates`).

---

For full history see `CHANGELOG.md`.
