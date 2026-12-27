# Platypus Version 0.3.0 Release Notes

**Release Date:** December 27, 2026  
**Milestone:** v0.3.0 Language Levels, Gate Tests & Auto-Updates Pre-release  
**Package ID:** `ytfl.platypus.app`  
**License:** GNU General Public License v3.0 (GPL-3.0)  

---

## Overview

Platypus **v0.3.0** introduces a language-agnostic **Language Levels** screen with Gate Test progression, unit-categorized and node-gated **Kanji** inside Writing Studio, automatic background language content updates, and reliable app-update prompts on launch.

---

## What's Changed in v0.3.0

### 1. Language Levels Screen & Gate Test Progression
- **Per-Language Level Frameworks (`LanguageLevelsView`)**:
  - Added major proficiency level ladders tailored to each language family: **Japanese (`JLPT N5–N1`)**, **European & RTL (`CEFR A1–C2`)**, **Chinese (`HSK 1–6`)**, **Korean (`TOPIK I–II`)**, and **Indian Languages (`Prathamic–Visharad`)**.
  - Clicking an unlocked level opens its filtered Skill Path with an `All Levels` back bar.
- **Completion or Gate Test Unlocking**:
  - Higher levels remain locked until the previous level is mastered or its **Gate Test** (8 sampled exercises, **70%+** pass threshold) is passed.
- **Automatic Coming Soon Detection**:
  - Levels with no curriculum nodes installed yet automatically display **COMING SOON** without manual flags.

---

### 2. Writing Studio Polish & Unit-Gated Kanji
- **Kanji Categorized by Units & Node-Gated**:
  - Grouped Kanji tiles under their corresponding Skill Path units (`Unit 1`, `Unit 2`, `Unit 3`, ...).
  - Locked Kanji now stay locked with a lock badge until their Skill Path node is unlocked, and are excluded from **Overall Review** until unlocked and practiced.
- **Cleaner Studio Header & Switcher**:
  - Removed the stray review count badge from the **Writing Studio** tab button.
  - Removed course version numbers from the **Your Languages** switcher sheet.

---

### 3. Automatic Background Language Updates & Launch App Updates
- **Silent Background Language Updates**:
  - Installed language packs now download and apply delta updates (including split writing stroke files) automatically in the background on startup without blocking the UI.
- **Reliable Launch App-Update Prompt**:
  - Fixed the startup update check race condition so `UpdateFullScreen` appears reliably upon opening the app whenever a new GitHub release is available.
