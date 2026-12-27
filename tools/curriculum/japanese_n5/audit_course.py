#!/usr/bin/env python3
"""
Independent deep QA audit across ALL generated Japanese N5 JSON files.
Checks schema, global uniqueness, cross-node kanji/vocab references, kana purity,
romaji macron-free ASCII, katakana loanword rules, exam links, and linguistic traps.
"""

import json
import os
import re
import sys
from collections import Counter
from typing import Dict, List, Set

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.abspath(os.path.join(SCRIPT_DIR, "..", "..", ".."))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

from common import (
    ASCII_LETTER_RE,
    KANJI_OR_KATAKANA_RE,
    MACRON_RE,
    PURE_KATAKANA_RE,
    VALID_READING_TYPES,
    validate_exam_payload,
    validate_node_payload,
)
from curriculum_registry import NODE_META

JP_DIR = os.path.join(REPO_ROOT, "courses", "japanese")
N5_DIR = os.path.join(JP_DIR, "n5")
EXAMS_DIR = os.path.join(JP_DIR, "exams")


def main() -> None:
    errors: List[str] = []
    warnings: List[str] = []

    manifest_path = os.path.join(JP_DIR, "course.json")
    with open(manifest_path, "r", encoding="utf-8") as f:
        manifest = json.load(f)

    nodes_list = manifest["levels"][0]["nodes"]
    if len(nodes_list) != 75:
        errors.append(f"course.json lists {len(nodes_list)} nodes (expected 75)")

    seen_vocab_ids: Set[str] = set()
    seen_kv_ids: Set[str] = set()
    seen_screen_ids: Set[str] = set()
    seen_lesson_ids: Set[str] = set()
    unlocked_vocab_so_far: Set[str] = set()
    unlocked_kv_so_far: Set[str] = set()
    unique_kanji_chars: Set[str] = set()
    total_screens = 0
    total_lessons = 0
    total_labs = 0
    total_chats = 0
    total_chat_turns = 0
    total_chat_endings = 0
    screen_type_counts: Counter = Counter()
    allowed_kanji_so_far: Set[str] = set()
    allowed_kata_so_far: Set[str] = set()
    kanji_char_re = re.compile(r"[\u4E00-\u9FFF\u3400-\u4DBF]")
    kata_word_re = re.compile(r"[\u30A1-\u30FA\u30FC\u30FD-\u30FF]{2,}")

    for idx in range(1, 76):
        fn = f"node_N5_{idx:02d}.json"
        path = os.path.join(N5_DIR, fn)
        if not os.path.exists(path):
            errors.append(f"Missing node file: {fn}")
            continue

        with open(path, "r", encoding="utf-8") as f:
            doc = json.load(f)

        try:
            validate_node_payload(fn, doc)
        except AssertionError as e:
            errors.append(str(e))

        expected_slug, expected_title, expected_lab = NODE_META[idx]
        if doc["slug"] != expected_slug:
            warnings.append(f"{fn}: slug '{doc['slug']}' differs from plan '{expected_slug}'")
        if doc["is_conversation_milestone_lab"] != expected_lab:
            errors.append(f"{fn}: is_conversation_milestone_lab={doc['is_conversation_milestone_lab']} != {expected_lab}")
        if doc["is_conversation_milestone_lab"]:
            total_labs += 1

        # Check prereqs exist
        for pre in doc["prerequisites"]:
            pnum = int(pre.split("-")[-1])
            if pnum >= idx:
                errors.append(f"{fn}: prerequisite {pre} is not earlier than node {idx}")

        # Track vocab & kanji unlocks
        for v in doc["core_vocabulary"]:
            vid = v["vocab_id"]
            if vid in seen_vocab_ids:
                errors.append(f"{fn}: duplicate global vocab_id {vid}")
            seen_vocab_ids.add(vid)
            unlocked_vocab_so_far.add(vid)
            if v.get("kanji") and PURE_KATAKANA_RE.match(v["kanji"]):
                errors.append(f"{fn}: Katakana in kanji field for {vid}")
            if not doc["is_conversation_milestone_lab"]:
                for kc in kanji_char_re.findall((v.get("kanji") or "") + (v.get("surface_text") or "")):
                    allowed_kanji_so_far.add(kc)
                for kw in kata_word_re.findall(v.get("surface_text") or ""):
                    allowed_kata_so_far.add(kw)

        for kv in doc["unlocked_kanji_variants"]:
            kvid = kv["variant_id"]
            if kvid in seen_kv_ids:
                errors.append(f"{fn}: duplicate global kanji variant_id {kvid}")
            seen_kv_ids.add(kvid)
            unlocked_kv_so_far.add(kvid)
            unique_kanji_chars.add(kv["kanji_char"])
            if not doc["is_conversation_milestone_lab"]:
                allowed_kanji_so_far.add(kv["kanji_char"])
                for cw in kv.get("unlocked_compound_words", []):
                    for kc in kanji_char_re.findall(cw.get("kanji", "")):
                        allowed_kanji_so_far.add(kc)
            if kv["reading_type"] not in VALID_READING_TYPES:
                errors.append(f"{fn}: invalid reading_type {kv['reading_type']}")

        for lesson in doc["lessons"]:
            total_lessons += 1
            lid = lesson["lesson_id"]
            if lid in seen_lesson_ids:
                errors.append(f"{fn}: duplicate global lesson_id {lid}")
            seen_lesson_ids.add(lid)

            for s in lesson["screens"]:
                total_screens += 1
                sid = s["screen_id"]
                if sid in seen_screen_ids:
                    errors.append(f"{fn}: duplicate global screen_id {sid}")
                seen_screen_ids.add(sid)
                screen_type_counts[s["screen_type"]] += 1

                if s["screen_type"] == "CONVERSATION_CHAT":
                    total_chats += 1
                    chat = s["conversation_chat"]
                    turns = chat["turns"]
                    total_chat_turns += len(turns)
                    total_chat_endings += sum(1 for t in turns.values() if t.get("is_end"))
                    # Strict prior-knowledge boundary check!
                    for tid, t in turns.items():
                        texts_to_check = [m["text"] for m in t.get("messages", [])]
                        texts_to_check += [o["text"] for o in t.get("options", [])]
                        for txt in texts_to_check:
                            for kc in kanji_char_re.findall(txt):
                                if kc not in allowed_kanji_so_far:
                                    errors.append(
                                        f"{fn} {sid}.{tid}: untaught kanji '{kc}' in '{txt}'"
                                    )
                            for kw in kata_word_re.findall(txt):
                                if kw not in allowed_kata_so_far:
                                    errors.append(
                                        f"{fn} {sid}.{tid}: untaught katakana '{kw}' in '{txt}'"
                                    )
                    continue

                # Record taught kanji/katakana from grammar nodes strictly BEFORE labs
                if not doc["is_conversation_milestone_lab"]:
                    for t in (s.get("target_sentence_ja") or "", s.get("sentence_with_blank") or ""):
                        for kc in kanji_char_re.findall(t):
                            allowed_kanji_so_far.add(kc)
                        for kw in kata_word_re.findall(t):
                            allowed_kata_so_far.add(kw)

                # Cross-node ref checks
                for vr in s.get("vocab_refs", []):
                    if vr not in unlocked_vocab_so_far:
                        warnings.append(f"{fn} {sid}: vocab_ref '{vr}' not yet unlocked")
                for kr in s.get("kanji_variant_refs", []):
                    if kr not in unlocked_kv_so_far:
                        warnings.append(f"{fn} {sid}: kanji_variant_ref '{kr}' not yet unlocked")

                # Check target_sentence_ja for suspicious double particles or placeholder leaks
                tja = s.get("target_sentence_ja") or ""
                for bad_pat in ("TODO", "FIXME", "TBD", "PLACEHOLDER", "???", "ですではありません", "歩いてで"):
                    if bad_pat in tja:
                        errors.append(f"{fn} {sid}: suspicious pattern '{bad_pat}' in '{tja}'")

                # Check cloze option sanity
                if s["screen_type"] == "EXERCISE_CLOZE":
                    swb = s["sentence_with_blank"]
                    if swb.count("[___]") != 1:
                        warnings.append(f"{fn} {sid}: cloze has {swb.count('[___]')} blanks")

    # Audit exams
    expected_exams = [
        ("GW-N5-01.json", 30, 20, 75),
        ("GW-N5-02.json", 35, 25, 75),
        ("GW-N5-03.json", 40, 30, 75),
        ("GW-N5-04.json", 40, 30, 75),
        ("GW-N5-05.json", 45, 35, 80),
        ("MOCK-N5-FINAL.json", 91, 90, 44),
    ]
    total_exam_q = 0
    for fn, exp_q, exp_min, exp_pass in expected_exams:
        path = os.path.join(EXAMS_DIR, fn)
        if not os.path.exists(path):
            errors.append(f"Missing exam file: {fn}")
            continue
        with open(path, "r", encoding="utf-8") as f:
            edoc = json.load(f)
        try:
            validate_exam_payload(fn, edoc)
        except AssertionError as e:
            errors.append(str(e))
        if edoc["total_questions"] != exp_q:
            errors.append(f"{fn}: total_questions {edoc['total_questions']} != {exp_q}")
        if edoc["time_limit_minutes"] != exp_min:
            errors.append(f"{fn}: time_limit_minutes {edoc['time_limit_minutes']} != {exp_min}")
        total_exam_q += edoc["total_questions"]

    # Check catalog.json sync
    with open(os.path.join(REPO_ROOT, "courses", "catalog.json"), "r", encoding="utf-8") as f:
        cat = json.load(f)
    jp_cat = next(c for c in cat["courses"] if c["course_id"] == "japanese")
    if jp_cat["total_nodes"] != 75:
        errors.append(f"catalog.json total_nodes={jp_cat['total_nodes']} != 75")
    if jp_cat["course_version"] != manifest["course_version"]:
        errors.append(f"catalog.json version mismatch: {jp_cat['course_version']} != {manifest['course_version']}")

    print("=== JLPT N5 DEEP AUDIT REPORT ===")
    print(f"Nodes: {len(nodes_list)} | Milestone Labs: {total_labs} | Lessons: {total_lessons} | Screens: {total_screens}")
    print(f"Branching Chats: {total_chats} | Total Turns: {total_chat_turns} | Total Endings: {total_chat_endings}")
    print(f"Unique Core Vocab IDs: {len(seen_vocab_ids)}")
    print(f"Unique Kanji Variants: {len(seen_kv_ids)} across {len(unique_kanji_chars)} distinct kanji characters")
    print(f"Exam Questions Total: {total_exam_q}")
    print("Screen Type Distribution:")
    for st, cnt in sorted(screen_type_counts.items()):
        print(f"  {st}: {cnt}")
    print(f"Warnings: {len(warnings)}")
    for w in warnings[:20]:
        print(f"  [WARN] {w}")
    if len(warnings) > 20:
        print(f"  ... ({len(warnings) - 20} more warnings)")
    print(f"Errors: {len(errors)}")
    for e in errors[:50]:
        print(f"  [ERR] {e}")
    if errors:
        sys.exit(1)
    print("\n[AUDIT PASSED] Zero errors!")


if __name__ == "__main__":
    main()
