# Platypus

An unbloated, offline-first, modular Android language learning engine (`ytfl.platypus.app`).

Instead of bundling every language into a massive binary, Platypus ships a language-agnostic core (`LanguageAdapter`) and downloads only the courses you study on demand from GitHub — with independent delta course updates, Android Native Text-to-Speech, and FSRS spaced repetition.

---

## Features

- **Modular 12-Language Registry:** Ships with **Japanese (JLPT N5 v0.1.0)** — 15 nodes, 75 lessons, 1,125 screens — ready to install on demand, with 11 upcoming languages (`Chinese`, `Korean`, `Spanish`, `German`, `Esperanto`, `Hindi`, `Telugu`, `Kannada`, `Tamil`, `Arabic`, `Urdu`) listed cleanly.
- **Independent Course Content Updates:** Automatic delta updates for installed language packs without resetting Active Learning Days, XP, or FSRS progress.
- **7 Interactive Lesson Modalities:** `VOCAB_INTRO`, `SYNTAX_FORMULA`, `EXERCISE_MULTIPLE_CHOICE`, `EXERCISE_CLOZE`, `EXERCISE_WORD_BANK`, `EXERCISE_MATCH_PAIRS` (Sattolo's derangement shuffle), and `EXERCISE_CONVERSATIONAL_TURN`.
- **Per-Character Romaji (`RubyAnnotatedText`):** Hepburn ASCII Romaji rendered directly beneath individual kana, mora, and kanji compounds across all lesson screens, with a top-bar toggle.
- **Android Native Text-to-Speech:** Zero-bloat playback via Android's built-in `TextToSpeech` engine with normal/slow (`0.65x`) speed, adjustable speed multiplier (`0.70x`–`1.30x`), and auto-play controls.
- **Non-Punitive Progress & FSRS:** Tracks **Active Learning Days** (increments once per calendar day on lesson completion, never resets on missed days), **Total XP**, FSRS spaced-repetition intervals, and a local Lesson Audit Log.
- **Built-In App Self-Updater:** Checks `update.json` and GitHub Releases (`YTFL/Platypus`) and installs APK updates directly via `FileProvider`.
- **Neutral Graphite & Terracotta UI:** Tactile retro-2008 dark interface with a 3-tab floating capsule navigation bar (`Language`, `Profile`, `Settings`).

---

## Tech Stack

- **Framework:** Flutter (Android-only, `ytfl.platypus.app`)
- **State Management:** Riverpod (`flutter_riverpod`)
- **Local Storage:** Hive (`hive`, `hive_flutter`)
- **Native Integrations:** Kotlin `MethodChannel` & `EventChannel` for Android `TextToSpeech` and APK `FileProvider` installation

---

## Development

```powershell
flutter pub get
flutter analyze
flutter test
flutter build apk --release
```

---

## License

Licensed under the **GNU General Public License v3.0 (GPL-3.0)**. See [LICENSE](LICENSE).
