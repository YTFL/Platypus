#!/usr/bin/env python3
"""
Clarifies English contexts for は vs が question-word screens (誰が/誰ですか/
どなたですか/どれが) across Nodes 03, 04, and 05, plus matching metadata,
and bumps the Japanese course pack to v1.0.2 for OTA delta updates.
"""

import json
import os

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
COURSES_DIR = os.path.join(REPO_ROOT, "courses")
JP_DIR = os.path.join(COURSES_DIR, "japanese")

UPDATES = {
    "SCR-N5-03-L1-12": {
        "prompt": "Looking at several items, you want to know which one is the book: 'どれ[___]本ですか。'",
        "target_sentence_en": "Which one here is the book? (identifying from a group)",
        "hint": "Question word どれ can never take は; use focus particle が to single out the book among items (本はどれですか asks about the book as topic).",
    },
    "SCR-N5-03-L3-01": {
        "explanation": "Stand-alone demonstratives act as the topic before は. Use focus particle が with どれ when picking from a group (e.g. 'Which one here is the book?'), versus topic は in '本はどれですか。' ('As for the book, which one is it?').",
        "target_sentence_en": "That over there is a pen. Which one here is the book?",
    },
    "SCR-N5-03-L3-05": {
        "prompt": "Build (looking at a pile of items): 'Which one here is the book?'",
        "target_sentence_en": "Which one here is the book? (identifying from a group)",
        "hint": "Use focus が after どれ when picking out which item is the book (unlike topic は in 本はどれですか).",
    },
    "SCR-N5-03-L3-06": {
        "prompt": "Build (looking at items on a desk): 'Which one here is the pen?'",
        "target_sentence_en": "Which one here is the pen? (identifying from a group)",
        "hint": "Use focus が after どれ when identifying which item is the pen (unlike topic は in ペンはどれですか).",
    },
    "SCR-N5-03-L4-05": {
        "prompt": "Looking at several items — 'which one here' is the book?",
        "target_sentence_en": "Which one here is the book? (identifying from a group)",
    },
    "SCR-N5-03-L4-06": {
        "prompt": "Looking at items on a desk — focus particle after どれ:",
        "target_sentence_en": "Which one here is the pen? (identifying from a group)",
    },
    "SCR-N5-03-L5-07": {
        "target_sentence_en": "Which one here is the pen? (identifying from a group)",
    },
    "SCR-N5-03-L5-12": {
        "target_sentence_en": "Which one here is the book? (identifying from a group)",
    },
    "SCR-N5-04-L1-09": {
        "prompt": "Pointing to someone across the room to ask their identity/role (polite): 'As for that person over there, who are they?'",
        "target_sentence_en": "Who is that person over there (their identity/role)? Is it Professor Tanaka?",
    },
    "SCR-N5-04-L1-14": {
        "prompt": "Asking about someone's identity/role (neutral): 'As for that person, who are they?'",
        "target_sentence_en": "Who is that person (their identity/role)?",
    },
    "SCR-N5-04-L3-06": {
        "prompt": "Build (asking someone's identity/role politely): 'As for that person over there, who are they?'",
        "target_sentence_en": "Who is that person over there (their identity/role)?",
    },
    "SCR-N5-04-L3-07": {
        "prompt": "Build (asking someone's identity/role, neutral): 'As for that person, who are they?'",
        "target_sentence_en": "Who is that person (their identity/role)?",
    },
    "SCR-N5-04-L3-13": {
        "prompt": "Build (in a room full of people, looking for Mr. Tanaka): 'Which person here is Mr. Tanaka?'",
        "target_sentence_en": "Which person here is Mr. Tanaka? (identifying in a group)",
        "hint": "Question word 誰 takes focus particle が when identifying someone in a group (田中さんは誰ですか instead asks about his role/identity: \"As for Mr. Tanaka, who is he?\").",
        "grammar_explanation": "誰が田中さんですか uses focus が to identify which person in a group is Mr. Tanaka. Compare with 田中さんは誰ですか, which uses topic は to ask about Mr. Tanaka's identity or role (e.g., \"He is the new manager\").",
    },
    "SCR-N5-04-L4-07": {
        "prompt": "Asking about a stranger's identity (polite 'person' word):",
        "target_sentence_en": "Who is that person over there (their identity/role)?",
    },
    "SCR-N5-04-L4-08": {
        "prompt": "Asking about someone standing near you (polite 'who'):",
        "target_sentence_en": "Who is this person (their identity/role)?",
    },
    "SCR-N5-04-L4-09": {
        "prompt": "Asking about someone's identity (neutral 'who'):",
        "target_sentence_en": "Who is that person (their identity/role)?",
    },
    "SCR-N5-04-L4-10": {
        "prompt": "In a room of people, asking which one is the teacher (particle after 誰):",
        "target_sentence_en": "Which person here is the teacher? (identifying in a group)",
        "hint": "Never put は on question word 誰 — use focus が to single out the teacher from a group (先生は誰ですか asks \"As for the teacher, who is it?\").",
    },
    "SCR-N5-04-L5-10": {
        "prompt": "Select the sentence meaning 'Which person here is the teacher?' (identifying in a group):",
        "target_sentence_en": "Which person here is the teacher? (identifying in a group)",
        "grammar_explanation": "誰が先生ですか uses focus が to pick out the teacher from a group. By contrast, 先生は誰ですか treats 先生 as the topic (\"As for the teacher, who is that person?\").",
    },
    "SCR-N5-05-L1-10": {
        "prompt": "Politely asking about someone's identity/role across the room: 'As for that person, who are they?'",
        "target_sentence_en": "Who is that person over there (their identity/role)?",
    },
    "SCR-N5-05-L3-07": {
        "prompt": "Build (picking from several items on the table): 'Which one here is the dictionary?'",
        "target_sentence_en": "Which one here is the dictionary? (identifying from a group)",
        "hint": "Use focus が after どれ to pick out which item is the dictionary (unlike topic は in 辞書はどれですか).",
    },
    "SCR-N5-05-L3-11": {
        "prompt": "Build (asking someone's identity/role politely): 'As for that person over there, who are they?'",
        "target_sentence_en": "Who is that person over there (their identity/role)?",
    },
    "SCR-N5-05-L3-13": {
        "prompt": "Build (walking into a meeting looking for Mr. Smith): 'Which person here is Mr. Smith?'",
        "target_sentence_en": "Which person here is Mr. Smith? (identifying in a group)",
        "hint": "Question word 誰 takes focus が when identifying someone in a group (スミスさんは誰ですか instead asks about his identity or role).",
        "grammar_explanation": "誰がスミスさんですか uses focus が to find which person in a group is Mr. Smith. Compare with スミスさんは誰ですか (\"As for Mr. Smith, who is he?\" — asking about his role/identity).",
    },
    "SCR-N5-05-L4-01": {
        "headline": "は vs が: Identity vs Identifying in a Group",
        "explanation": "Topic は vs Focus が! '田中さんは誰ですか。' asks about Mr. Tanaka's identity or role ('As for Mr. Tanaka, who is he?' — e.g. 'He's the new manager'). '誰が田中さんですか。' identifies him in a group ('Which person here is Mr. Tanaka?'). Question words like 誰 and どれ cannot take は, so Japanese forces が!",
        "grammar_explanation": "Use が after question words (誰が/どれが) to identify someone/something in a group. Use topic は (田中さんは誰ですか) when asking about a known person's identity or role.",
        "target_sentence_en": "Which person here is Mr. Tanaka? (identifying in a group)",
    },
    "SCR-N5-05-L4-06": {
        "prompt": "Looking at several items on the table — focus particle after どれ:",
        "target_sentence_en": "Which one here is the dictionary? (identifying from a group)",
    },
    "SCR-N5-05-L4-07": {
        "prompt": "In a room of students, asking which one is American (focus particle after 誰):",
        "target_sentence_en": "Which person here is American? (identifying in a group)",
        "hint": "Question word 誰 requires focus が to pick out the person from a group.",
    },
    "SCR-N5-05-L4-12": {
        "prompt": "Asking about someone standing near you (polite 'who'):",
        "target_sentence_en": "Who is this person (their identity/role)?",
    },
}


def main() -> None:
    updated = 0
    for n in (3, 4, 5):
        path = os.path.join(JP_DIR, "n5", f"node_N5_{n:02d}.json")
        with open(path, "r", encoding="utf-8") as f:
            doc = json.load(f)
        for lesson in doc["lessons"]:
            for screen in lesson["screens"]:
                sid = screen["screen_id"]
                if sid in UPDATES:
                    for k, v in UPDATES[sid].items():
                        screen[k] = v
                    updated += 1
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            json.dump(doc, f, ensure_ascii=False, indent=2)
            f.write("\n")

    cj_path = os.path.join(JP_DIR, "course.json")
    with open(cj_path, "r", encoding="utf-8") as f:
        cj = json.load(f)
    cj["course_version"] = "1.0.2"
    for node in cj["levels"][0]["nodes"]:
        if node["display_order"] in (3, 4, 5):
            node["content_version"] = "1.0.2"
        elif node["display_order"] % 5 == 0:
            node["content_version"] = "1.0.1"
    with open(cj_path, "w", encoding="utf-8", newline="\n") as f:
        json.dump(cj, f, ensure_ascii=False, indent=2)
        f.write("\n")

    cat_path = os.path.join(COURSES_DIR, "catalog.json")
    with open(cat_path, "r", encoding="utf-8") as f:
        cat = json.load(f)
    for c in cat["courses"]:
        if c["course_id"] == "japanese":
            c["course_version"] = "1.0.2"
    with open(cat_path, "w", encoding="utf-8", newline="\n") as f:
        json.dump(cat, f, ensure_ascii=False, indent=2)
        f.write("\n")

    print(f"[OK] Updated {updated} screens with explicit は vs が English context (course v1.0.2).")


if __name__ == "__main__":
    main()
