# Platypus Version 0.6.0 Release Notes

**Release Date:** December 27, 2026  
**Milestone:** v0.6.0 Pre-release  
**Package ID:** `ytfl.platypus.app`  
**License:** GNU General Public License v3.0 (GPL-3.0)  

---

## Overview

Platypus **v0.6.0** completely rebuilds all **15 Conversation Labs** into interactive, **branching text-message conversations** (75 distinct chats strictly scoped to prior taught nodes), rebalances **Writing Studio** to be **writing-first** (9 writing exercises per character), and removes unwanted **TTS playback on English words and Latin characters**.

---

## Highlights

### 1. Branching Text-Message Conversation Labs (Japanese `v2.0.0`)
- **Messenger UI (`ChatConversationScreen` & `ConversationLabSheet`)**: tap any Conversation Lab node to pick from **5 topical text-message chats** with partner avatar, typing indicator, inline audio replay, per-bubble **Translate** toggle, and live Romaji toggle
- **Multiple Correct Replies & Real Branching**: replies support **correct vs wrong vs multiple valid options** that branch into different partner responses and endings (**75 chats**, **377 interactive turns**, **152 endings**)
- **Diagnostic Feedback & Replay**: wrong replies show specific explanations without blocking progress; finish any chat to see turns, first-try accuracy %, XP, Active Learning Days credit, **Next Conversation**, or **Try Another Branch**
- **Strict Prior-Knowledge Scope**: moved `ああ、そうですか` into **Node 02** and validated **0 untaught kanji and 0 untaught katakana** across every single Conversation Lab

### 2. Writing-First Studio Rebalance
- Each 15-exercise character lesson is now **`1 intro + 5 character recognition + 9 writing`**:
  - **1 Intro**: glyph, stroke preview, English pronunciation cue, example words
  - **5 Character Recognition**: strictly focused on recognizing that character (ear check, reading, spot in a word, quick match, tricky look-alikes)
  - **9 Hands-On Writing**: **4× Guided Trace** + **5× Write from Memory** (stroke neatness is still never penalized)
- Overall Review decks now include **2 memory writes** per character

### 3. Removed TTS on English Words & Characters
- Added `NativeTtsService.shouldSpeakForLocale` so non-Latin courses never read English words, romaji, sound clues, or single Latin letters aloud
- Speaker icons are now hidden on English/ASCII multiple-choice options in lessons, and Writing Studio never triggers TTS on English/romaji choices

---

## Installation
Download `app-release.apk` from this GitHub Pre-release and install it on your Android device (or update directly from `Settings -> App Updates`).

---

For full history see `CHANGELOG.md`.
