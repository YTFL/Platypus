#!/usr/bin/env python3
"""
Builds the entire Platypus JLPT N5 curriculum from scratch:
  1. Discards old courses/japanese/n5/ and courses/japanese/exams/
  2. Runs generate_batch_01_v3.py .. generate_batch_15_v3.py (75 nodes, 5,625 screens)
  3. Runs generate_batch_16_exams.py (5 Gateway Exams + 1 Full JLPT N5 Mock Exam)
  4. Validates every node & exam payload
  5. Writes courses/japanese/course.json (v1.0.0) and updates courses/catalog.json
"""

import importlib
import json
import os
import shutil
import sys
from typing import Any, Dict, List

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.abspath(os.path.join(SCRIPT_DIR, "..", "..", ".."))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

from common import (
    LATIN_SUBTEXT_CONFIG,
    SCHEMA_VERSION,
    TTS_ENGINE_CONFIG,
    validate_exam_payload,
    validate_node_payload,
)

COURSES_DIR = os.path.join(REPO_ROOT, "courses")
JP_DIR = os.path.join(COURSES_DIR, "japanese")
N5_DIR = os.path.join(JP_DIR, "n5")
EXAMS_DIR = os.path.join(JP_DIR, "exams")

COURSE_VERSION = "3.0.0"
CHANGELOG = (
    "Rebuilt all 15 Conversation Labs (75 conversations) as deep, coherent "
    "single-topic dialogues (10-11 interactive turns per path, 2-6 real "
    "branching decisions, 2 endings each) strictly scoped to prior taught "
    "nodes. Fixed 午前は -> ごぜんは kana conversion bug and eliminated all "
    "untaught kanji, katakana, and short topic-jumping chats."
)


def main() -> None:
    # Discard old Japanese N5 curriculum cleanly
    for target in (N5_DIR, EXAMS_DIR):
        if os.path.exists(target):
            shutil.rmtree(target)
    os.makedirs(N5_DIR, exist_ok=True)
    os.makedirs(EXAMS_DIR, exist_ok=True)

    # Load rebuilt branching Conversation Lab builders (15 labs, 75 chats)
    lab_builders = {}
    for mod_name in (
        "conversation_labs_05_15",
        "conversation_labs_20_30",
        "conversation_labs_35_45",
        "conversation_labs_50_60",
        "conversation_labs_65_75",
    ):
        lmod = importlib.import_module(mod_name)
        for attr in dir(lmod):
            if attr.startswith("build_lab_"):
                num = int(attr.split("_")[-1])
                lab_builders[num] = getattr(lmod, attr)
    assert len(lab_builders) == 15, f"Expected 15 lab builders, got {len(lab_builders)}"

    # Load は vs が context clarifications for grammar nodes (Nodes 03, 04)
    patch_mod = importlib.import_module("patch_question_contexts")
    context_updates = getattr(patch_mod, "UPDATES", {})

    all_nodes: Dict[str, Dict[str, Any]] = {}
    for batch_num in range(1, 16):
        mod_name = f"generate_batch_{batch_num:02d}_v3"
        fn_name = f"build_batch_{batch_num:02d}"
        mod = importlib.import_module(mod_name)
        builder = getattr(mod, fn_name)
        batch_docs = builder()
        assert len(batch_docs) == 5, f"{mod_name} produced {len(batch_docs)} nodes (expected 5)"
        for filename, node_doc in sorted(batch_docs.items()):
            order = node_doc["display_order"]
            if order in lab_builders:
                node_doc = lab_builders[order]()
            else:
                for lesson in node_doc["lessons"]:
                    for screen in lesson["screens"]:
                        patch = context_updates.get(screen["screen_id"])
                        if patch:
                            screen.update(patch)
            validate_node_payload(filename, node_doc)
            out_path = os.path.join(N5_DIR, filename)
            with open(out_path, "w", encoding="utf-8") as f:
                json.dump(node_doc, f, ensure_ascii=False, indent=2)
                f.write("\n")
            all_nodes[node_doc["node_id"]] = node_doc
        print(f"[BATCH {batch_num:02d}] Wrote & verified 5 nodes")

    assert len(all_nodes) == 75, f"Expected 75 nodes, got {len(all_nodes)}"

    # Build Batch 16 Exams
    exam_mod = importlib.import_module("generate_batch_16_exams")
    exam_docs = exam_mod.build_batch_16()
    exam_index: List[Dict[str, Any]] = []
    for filename, exam_doc in sorted(exam_docs.items()):
        validate_exam_payload(filename, exam_doc)
        out_path = os.path.join(EXAMS_DIR, filename)
        with open(out_path, "w", encoding="utf-8") as f:
            json.dump(exam_doc, f, ensure_ascii=False, indent=2)
            f.write("\n")
        exam_index.append({
            "exam_id": exam_doc["exam_id"],
            "exam_type": exam_doc["exam_type"],
            "title": exam_doc["title"],
            "unlocks_after_node": exam_doc["unlocks_after_node"],
            "scope_nodes": exam_doc["scope_nodes"],
            "total_questions": exam_doc["total_questions"],
            "time_limit_minutes": exam_doc["time_limit_minutes"],
            "pass_threshold_percent": exam_doc["pass_threshold_percent"],
            "file": f"exams/{filename}",
        })
    with open(os.path.join(EXAMS_DIR, "index.json"), "w", encoding="utf-8") as f:
        json.dump(
            {
                "schema_version": SCHEMA_VERSION,
                "hive_box_target": "exams_box",
                "course_version": COURSE_VERSION,
                "exams": exam_index,
            },
            f,
            ensure_ascii=False,
            indent=2,
        )
        f.write("\n")
    print(f"[BATCH 16] Wrote & verified {len(exam_docs)} exams")

    # Build courses/japanese/course.json
    ordered_nodes = sorted(all_nodes.values(), key=lambda n: n["display_order"])
    manifest_nodes = [
        {
            "node_id": n["node_id"],
            "slug": n["slug"],
            "display_order": n["display_order"],
            "content_version": COURSE_VERSION,
            "file": f"n5/node_N5_{n['display_order']:02d}.json",
        }
        for n in ordered_nodes
    ]
    # Preserve writing pack metadata if present in existing course.json
    existing_manifest_path = os.path.join(JP_DIR, "course.json")
    existing_manifest: Dict[str, Any] = {}
    if os.path.exists(existing_manifest_path):
        with open(existing_manifest_path, "r", encoding="utf-8") as f:
            existing_manifest = json.load(f)

    course_manifest = {
        "schema_version": SCHEMA_VERSION,
        "course_version": COURSE_VERSION,
        "changelog": CHANGELOG,
        "course_id": "japanese",
        "language": "Japanese",
        "native_name": "日本語",
        "locale": "ja-JP",
        "tts_engine_config": dict(TTS_ENGINE_CONFIG),
        "latin_subtext_config": dict(LATIN_SUBTEXT_CONFIG),
        "levels": [
            {
                "level_id": "N5",
                "slug": "n5",
                "title": "JLPT N5",
                "path": "n5",
                "display_order": 1,
                "nodes": manifest_nodes,
            }
        ],
        "exams": exam_index,
    }
    for wk in ("writing_strokes_file", "writing_scripts"):
        if wk in existing_manifest:
            course_manifest[wk] = existing_manifest[wk]
    with open(os.path.join(JP_DIR, "course.json"), "w", encoding="utf-8") as f:
        json.dump(course_manifest, f, ensure_ascii=False, indent=2)
        f.write("\n")

    # Update courses/catalog.json Japanese entry cleanly
    catalog_path = os.path.join(COURSES_DIR, "catalog.json")
    with open(catalog_path, "r", encoding="utf-8") as f:
        catalog = json.load(f)
    for entry in catalog["courses"]:
        if entry["course_id"] == "japanese":
            entry["course_version"] = COURSE_VERSION
            entry["total_nodes"] = 75
            entry["changelog"] = CHANGELOG
            break
    with open(catalog_path, "w", encoding="utf-8") as f:
        json.dump(catalog, f, ensure_ascii=False, indent=2)
        f.write("\n")

    # Summary stats
    total_lessons = sum(len(n["lessons"]) for n in ordered_nodes)
    total_screens = sum(len(l["screens"]) for n in ordered_nodes for l in n["lessons"])
    total_vocab = sum(len(n["core_vocabulary"]) for n in ordered_nodes)
    total_kv = sum(len(n["unlocked_kanji_variants"]) for n in ordered_nodes)
    print(
        f"\n[SUCCESS] Built complete JLPT N5 course v{COURSE_VERSION}:\n"
        f"  Nodes: {len(ordered_nodes)} (60 grammar + 15 milestone labs)\n"
        f"  Lessons: {total_lessons}\n"
        f"  Screens: {total_screens}\n"
        f"  Core Vocab Entries: {total_vocab}\n"
        f"  Kanji Variants Unlocked: {total_kv}\n"
        f"  Exams: {len(exam_docs)} (5 Gateway + 1 Full Mock)"
    )


if __name__ == "__main__":
    main()
