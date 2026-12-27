# Platypus Version 0.6.2 Release Notes

**Release Date:** December 27, 2026  
**Milestone:** v0.6.2 Pre-release  
**Package ID:** `ytfl.platypus.app`  
**License:** GNU General Public License v3.0 (GPL-3.0)  

---

## Bug Fixes
- **All Conversation Lab messages now play sequentially**: fixed `_maybeAutoSpeakTurn` in `ChatConversationScreen` so every partner bubble in a turn (1st, 2nd, 3rd, and closing messages) is spoken aloud in order instead of only the first message
- **Android TTS queueing (`QUEUE_ADD`)**: updated `MainActivity.kt` and `NativeTtsService.speak(..., queue: bool)` with proper utterance queueing and a `pendingSpeakQueue` list so follow-up replies never cut off previous messages

---

## Installation
Download `app-release.apk` from this GitHub Pre-release and install it on your Android device (or update directly from `Settings -> App Updates`).

---

For full history see `CHANGELOG.md`.
