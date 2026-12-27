# Platypus Version 0.6.1 Release Notes

**Release Date:** December 27, 2026  
**Milestone:** v0.6.1 Pre-release  
**Package ID:** `ytfl.platypus.app`  
**License:** GNU General Public License v3.0 (GPL-3.0)  

---

## Overview

Platypus **v0.6.1** fixes course update failures caused by concurrent background/manual staging collisions and transient network drops, speeds up 75-node updates with bounded parallel batches, and bypasses GitHub's 5-minute CDN cache so app and language updates show up immediately.

---

## Changes
- **Script-scoped Overall Review**: moved the **Overall Review** card below the script tab switcher in **Writing Studio** so each tab reviews only mastered characters from that active script (generalized for any language pack, with no explicit script names in the card label)

## Bug Fixes
- **Eliminated concurrent update race condition**: tapping **Update Pack** while a silent background course update is already running now cleanly joins the in-flight update instead of colliding on the shared `.staging` directory
- **Unique staging directory per download** (`.staging_<micros>`) with guaranteed `finally` cleanup
- **Automatic retries + faster parallel downloads**: retries transient HTTP/network failures up to 3 times with backoff and downloads nodes in bounded parallel batches of 6
- **Explicit UTF-8 decoding** (`utf8.decode(res.bodyBytes)`) for all remote manifests, nodes, `romanizer.json`, and writing packs
- **Instant update checks**: added `_t=<timestamp>` cache-busting and `Cache-Control: no-cache` to `update.json` and all course pack fetches (bypassing GitHub's `max-age=300` CDN cache)
- **Better diagnostics**: logs full course update failure exceptions and stack traces via `debugPrint`

---

## Installation
Download `app-release.apk` from this GitHub Pre-release and install it on your Android device (or update directly from `Settings -> App Updates`).

---

For full history see `CHANGELOG.md`.
