#!/usr/bin/env python3
"""
Generator for Platypus JLPT N5 Batch 02 (N5-NODE-06 through N5-NODE-10).
Schema: 3.0.0-hive

Nodes:
  N5-NODE-06: genitive-particle-no-possession
  N5-NODE-07: spatial-coordinates-koko-soko-asoko
  N5-NODE-08: additive-particle-mo
  N5-NODE-09: negative-deixis-polar-discrimination
  N5-NODE-10: conversation-milestone-lab-02 (Milestone Lab: 0 new vocab/kanji)
"""

import os
import sys
from typing import Any, Dict, List

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

from common import (
    annotate_node_telemetry,
    build_standard_node,
    make_vocab,
    register_kana_tokens,
    validate_node_payload,
)
from curriculum_registry import NODE_META, kv_entry, prerequisites_for, vocab_id

register_kana_tokens({
    "すみません": "すみません",
    "ありがとう": "ありがとう",
    "ありがとうございます": "ありがとうございます",
    "まちがい": "まちがい",
    "ちがいます": "ちがいます",
    "ほんとう": "ほんとう",
    "じゃありません": "じゃありません",
})


def _node_06() -> Dict[str, Any]:
    nid = "N5-NODE-06"
    slug, title, is_lab = NODE_META[6]
    vocab = [
        make_vocab(vocab_id(6, 1), "だいがく", "大学", "daigaku", "university", "noun", "0 (heiban)"),
        make_vocab(vocab_id(6, 2), "くるま", "車", "kuruma", "car", "noun", "0 (heiban)"),
        make_vocab(vocab_id(6, 3), "ともだち", "友達", "tomodachi", "friend", "noun", "0 (heiban)"),
        make_vocab(vocab_id(6, 4), "わたしの", "私の", "watashi no", "my / mine", "phrase", "0 (heiban)"),
        make_vocab(vocab_id(6, 5), "だれの", "誰の", "dare no", "whose", "phrase", "1 (atamadaka)"),
    ]
    kanji = [
        kv_entry(
            "大", nid, 1, "onyomi", "だい", "dai", "big / great (university)",
            [{"kanji": "大学", "kana": "だいがく", "romaji": "daigaku", "english": "university"}],
            [{"variant_id": "KANJI-N5-013-V2", "reading_type": "kunyomi", "reading_kana": "おお.きい", "hint": "Big (Node 41)"}],
        ),
        kv_entry(
            "車", nid, 1, "kunyomi", "くるま", "kuruma", "car / wheel",
            [{"kanji": "車", "kana": "くるま", "romaji": "kuruma", "english": "car"}],
            [{"variant_id": "KANJI-N5-014-V2", "reading_type": "onyomi", "reading_kana": "しゃ", "hint": "Vehicle (電車, Node 22)"}],
        ),
        kv_entry(
            "友", nid, 1, "kunyomi", "とも", "tomo", "friend",
            [{"kanji": "友達", "kana": "ともだち", "romaji": "tomodachi", "english": "friend"}],
        ),
    ]

    return build_standard_node(
        node_id=nid,
        batch_number=2,
        slug=slug,
        title=title,
        display_order=6,
        is_lab=is_lab,
        prerequisites=prerequisites_for(6),
        pedagogical_focus="Express possession, affiliation, and pronoun substitution using [N1] の [N2], 私の, and 誰の (e.g., これは私のです).",
        grammar_summary={
            "rule_id": "GR-N5-06",
            "name": "Genitive & Possessive Particle の",
            "syntax_pattern": "[N1] の [N2] / 私の / 誰の",
            "explanation": "Connect two nouns with の so that [N1] modifies, owns, or frames [N2] (e.g., 私の本 = my book, 大学の先生 = university teacher). When the noun is clear from context, drop it: これは私のです (This is mine).",
            "particle_mechanics": "の works in modifier-head order (owner の object). Always place the owner BEFORE の and the owned item AFTER の.",
        },
        core_vocabulary=vocab,
        unlocked_kanji_variants=kanji,
        lesson_titles=[
            "Ownership & Affiliation with の",
            "Not Mine: Negative Possession",
            "Assembling の Noun Phrases",
            "の vs は vs が Cloze",
            "Lost Items & Affiliation Mastery",
        ],
        l1_syntax=(
            "Pattern: [N1] の [N2] & [Owner] のです",
            "Place the owner or affiliation before の and the item after の. Omit [N2] when both speakers already know it.",
            "これは私の車です。",
            "Kore wa watashi no kuruma desu.",
            "This is my car.",
        ),
        l1_pairs=[
            ("大学", "daigaku", "university"),
            ("車", "kuruma", "car"),
            ("友達", "tomodachi", "friend"),
            ("私の", "watashi no", "my / mine"),
            ("誰の", "dare no", "whose"),
        ],
        l1_mcs=[
            ("How do you say 'my book'?", "これは私の本です。", "Kore wa watashi no hon desu.", "This is my book.", "私の本", [("本私の", "Wrong order: owner comes first."), ("私は本", "は marks a topic, not possession."), ("私を本", "を marks a direct object.")], "Owner + の + item = 私の本."),
            ("Ask 'Whose umbrella is this?'", "これは誰の傘ですか。", "Kore wa dare no kasa desu ka.", "Whose umbrella is this?", "これは誰の傘ですか。", [("これは誰傘ですか。", "Missing possessive の after 誰."), ("これは誰が傘ですか。", "Use の for possession."), ("これはどの傘ですか。", "Asks 'which umbrella?'")], "誰 + の + 傘."),
            ("Say 'That is mine' without repeating the noun:", "それは私のです。", "Sore wa watashi no desu.", "That is mine.", "それは私のです。", [("それは私です。", "Means 'That is me.'"), ("それは私はです。", "Invalid particle."), ("それは私のですの。", "Duplicate の.")], "Keep の to turn 私 into 'mine'."),
            ("What does 大学の先生 mean?", "スミスさんは大学の先生です。", "Sumisu-san wa daigaku no sensei desu.", "Smith is a university teacher.", "university teacher", [("teacher's university", "Order is modifier の head."), ("high school student", "大学 is university."), ("friend of a student", "Not mentioned.")], "大学 modifies 先生."),
            ("Translate: 'That person is my friend.'", "あの方は私の友達です。", "Ano kata wa watashi no tomodachi desu.", "That person is my friend.", "あの方は私の友達です。", [("あの方は友達の私です。", "Means 'my friend's me'."), ("あの方は私は友達です。", "Wrong particle."), ("あの方は誰の友達です。", "Question word without か.")], "私の + 友達."),
            ("Select the reading of 大学:", "私は大学の学生です。", "Watashi wa daigaku no gakusei desu.", "I am a university student.", "だいがく", [("おおがく", "Uses onyomi だい here."), ("たいがく", "Incorrect."), ("だいがっこう", "Incorrect.")], "大 (だい) + 学 (がく)."),
            ("Select the reading of 車:", "あれは田中さんの車です。", "Are wa Tanaka-san no kuruma desu.", "That over there is Tanaka's car.", "くるま", [("しゃ", "Used in compounds like 電車."), ("じしょ", "辞書."), ("でんしゃ", "電車 means train.")], "Standalone car = くるま."),
            ("Choose the natural translation of 日本語の本:", "これは日本語の本です。", "Kore wa nihongo no hon desu.", "This is a Japanese book.", "a Japanese-language book", [("a book from Japan only", "日本語 means Japanese language."), ("a dictionary", "Dictionary is 辞書."), ("a Japanese person", "日本人.")], "の links topic/subject of a book too."),
        ],
        l2_syntax=(
            "Pattern: これは [Owner] の [N] ではありません",
            "Deny ownership politely by replacing です with ではありません after the possessed noun or standalone の.",
            "この傘は私のではありません。",
            "Kono kasa wa watashi no dewa arimasen.",
            "This umbrella is not mine.",
        ),
        l2_pairs=[
            ("私のです", "watashi no desu", "it is mine"),
            ("私のではありません", "watashi no dewa arimasen", "it is not mine"),
            ("田中さんの車", "Tanaka-san no kuruma", "Tanaka's car"),
            ("友達の本", "tomodachi no hon", "friend's book"),
            ("誰の時計", "dare no tokei", "whose watch"),
        ],
        l2_mcs=[
            ("Say 'This pen is not mine.'", "このペンは私のではありません。", "Kono pen wa watashi no dewa arimasen.", "This pen is not mine.", "このペンは私のではありません。", [("このペンは私ではありません。", "Says 'This pen is not me.'"), ("このペンは私のです。", "Affirmative."), ("これは私のペンです。", "Affirmative.")], "Keep の right before ではありません."),
            ("Say 'That car is not Mr. Tanaka's.'", "あの車は田中さんのではありません。", "Ano kuruma wa Tanaka-san no dewa arimasen.", "That car is not Mr. Tanaka's.", "あの車は田中さんのではありません。", [("あの車は田中さんではありません。", "Says 'That car is not Tanaka.'"), ("あの車は田中さんの車です。", "Affirmative."), ("あの車はスミスさんのではありません。", "Wrong owner.")], "田中さんの + ではありません."),
            ("Reply to 'この辞書はあなたのですか。' when it belongs to a friend:", "いいえ、私のではありません。友達のです。", "Iie, watashi no dewa arimasen. Tomodachi no desu.", "No, it is not mine. It is my friend's.", "いいえ、私のではありません。友達のです。", [("いいえ、私ではありません。", "Drops の."), ("はい、友達のです。", "Polarity clash."), ("いいえ、友達のではありません。", "Denies friend's.")], "Always keep の when substituting a noun."),
            ("Say 'Mr. Smith is not my teacher.'", "スミスさんは私の先生ではありません。", "Sumisu-san wa watashi no sensei dewa arimasen.", "Smith is not my teacher.", "スミスさんは私の先生ではありません。", [("スミスさんは私の学生ではありません。", "Student."), ("スミスさんは私の先生です。", "Affirmative."), ("スミスさんは先生の私ではありません。", "Reversed modifier.")], "私の先生 + ではありません."),
            ("Pick the valid denial of affiliation ('Ken is not a university student'):", "ケンさんは大学の学生ではありません。", "Ken-san wa daigaku no gakusei dewa arimasen.", "Ken is not a university student.", "ケンさんは大学の学生ではありません。", [("ケンさんは学生の大学ではありません。", "Reversed."), ("ケンさんは大学の先生ではありません。", "Teacher."), ("ケンさんは大学の学生です。", "Affirmative.")], "大学の学生 + ではありません."),
            ("Choose the polite negative question 'Isn't this your umbrella?'", "この傘はあなたのではありませんか。", "Kono kasa wa anata no dewa arimasen ka.", "Isn't this umbrella yours?", "この傘はあなたのではありませんか。", [("この傘はあなたですか。", "Asks if the umbrella is you!"), ("この傘はあなたのですか。", "Affirmative question."), ("この傘はあなたのではありません。", "Statement.")], "Use あなたのではありません + か."),
            ("Say 'That watch is not my friend's.'", "その時計は友達のではありません。", "Sono tokei wa tomodachi no dewa arimasen.", "That watch is not my friend's.", "その時計は友達のではありません。", [("その時計は友達ではありません。", "Drops の."), ("この時計は友達のではありません。", "Uses この."), ("その時計は友達のです。", "Affirmative.")], "友達の + ではありません."),
            ("Choose the sentence that does NOT accidentally equate a person with an object:", "これは田中さんのではありません。", "Kore wa Tanaka-san no dewa arimasen.", "This is not Tanaka's.", "これは田中さんのではありません。", [("これは田中さんではありません。", "Says 'This is not Tanaka (the person).'"), ("これは田中さんはではありません。", "Invalid particles."), ("これは田中さんがではありません。", "Invalid particles.")], "の stands in for the missing object noun."),
            ("Translate: 'That person is not Tanaka's friend.'", "あの方は田中さんの友達ではありません。", "Ano kata wa Tanaka-san no tomodachi dewa arimasen.", "That person is not Tanaka's friend.", "あの方は田中さんの友達ではありません。", [("あの方は田中さんの先生ではありません。", "Teacher."), ("あの方は田中さんの友達です。", "Affirmative."), ("あの方は友達の田中さんではありません。", "Reversed.")], "田中さんの友達 + ではありません."),
            ("Pick the right contrast: 'This is not my book. It is Smith's.'", "これは私の本ではありません。スミスさんのです。", "Kore wa watashi no hon dewa arimasen. Sumisu-san no desu.", "This is not my book. It is Smith's.", "これは私の本ではありません。スミスさんのです。", [("これはスミスさんの本ではありません。私のです。", "Reversed."), ("これは私の本です。スミスさんのです。", "Contradictory."), ("これは私ではありません。スミスさんです。", "Drops の.")], "Negate 私の本, then state スミスさんのです."),
            ("Select the grammatical sentence:", "あの車は私のではありません。", "Ano kuruma wa watashi no dewa arimasen.", "That car is not mine.", "あの車は私のではありません。", [("あの車は私のでではありません。", "Duplicate で."), ("あの車は私ありません。", "Missing のでは."), ("あの車は私の車ではです。", "Invalid ending.")], "〜の + ではありません."),
            ("What does この辞書は先生のではありません。 mean?", "この辞書は先生のではありません。", "Kono jisho wa sensei no dewa arimasen.", "This dictionary is not the teacher's.", "This dictionary is not the teacher's.", [("This dictionary is the teacher's.", "Affirmative."), ("This is not a teacher.", "Misses の."), ("That umbrella is not mine.", "Wrong words.")], "先生の = the teacher's."),
            ("Deny ownership of a distant car:", "いいえ、あれは私の車ではありません。", "Iie, are wa watashi no kuruma dewa arimasen.", "No, that over there is not my car.", "いいえ、あれは私の車ではありません。", [("いいえ、これは私の車ではありません。", "Wrong distance."), ("はい、私の車ではありません。", "Polarity clash."), ("いいえ、あれは友達の車です。", "Doesn't negate 私の車.")], "Keep あれ + 私の車ではありません."),
        ],
        l3_syntax=(
            "Assemble: [Owner] の [Item] / [Owner] の です",
            "Place the owner BEFORE の and keep names and さん as separate tokens.",
            "これは誰の傘ですか。私のです。",
            "Kore wa dare no kasa desu ka. Watashi no desu.",
            "Whose umbrella is this? It is mine.",
        ),
        l3_wbs=[
            ("Build: 'This is my book.'", "これは私の本です。", "Kore wa watashi no hon desu.", "This is my book.", ["これ", "は", "私", "の", "本", "です"], ["誰"], "私 + の + 本."),
            ("Build: 'That is mine.'", "それは私のです。", "Sore wa watashi no desu.", "That is mine.", ["それ", "は", "私", "の", "です"], ["本"], "Keep の before です."),
            ("Build: 'Whose umbrella is this?'", "これは誰の傘ですか。", "Kore wa dare no kasa desu ka.", "Whose umbrella is this?", ["これ", "は", "誰", "の", "傘", "です", "か"], ["私"], "誰 + の + 傘."),
            ("Build: 'Whose car is that over there?'", "あれは誰の車ですか。", "Are wa dare no kuruma desu ka.", "Whose car is that over there?", ["あれ", "は", "誰", "の", "車", "です", "か"], ["どれ"], "誰 + の + 車."),
            ("Build: 'That is Mr. Tanaka's car.'", "あれは田中さんの車です。", "Are wa Tanaka-san no kuruma desu.", "That is Mr. Tanaka's car.", ["あれ", "は", "田中", "さん", "の", "車", "です"], ["スミス"], "田中 + さん + の + 車."),
            ("Build: 'This dictionary is Mr. Smith's.'", "この辞書はスミスさんのです。", "Kono jisho wa Sumisu-san no desu.", "This dictionary is Mr. Smith's.", ["この", "辞書", "は", "スミス", "さん", "の", "です"], ["これ"], "Keep スミス + さん + の."),
            ("Build: 'I am a university student.'", "私は大学の学生です。", "Watashi wa daigaku no gakusei desu.", "I am a university student.", ["私", "は", "大学", "の", "学生", "です"], ["先生"], "大学 + の + 学生."),
            ("Build: 'Mr. Smith is a university teacher.'", "スミスさんは大学の先生です。", "Sumisu-san wa daigaku no sensei desu.", "Smith is a university teacher.", ["スミス", "さん", "は", "大学", "の", "先生", "です"], ["学生"], "大学 + の + 先生."),
            ("Build: 'That person is my friend.'", "あの方は私の友達です。", "Ano kata wa watashi no tomodachi desu.", "That person is my friend.", ["あの", "方", "は", "私", "の", "友達", "です"], ["誰"], "あの + 方 + は + 私 + の + 友達."),
            ("Build: 'This watch is my friend's.'", "この時計は友達のです。", "Kono tokei wa tomodachi no desu.", "This watch is my friend's.", ["この", "時計", "は", "友達", "の", "です"], ["私"], "友達 + の + です."),
            ("Build: 'This pen is not mine.'", "このペンは私のではありません。", "Kono pen wa watashi no dewa arimasen.", "This pen is not mine.", ["この", "ペン", "は", "私", "の", "では", "ありません"], ["です"], "私 + の + では + ありません."),
            ("Build: 'That is not my friend's car.'", "それは友達の車ではありません。", "Sore wa tomodachi no kuruma dewa arimasen.", "That is not my friend's car.", ["それ", "は", "友達", "の", "車", "では", "ありません"], ["私"], "友達 + の + 車."),
            ("Build: 'Whose dictionary is this?'", "これは誰の辞書ですか。", "Kore wa dare no jisho desu ka.", "Whose dictionary is this?", ["これ", "は", "誰", "の", "辞書", "です", "か"], ["は"], "誰 + の + 辞書."),
            ("Build: 'Ken is Tanaka's friend.'", "ケンさんは田中さんの友達です。", "Ken-san wa Tanaka-san no tomodachi desu.", "Ken is Tanaka's friend.", ["ケン", "さん", "は", "田中", "さん", "の", "友達", "です"], ["私"], "ケンさん + は + 田中さん + の + 友達."),
        ],
        l4_syntax=(
            "Cloze Focus: Possessive Particle の",
            "Place の between owner/modifier and noun, and keep の when dropping the repeated noun.",
            "これは田中さんのです。",
            "Kore wa Tanaka-san no desu.",
            "This is Tanaka's.",
        ),
        l4_clozes=[
            ("Insert the possessive particle (my book):", "これは私[___]本です。", "これは私の本です。", "Kore wa watashi no hon desu.", "This is my book.", "の", [("は", "Topic marker."), ("が", "Subject marker."), ("を", "Object marker.")], "Link owner to noun with の."),
            ("Keep the pronoun substitution ('mine'):", "その傘は私[___]です。", "その傘は私のです。", "Sono kasa wa watashi no desu.", "That umbrella is mine.", "の", [("は", "Invalid before です."), ("が", "Invalid before です."), ("を", "Invalid before です.")], "私 + の = mine."),
            ("Ask 'whose' watch:", "これは誰[___]時計ですか。", "これは誰の時計ですか。", "Kore wa dare no tokei desu ka.", "Whose watch is this?", "の", [("が", "Would mean 'who is the watch?'"), ("は", "Forbidden after 誰."), ("か", "Goes at the end.")], "誰の = whose."),
            ("Link university and student:", "私は大学[___]学生です。", "私は大学の学生です。", "Watashi wa daigaku no gakusei desu.", "I am a university student.", "の", [("は", "Wrong connector."), ("に", "Location marker."), ("で", "Action location.")], "Use の to connect two nouns."),
            ("Link owner Tanaka and car:", "あれは田中さん[___]車です。", "あれは田中さんの車です。", "Are wa Tanaka-san no kuruma desu.", "That over there is Tanaka's car.", "の", [("は", "Topic marker."), ("を", "Object marker."), ("か", "Question marker.")], "田中さんの車 = Tanaka's car."),
            ("Insert the noun 'university':", "スミスさんは[___]の先生です。", "スミスさんは大学の先生です。", "Sumisu-san wa daigaku no sensei desu.", "Smith is a university teacher.", "大学", [("車", "Car."), ("友達", "Friend."), ("傘", "Umbrella.")], "大学 (daigaku) = university."),
            ("Insert the noun 'car':", "あれは友達の[___]です。", "あれは友達の車です。", "Are wa tomodachi no kuruma desu.", "That over there is my friend's car.", "車", [("大学", "University."), ("方", "Person."), ("誰", "Who.")], "車 (kuruma) = car."),
            ("Insert the noun 'friend':", "あの方は私の[___]です。", "あの方は私の友達です。", "Ano kata wa watashi no tomodachi desu.", "That person is my friend.", "友達", [("車", "Car."), ("大学", "University."), ("辞書", "Dictionary.")], "友達 (tomodachi) = friend."),
            ("Negative pronoun substitution:", "この辞書は私[___]ではありません。", "この辞書は私のではありません。", "Kono jisho wa watashi no dewa arimasen.", "This dictionary is not mine.", "の", [("は", "Would mean 'I am not this dictionary.'"), ("が", "Wrong particle."), ("か", "Question marker.")], "Keep の right before ではありません."),
            ("Topic particle after この車:", "この車[___]スミスさんのです。", "この車はスミスさんのです。", "Kono kuruma wa Sumisu-san no desu.", "This car is Smith's.", "は", [("の", "Don't link 車 to スミスさん backwards."), ("を", "Object marker."), ("に", "Location marker.")], "Topic この車 takes は."),
            ("Question word 'whose' (standalone):", "このペンは[___]ですか。", "このペンは誰のですか。", "Kono pen wa dare no desu ka.", "Whose pen is this?", "誰の", [("誰", "Would mean 'Who is this pen?'"), ("どれ", "Which one."), ("どの", "Needs a noun.")], "誰の = whose."),
            ("Affiliation modifier (Japanese book):", "これは日本語[___]本です。", "これは日本語の本です。", "Kore wa nihongo no hon desu.", "This is a Japanese book.", "の", [("は", "Topic."), ("を", "Object."), ("か", "Question.")], "の describes what a book is about."),
            ("Keep の after 友達:", "あの傘は友達[___]です。", "あの傘は友達のです。", "Ano kasa wa tomodachi no desu.", "That umbrella over there is my friend's.", "の", [("さん", "Not used after 友達."), ("は", "Wrong."), ("か", "Ending.")], "友達の = my friend's."),
            ("Polite question ending:", "これはあなたの辞書です[___]。", "これはあなたの辞書ですか。", "Kore wa anata no jisho desu ka.", "Is this your dictionary?", "か", [("の", "Not a question marker here."), ("ね", "Softener."), ("は", "Topic.")], "Yes/no questions end in か."),
        ],
        l5_syntax=(
            "Ownership & Affiliation Exchange",
            "Ask 誰の[N]ですか and answer concisely using [Owner]のです without repeating the noun.",
            "これは誰の車ですか。私のです。",
            "Kore wa dare no kuruma desu ka. Watashi no desu.",
            "Whose car is this? It is mine.",
        ),
        l5_pairs=[
            ("誰の傘ですか", "dare no kasa desu ka", "whose umbrella is it?"),
            ("私のです", "watashi no desu", "it is mine"),
            ("大学の友達", "daigaku no tomodachi", "university friend"),
            ("田中さんの車", "Tanaka-san no kuruma", "Tanaka's car"),
        ],
        l5_items=[
            {"kind": "conv", "scenario": "Lost umbrella desk", "partner": "ユキ", "partner_ja": "すみません。この傘はあなたのですか。", "partner_en": "Excuse me. Is this umbrella yours?", "prompt": "Say no, it is your friend's:", "ja": "いいえ、私のではありません。友達のです。", "rom": "Iie, watashi no dewa arimasen. Tomodachi no desu.", "en": "No, it is not mine. It is my friend's.", "dists": [("いいえ、私ではありません。", "Drops の."), ("はい、友達のです。", "Polarity clash."), ("誰の傘ですか。", "Avoids answering.")], "hint": "Keep の in both clauses."},
            {"kind": "conv", "scenario": "Parking lot", "partner": "ケン", "partner_ja": "あれは誰の車ですか。", "partner_en": "Whose car is that over there?", "prompt": "Reply that it is Mr. Tanaka's:", "ja": "あれは田中さんの車です。", "rom": "Are wa Tanaka-san no kuruma desu.", "en": "That over there is Mr. Tanaka's car.", "dists": [("あれは田中さんです。", "Says the car IS Tanaka."), ("これは私の車です。", "Wrong distance & owner."), ("誰の車ですか。", "Repeats question.")], "hint": "田中さん + の + 車です."},
            {"kind": "conv", "scenario": "Campus introduction", "partner": "マリア", "partner_ja": "あの方はどなたですか。", "partner_en": "Who is that person over there?", "prompt": "Introduce Smith as a university teacher:", "ja": "あの方はスミスさんです。大学の先生です。", "rom": "Ano kata wa Sumisu-san desu. Daigaku no sensei desu.", "en": "That person is Mr. Smith. He is a university teacher.", "dists": [("あの方は先生の大学です。", "Reversed の phrase."), ("あれはスミスです。", "Too blunt."), ("あの方は友達のではありません。", "Unnatural.")], "hint": "大学 + の + 先生です."},
            {"kind": "conv", "scenario": "Finding a dictionary", "partner": "田中", "partner_ja": "この辞書は誰のですか。", "partner_en": "Whose dictionary is this?", "prompt": "Claim it politely:", "ja": "私のです。ありがとうございます。", "rom": "Watashi no desu. Arigatou gozaimasu.", "en": "It is mine. Thank you very much.", "dists": [("私です。", "Says 'It is me.'"), ("誰のです。", "Repeats question word."), ("あなたの車です。", "Wrong noun.")], "hint": "私のです + thank you."},
            {"kind": "mc", "prompt": "Which sentence means 'This is Tanaka's pen'?", "ja": "これは田中さんのペンです。", "rom": "Kore wa Tanaka-san no pen desu.", "en": "This is Tanaka's pen.", "correct": "これは田中さんのペンです。", "dists": [("これはペンの田中さんです。", "Reversed."), ("これは田中さんペンです。", "Missing の."), ("これは田中さんはペンです。", "Wrong particle.")], "hint": "Owner + の + item."},
            {"kind": "mc", "prompt": "Spot the mistake in 'その本は私です。' (intending 'That book is mine'):", "ja": "その本は私のです。", "rom": "Sono hon wa watashi no desu.", "en": "That book is mine.", "correct": "Missing の after 私", "dists": [("Missing か", "It's a statement."), ("その should be それ", "その modifies 本 correctly."), ("No mistake", "Without の, it says 'That book is me.'")], "hint": "Possessive pronoun needs の."},
            {"kind": "mc", "prompt": "What does 誰の時計ですか。 mean?", "ja": "誰の時計ですか。", "rom": "Dare no tokei desu ka.", "en": "Whose watch is it?", "correct": "Whose watch is it?", "dists": [("Who is the watch?", "That would be 誰が時計ですか."), ("Which watch is it?", "That is どの時計ですか."), ("Whose car is it?", "時計 = watch/clock.")], "hint": "誰の = whose."},
            {"kind": "mc", "prompt": "Pick the reading of 友達:", "ja": "ケンさんは私の友達です。", "rom": "Ken-san wa watashi no tomodachi desu.", "en": "Ken is my friend.", "correct": "ともだち", "dists": [("ゆうじん", "That is 友人."), ("とだ", "Incorrect."), ("ともだ", "Missing ち.")], "hint": "友 (とも) + 達 (だち)."},
            {"kind": "mc", "prompt": "Choose the reading of 車 (standalone):", "ja": "私の車です。", "rom": "Watashi no kuruma desu.", "en": "It is my car.", "correct": "くるま", "dists": [("しゃ", "Used in compounds like 電車."), ("ぐま", "Incorrect."), ("だいがく", "大学.")], "hint": "Standalone = くるま."},
            {"kind": "mc", "prompt": "Translate: 'I am a university student.'", "ja": "私は大学の学生です。", "rom": "Watashi wa daigaku no gakusei desu.", "en": "I am a university student.", "correct": "私は大学の学生です。", "dists": [("私は学生の大学です。", "Reversed."), ("私は大学学生です。", "Missing の."), ("私は大学の先生です。", "Teacher.")], "hint": "大学 + の + 学生."},
            {"kind": "mc", "prompt": "Choose the right phrase for 'my Japanese friend':", "ja": "日本人の友達", "rom": "nihonjin no tomodachi", "en": "Japanese friend", "correct": "日本人の友達", "dists": [("友達の日本人", "Reversed emphasis."), ("日本人は友達", "Full clause, not a noun phrase."), ("日本人友達", "Missing の.")], "hint": "Link nouns with の."},
            {"kind": "mc", "prompt": "Pick the true negative for 'That car is not mine':", "ja": "あの車は私のではありません。", "rom": "Ano kuruma wa watashi no dewa arimasen.", "en": "That car is not mine.", "correct": "あの車は私のではありません。", "dists": [("あの車は私ではありません。", "Drops の."), ("あの車は私のです。", "Affirmative."), ("この車は私のではありません。", "Uses この.")], "hint": "Keep の before ではありません."},
            {"kind": "mc", "prompt": "What does 私の mean when standing before です?", "ja": "これは私のです。", "rom": "Kore wa watashi no desu.", "en": "This is mine.", "correct": "mine (my one)", "dists": [("me / I", "That is 私."), ("who", "That is 誰."), ("whose", "That is 誰の.")], "hint": "の stands in for the understood noun."},
        ],
    )


def _node_07() -> Dict[str, Any]:
    nid = "N5-NODE-07"
    slug, title, is_lab = NODE_META[7]
    vocab = [
        make_vocab(vocab_id(7, 1), "ここ", None, "koko", "here (near speaker)", "pronoun", "0 (heiban)"),
        make_vocab(vocab_id(7, 2), "そこ", None, "soko", "there (near listener)", "pronoun", "0 (heiban)"),
        make_vocab(vocab_id(7, 3), "あそこ", None, "asoko", "over there (far from both)", "pronoun", "0 (heiban)"),
        make_vocab(vocab_id(7, 4), "どこ", None, "doko", "where", "pronoun", "1 (atamadaka)"),
        make_vocab(vocab_id(7, 5), "きょうしつ", "教室", "kyoushitsu", "classroom", "noun", "0 (heiban)"),
        make_vocab(vocab_id(7, 6), "としょかん", "図書館", "toshokan", "library", "noun", "2 (nakadaka)"),
    ]
    kanji = [
        kv_entry(
            "学", nid, 2, "onyomi", "がっ", "ga(k)", "study (geminate before 校)",
            [{"kanji": "学校", "kana": "がっこう", "romaji": "gakkou", "english": "school"}],
        ),
        kv_entry(
            "校", nid, 1, "onyomi", "こう", "kou", "school building",
            [{"kanji": "学校", "kana": "がっこう", "romaji": "gakkou", "english": "school"}],
        ),
    ]

    return build_standard_node(
        node_id=nid,
        batch_number=2,
        slug=slug,
        title=title,
        display_order=7,
        is_lab=is_lab,
        prerequisites=prerequisites_for(7),
        pedagogical_focus="Locate people and campus facilities using ここ/そこ/あそこ/どこ and ask directions politely starting with すみません.",
        grammar_summary={
            "rule_id": "GR-N5-07",
            "name": "Spatial Coordinates (ここ・そこ・あそこ・どこ)",
            "syntax_pattern": "[Entity] は [ここ/そこ/あそこ/どこ] です",
            "explanation": "Use ここ (here, near me), そこ (there, near you), あそこ (over there, far from both), and どこ (where) as location predicates after は. Open direction questions politely with すみません。",
            "particle_mechanics": "Notice that ここ/そこ/あそこ/どこ replace the whole location phrase directly before です (e.g., 図書館はあそこです). Do not add a extra particle between あそこ and です.",
        },
        core_vocabulary=vocab,
        unlocked_kanji_variants=kanji,
        lesson_titles=[
            "Locating Places: ここ・そこ・あそこ・どこ",
            "Not Here: Negative Locations",
            "Assembling Campus Direction Sentences",
            "Spatial Coordinates Cloze",
            "Asking Directions on Campus",
        ],
        l1_syntax=(
            "Pattern: [Place / Entity] は ここ / そこ / あそこ / どこ です",
            "State where something is by placing the location word right before です. Start polite queries with すみません。",
            "すみません。図書館はあそこですか。",
            "Sumimasen. Toshokan wa asoko desu ka.",
            "Excuse me. Is the library over there?",
        ),
        l1_pairs=[
            ("ここ", "koko", "here"),
            ("そこ", "soko", "there (near you)"),
            ("あそこ", "asoko", "over there"),
            ("どこ", "doko", "where"),
            ("教室", "kyoushitsu", "classroom"),
            ("図書館", "toshokan", "library"),
        ],
        l1_mcs=[
            ("Ask politely 'Excuse me, where is the library?'", "すみません。図書館はどこですか。", "Sumimasen. Toshokan wa doko desu ka.", "Excuse me. Where is the library?", "すみません。図書館はどこですか。", [("図書館はどれですか。", "どれ means 'which one', not 'where'."), ("図書館はここですか。", "Asks 'is it here?'"), ("図書館はあそこです。", "Statement.")], "Open with すみません, ask with どこですか."),
            ("Say 'The classroom is here.'", "教室はここです。", "Kyoushitsu wa koko desu.", "The classroom is here.", "教室はここです。", [("教室はこれです。", "これ is for objects, not places."), ("教室はそこです。", "そこ is near the listener."), ("教室はあそこです。", "Far from both.")], "Place near speaker = ここ."),
            ("Say 'The school is over there.'", "学校はあそこです。", "Gakkou wa asoko desu.", "The school is over there.", "学校はあそこです。", [("学校はあれです。", "Use あそこ for locations."), ("学校はここです。", "Near speaker."), ("学校はそこです。", "Near listener.")], "Distant location = あそこ."),
            ("Select the reading of 学校 (notice the geminate っ!):", "ここは学校です。", "Koko wa gakkou desu.", "Here is the school.", "がっこう", [("がくこう", "学 becomes がっ before 校."), ("がくこ", "Missing っ and う."), ("がこ", "Too short.")], "学 (がっ) + 校 (こう) = がっこう."),
            ("Select the reading of 教室:", "教室はどこですか。", "Kyoushitsu wa doko desu ka.", "Where is the classroom?", "きょうしつ", [("としょかん", "図書館."), ("だいがく", "大学."), ("がっこう", "学校.")], "教 (きょう) + 室 (しつ)."),
            ("Select the reading of 図書館:", "図書館はあそこです。", "Toshokan wa asoko desu.", "The library is over there.", "としょかん", [("きょうしつ", "教室."), ("がっこう", "学校."), ("としょがく", "Incorrect.")], "図 (と) + 書 (しょ) + 館 (かん)."),
            ("Which word refers to a place right next to the listener?", "そこは大学ですか。", "Soko wa daigaku desu ka.", "Is that place a university?", "そこ", [("ここ", "Near speaker."), ("あそこ", "Far from both."), ("どこ", "Where.")], "そこ = location near listener."),
        ],
        l2_syntax=(
            "Pattern: [Place] は ここ / そこ / あそこ ではありません",
            "Clarify that a building or room is NOT in a certain place using ではありません.",
            "図書館はここではありません。",
            "Toshokan wa koko dewa arimasen.",
            "The library is not here.",
        ),
        l2_pairs=[
            ("ここは教室です", "koko wa kyoushitsu desu", "this place is the classroom"),
            ("ここは教室ではありません", "koko wa kyoushitsu dewa arimasen", "this place is not the classroom"),
            ("あそこは図書館です", "asoko wa toshokan desu", "over there is the library"),
            ("あそこは図書館ではありません", "asoko wa toshokan dewa arimasen", "over there is not the library"),
            ("どこですか", "doko desu ka", "where is it?"),
        ],
        l2_mcs=[
            ("Say 'The classroom is not here.'", "教室はここではありません。", "Kyoushitsu wa koko dewa arimasen.", "The classroom is not here.", "教室はここではありません。", [("教室はここです。", "Affirmative."), ("教室はそこではありません。", "Uses そこ."), ("教室はあそこではありません。", "Uses あそこ.")], "ここ + ではありません."),
            ("Say 'That over there is not the library.'", "あそこは図書館ではありません。", "Asoko wa toshokan dewa arimasen.", "That over there is not the library.", "あそこは図書館ではありません。", [("あそこは図書館です。", "Affirmative."), ("あれは図書館ではありません。", "Use あそこ for locations."), ("あそこは教室ではありません。", "Classroom.")], "あそこ + は + 図書館 + ではありません."),
            ("Say 'Here is not the school.'", "ここは学校ではありません。", "Koko wa gakkou dewa arimasen.", "Here is not the school.", "ここは学校ではありません。", [("ここは学校です。", "Affirmative."), ("これは学校ではありません。", "Use ここ for a place."), ("ここは大学ではありません。", "University.")], "ここ + は + 学校 + ではありません."),
            ("Correct someone asking '図書館はここですか。' (it's over there):", "いいえ、ここではありません。あそこです。", "Iie, koko dewa arimasen. Asoko desu.", "No, it is not here. It is over there.", "いいえ、ここではありません。あそこです。", [("はい、あそこです。", "Polarity clash."), ("いいえ、あそこではありません。", "Denies the true place."), ("いいえ、これではありません。", "Uses object pronoun.")], "Deny ここ, point to あそこです."),
            ("Say 'The university is not there (near you).'", "大学はそこではありません。", "Daigaku wa soko dewa arimasen.", "The university is not there.", "大学はそこではありません。", [("大学はそこです。", "Affirmative."), ("大学はここではありません。", "Uses ここ."), ("大学はあそこではありません。", "Uses あそこ.")], "そこ + ではありません."),
            ("Choose the negative question 'Isn't that the classroom?'", "そこは教室ではありませんか。", "Soko wa kyoushitsu dewa arimasen ka.", "Isn't that place the classroom?", "そこは教室ではありませんか。", [("そこは教室ですか。", "Affirmative question."), ("そこは教室ではありません。", "Statement."), ("そこはどこですか。", "Asks where.")], "End ではありません with か."),
            ("Pick the valid spatial contrast:", "ここは図書館ではありません。教室です。", "Koko wa toshokan dewa arimasen. Kyoushitsu desu.", "This is not the library. It is the classroom.", "ここは図書館ではありません。教室です。", [("ここは教室ではありません。図書館です。", "Swapped."), ("これは図書館ではありません。教室です。", "Uses object pronoun."), ("ここは図書館です。教室です。", "Contradictory.")], "Negate 図書館, affirm 教室."),
            ("Say 'Mr. Tanaka is not here.'", "田中さんはここではありません。", "Tanaka-san wa koko dewa arimasen.", "Tanaka is not here.", "田中さんはここではありません。", [("田中さんはここです。", "Affirmative."), ("田中さんはここいません。", "Incorrect verb form."), ("田中さんはどこですか。", "Asks where.")], "Use ここではありません at the copula level."),
            ("Choose the sentence that correctly distinguishes place vs object:", "あそこは大学ではありません。", "Asoko wa daigaku dewa arimasen.", "That place over there is not the university.", "あそこは大学ではありません。", [("あれは大学ではありません。", "Less natural than あそこ when talking about a place/location."), ("このは大学ではありません。", "Ungrammatical."), ("どこは大学ではありません。", "どこ cannot take は.")], "Spatial demonstrative = あそこ."),
            ("What does ここは田中さんの教室ではありません。 mean?", "ここは田中さんの教室ではありません。", "Koko wa Tanaka-san no kyoushitsu dewa arimasen.", "This is not Mr. Tanaka's classroom.", "This is not Mr. Tanaka's classroom.", [("This is Mr. Tanaka's classroom.", "Affirmative."), ("Where is Mr. Tanaka's classroom?", "Question."), ("This is not the library.", "Wrong noun.")], "教室 = classroom; ではありません = is not."),
            ("Deny 'そこは学校ですか。' (it's the library right next to you):", "いいえ、ここは学校ではありません。図書館です。", "Iie, koko wa gakkou dewa arimasen. Toshokan desu.", "No, here is not the school. It is the library.", "いいえ、ここは学校ではありません。図書館です。", [("いいえ、そこは学校ではありません。", "Perspective shift: そこ -> ここ!"), ("はい、図書館です。", "Polarity clash."), ("いいえ、図書館ではありません。", "Denies library.")], "Partner's そこ becomes your ここ!"),
            ("Choose the polite negative reply:", "いいえ、あそこではありません。", "Iie, asoko dewa arimasen.", "No, it is not over there.", "いいえ、あそこではありません。", [("はい、あそこではありません。", "Polarity clash."), ("いいえ、あそこです。", "Polarity clash."), ("いいえ、どこではありません。", "どこ is a question word.")], "Align いいえ with ではありません."),
            ("Translate: 'The school is not here. It is over there.'", "学校はここではありません。あそこです。", "Gakkou wa koko dewa arimasen. Asoko desu.", "The school is not here. It is over there.", "学校はここではありません。あそこです。", [("学校はあそこではありません。ここです。", "Swapped."), ("学校はそこではありません。ここです。", "Wrong place words."), ("学校はここです。あそこです。", "Contradictory.")], "Deny ここ, affirm あそこ."),
        ],
        l3_syntax=(
            "Assemble: すみません。[Place] は どこ ですか",
            "Use ここ/そこ/あそこ/どこ directly before です.",
            "すみません。教室はどこですか。",
            "Sumimasen. Kyoushitsu wa doko desu ka.",
            "Excuse me. Where is the classroom?",
        ),
        l3_wbs=[
            ("Build: 'Where is the library?'", "図書館はどこですか。", "Toshokan wa doko desu ka.", "Where is the library?", ["図書館", "は", "どこ", "です", "か"], ["どれ", "あそこ"], "図書館 + は + どこ + です + か."),
            ("Build: 'The library is over there.'", "図書館はあそこです。", "Toshokan wa asoko desu.", "The library is over there.", ["図書館", "は", "あそこ", "です"], ["あれ", "ここ"], "図書館 + は + あそこ + です."),
            ("Build: 'The classroom is here.'", "教室はここです。", "Kyoushitsu wa koko desu.", "The classroom is here.", ["教室", "は", "ここ", "です"], ["これ", "そこ"], "教室 + は + ここ + です."),
            ("Build: 'Where is the classroom?'", "教室はどこですか。", "Kyoushitsu wa doko desu ka.", "Where is the classroom?", ["教室", "は", "どこ", "です", "か"], ["どれ", "ここ"], "教室 + は + どこ + です + か."),
            ("Build: 'Here is the school.'", "ここは学校です。", "Koko wa gakkou desu.", "Here is the school.", ["ここ", "は", "学校", "です"], ["これ", "大学"], "ここ + は + 学校 + です."),
            ("Build: 'Over there is the university.'", "あそこは大学です。", "Asoko wa daigaku desu.", "Over there is the university.", ["あそこ", "は", "大学", "です"], ["あれ"], "あそこ + は + 大学 + です."),
            ("Build: 'Is that place (near you) the library?'", "そこは図書館ですか。", "Soko wa toshokan desu ka.", "Is that place the library?", ["そこ", "は", "図書館", "です", "か"], ["それ"], "そこ + は + 図書館 + です + か."),
            ("Build: 'Excuse me, where is the school?'", "すみません。学校はどこですか。", "Sumimasen. Gakkou wa doko desu ka.", "Excuse me. Where is the school?", ["すみません", "学校", "は", "どこ", "です", "か"], ["ここ"], "Open with すみません."),
            ("Build: 'Where is Mr. Tanaka's classroom?'", "田中さんの教室はどこですか。", "Tanaka-san no kyoushitsu wa doko desu ka.", "Where is Tanaka's classroom?", ["田中", "さん", "の", "教室", "は", "どこ", "です", "か"], ["どれ"], "田中 + さん + の + 教室."),
            ("Build: 'This place is not the library.'", "ここは図書館ではありません。", "Koko wa toshokan dewa arimasen.", "This place is not the library.", ["ここ", "は", "図書館", "では", "ありません"], ["です"], "ここ + は + 図書館 + では + ありません."),
            ("Build: 'The classroom is not over there.'", "教室はあそこではありません。", "Kyoushitsu wa asoko dewa arimasen.", "The classroom is not over there.", ["教室", "は", "あそこ", "では", "ありません"], ["ここ"], "教室 + は + あそこ + では + ありません."),
            ("Build: 'Where is my car?'", "私の車はどこですか。", "Watashi no kuruma wa doko desu ka.", "Where is my car?", ["私", "の", "車", "は", "どこ", "です", "か"], ["誰"], "私 + の + 車 + は + どこ + です + か."),
            ("Build: 'Where is Smith's university?'", "スミスさんの大学はどこですか。", "Sumisu-san no daigaku wa doko desu ka.", "Where is Smith's university?", ["スミス", "さん", "の", "大学", "は", "どこ", "です", "か"], ["学校"], "スミス + さん + の + 大学."),
            ("Build: 'The university is right here.' (polite)", "大学はここです。", "Daigaku wa koko desu.", "The university is here.", ["大学", "は", "ここ", "です"], ["そこ", "あそこ"], "大学 + は + ここ + です."),
        ],
        l4_syntax=(
            "Cloze Focus: ここ・そこ・あそこ・どこ",
            "Match distance with the spatial pronoun and never confuse どこ with どれ.",
            "すみません。図書館はどこですか。",
            "Sumimasen. Toshokan wa doko desu ka.",
            "Excuse me. Where is the library?",
        ),
        l4_clozes=[
            ("Location near speaker:", "教室は[___]です。", "教室はここです。", "Kyoushitsu wa koko desu.", "The classroom is here.", "ここ", [("これ", "Object pronoun."), ("そこ", "Near listener."), ("あそこ", "Far from both.")], "Place near speaker = ここ."),
            ("Location near listener:", "[___]は図書館ですか。", "そこは図書館ですか。", "Soko wa toshokan desu ka.", "Is that place the library?", "そこ", [("それ", "Object pronoun."), ("ここ", "Near speaker."), ("あそこ", "Far from both.")], "Place near listener = そこ."),
            ("Location far from both:", "大学は[___]です。", "大学はあそこです。", "Daigaku wa asoko desu.", "The university is over there.", "あそこ", [("あれ", "Object pronoun."), ("ここ", "Near speaker."), ("そこ", "Near listener.")], "Distant place = あそこ."),
            ("Question word 'where':", "図書館は[___]ですか。", "図書館はどこですか。", "Toshokan wa doko desu ka.", "Where is the library?", "どこ", [("どれ", "Which one."), ("どの", "Which [N]."), ("誰", "Who.")], "Ask 'where?' with どこ."),
            ("Polite attention getter:", "[___]。教室はどこですか。", "すみません。教室はどこですか。", "Sumimasen. Kyoushitsu wa doko desu ka.", "Excuse me. Where is the classroom?", "すみません", [("はじめまして", "First meeting."), ("いいえ", "No."), ("はい", "Yes.")], "Open direction requests with すみません."),
            ("Word for 'classroom':", "ここは[___]です。", "ここは教室です。", "Koko wa kyoushitsu desu.", "Here is the classroom.", "教室", [("図書館", "Library."), ("大学", "University."), ("車", "Car.")], "教室 (kyoushitsu) = classroom."),
            ("Word for 'library':", "あそこは[___]です。", "あそこは図書館です。", "Asoko wa toshokan desu.", "Over there is the library.", "図書館", [("教室", "Classroom."), ("学校", "School."), ("辞書", "Dictionary.")], "図書館 (toshokan) = library."),
            ("Word for 'school':", "ここは[___]ではありません。", "ここは学校ではありません。", "Koko wa gakkou dewa arimasen.", "Here is not the school.", "学校", [("車", "Car."), ("傘", "Umbrella."), ("時計", "Clock.")], "学校 (gakkou) = school."),
            ("Topic particle:", "学校[___]あそこです。", "学校はあそこです。", "Gakkou wa asoko desu.", "The school is over there.", "は", [("の", "Possessive."), ("を", "Object."), ("か", "Question.")], "Mark the facility with は."),
            ("Possessive linking owner and room:", "田中さん[___]教室はここです。", "田中さんの教室はここです。", "Tanaka-san no kyoushitsu wa koko desu.", "Tanaka's classroom is here.", "の", [("は", "Wrong connector."), ("が", "Wrong connector."), ("か", "Question.")], "田中さんの教室."),
            ("Question marker at end:", "大学はあそこです[___]。", "大学はあそこですか。", "Daigaku wa asoko desu ka.", "Is the university over there?", "か", [("ね", "Soft confirmation."), ("は", "Topic."), ("の", "Possessive.")], "Questions end with か."),
            ("Negative ending:", "図書館はここ[___]。", "図書館はここではありません。", "Toshokan wa koko dewa arimasen.", "The library is not here.", "ではありません", [("です", "Affirmative."), ("ですか", "Question."), ("ですね", "Softener.")], "Negate with ではありません."),
            ("Perspective shift (near speaker):", "いいえ、[___]は教室ではありません。", "いいえ、ここは教室ではありません。", "Iie, koko wa kyoushitsu dewa arimasen.", "No, here is not the classroom.", "ここ", [("そこ", "It is where you stand."), ("あそこ", "Far away."), ("どこ", "Question word.")], "Use ここ for where you stand."),
            ("Natural softener:", "図書館はあそこです[___]。", "図書館はあそこですね。", "Toshokan wa asoko desu ne.", "The library is over there, isn't it.", "ね", [("か", "Open question."), ("を", "Object."), ("の", "Possessive.")], "End with ね to confirm warmly."),
        ],
        l5_syntax=(
            "Asking Directions Politely",
            "Start with すみません, ask [Place] はどこですか, and thank with ありがとうございます.",
            "すみません。図書館はどこですか。あそこです。",
            "Sumimasen. Toshokan wa doko desu ka. Asoko desu.",
            "Excuse me. Where is the library? It is over there.",
        ),
        l5_pairs=[
            ("すみません", "sumimasen", "excuse me"),
            ("どこですか", "doko desu ka", "where is it?"),
            ("教室", "kyoushitsu", "classroom"),
            ("図書館", "toshokan", "library"),
        ],
        l5_items=[
            {"kind": "conv", "scenario": "Finding the library", "partner": "田中", "partner_ja": "すみません。図書館はどこですか。", "partner_en": "Excuse me. Where is the library?", "prompt": "Point far across the courtyard:", "ja": "図書館はあそこです。", "rom": "Toshokan wa asoko desu.", "en": "The library is over there.", "dists": [("図書館はあれです。", "Use あそこ for locations."), ("図書館はどこですか。", "Repeats question."), ("図書館はここではありません。", "Doesn't say where it is.")], "hint": "Use あそこ for distant buildings."},
            {"kind": "conv", "scenario": "Checking the classroom", "partner": "スミス", "partner_ja": "すみません。ここは教室ですか。", "partner_en": "Excuse me. Is this the classroom?", "prompt": "Clarify that it is the library, not the classroom:", "ja": "いいえ、ここは教室ではありません。図書館です。", "rom": "Iie, koko wa kyoushitsu dewa arimasen. Toshokan desu.", "en": "No, this is not the classroom. It is the library.", "dists": [("はい、図書館です。", "Polarity clash."), ("いいえ、図書館ではありません。", "Denies library."), ("どれが教室ですか。", "Uses どれ for a place.")], "hint": "Negate 教室, then state 図書館です."},
            {"kind": "conv", "scenario": "Asking about Tanaka's car", "partner": "ユキ", "partner_ja": "田中さんの車はどこですか。", "partner_en": "Where is Mr. Tanaka's car?", "prompt": "Say it is over there:", "ja": "あそこです。", "rom": "Asoko desu.", "en": "It is over there.", "dists": [("あれです。", "Use あそこ when answering どこ."), ("ここではありません。", "Doesn't tell where it is."), ("誰の車ですか。", "Off topic.")], "hint": "どこ questions take ここ/そこ/あそこ."},
            {"kind": "conv", "scenario": "Thanking for directions", "partner": "ケン", "partner_ja": "学校はあそこです。", "partner_en": "The school is over there.", "prompt": "Thank Ken politely:", "ja": "ああ、そうですか。ありがとうございます。", "rom": "Aa, sou desu ka. Arigatou gozaimasu.", "en": "Oh, is that so? Thank you very much.", "dists": [("いいえ、学校ではありません。", "Contradicts help."), ("はじめまして。", "First meeting greeting."), ("私は学生です。", "Unrelated.")], "hint": "Aizuchi + ありがとうございます."},
            {"kind": "mc", "prompt": "What is the geminate reading of 学校?", "ja": "学校はどこですか。", "rom": "Gakkou wa doko desu ka.", "en": "Where is the school?", "correct": "がっこう", "dists": [("がくこう", "Missing っ assimilation."), ("がこ", "Incorrect."), ("ぎんこう", "銀行 = bank.")], "hint": "学 (がっ) + 校 (こう)."},
            {"kind": "mc", "prompt": "Choose the right question word for locations:", "ja": "教室はどこですか。", "rom": "Kyoushitsu wa doko desu ka.", "en": "Where is the classroom?", "correct": "どこ", "dists": [("どれ", "Which object."), ("どの", "Which [N]."), ("誰", "Who.")], "hint": "Location = どこ."},
            {"kind": "mc", "prompt": "Which sentence sounds most polite when asking a stranger for directions?", "ja": "すみません。大学はどこですか。", "rom": "Sumimasen. Daigaku wa doko desu ka.", "en": "Excuse me. Where is the university?", "correct": "すみません。大学はどこですか。", "dists": [("大学はどこか。", "Blunt/rude."), ("大学はどれですか。", "Wrong word."), ("大学はここですか。", "Assumes location.")], "hint": "Start with すみません。"},
            {"kind": "mc", "prompt": "Pick the reading of 図書館:", "ja": "あそこは図書館です。", "rom": "Asoko wa toshokan desu.", "en": "Over there is the library.", "correct": "としょかん", "dists": [("きょうしつ", "Classroom."), ("だいがく", "University."), ("がっこう", "School.")], "hint": "図書 + 館."},
            {"kind": "mc", "prompt": "Pick the reading of 教室:", "ja": "ここは教室です。", "rom": "Koko wa kyoushitsu desu.", "en": "Here is the classroom.", "correct": "きょうしつ", "dists": [("としょかん", "Library."), ("きょうかい", "Church."), ("がっこう", "School.")], "hint": "教 + 室."},
            {"kind": "mc", "prompt": "What is the difference between これ and ここ?", "ja": "ここは学校です。", "rom": "Koko wa gakkou desu.", "en": "Here is the school.", "correct": "これ = this thing; ここ = this place", "dists": [("これ = place; ここ = thing", "Reversed."), ("No difference", "They refer to things vs places."), ("ここ is only for questions", "どこ is for questions.")], "hint": "こ-れ (thing) vs こ-こ (place)."},
            {"kind": "mc", "prompt": "Select the sentence meaning 'The university is not here':", "ja": "大学はここではありません。", "rom": "Daigaku wa koko dewa arimasen.", "en": "The university is not here.", "correct": "大学はここではありません。", "dists": [("大学はそこではありません。", "There."), ("大学はあそこではありません。", "Over there."), ("大学はここです。", "Affirmative.")], "hint": "ここ + ではありません."},
            {"kind": "mc", "prompt": "How do you ask 'Where is my friend's classroom?'", "ja": "友達の教室はどこですか。", "rom": "Tomodachi no kyoushitsu wa doko desu ka.", "en": "Where is my friend's classroom?", "correct": "友達の教室はどこですか。", "dists": [("友達は教室はどこですか。", "Duplicate は."), ("教室の友達はどこですか。", "Reversed."), ("友達の教室はどれですか。", "どれ instead of どこ.")], "hint": "友達の教室 + は + どこですか."},
            {"kind": "mc", "prompt": "Which word points to a location far from both speakers?", "ja": "あそこは学校です。", "rom": "Asoko wa gakkou desu.", "en": "Over there is the school.", "correct": "あそこ", "dists": [("ここ", "Near speaker."), ("そこ", "Near listener."), ("どこ", "Where.")], "hint": "あ- series = far from both."},
        ],
    )


def _node_08() -> Dict[str, Any]:
    nid = "N5-NODE-08"
    slug, title, is_lab = NODE_META[8]
    vocab = [
        make_vocab(vocab_id(8, 1), "も", None, "mo", "also / too", "particle", "0 (heiban)"),
        make_vocab(vocab_id(8, 2), "かいしゃいん", "会社員", "kaishain", "company employee", "noun", "3 (nakadaka)"),
        make_vocab(vocab_id(8, 3), "ぎんこういん", "銀行員", "ginkouin", "bank employee", "noun", "3 (nakadaka)"),
        make_vocab(vocab_id(8, 4), "せんもん", "専門", "senmon", "major / specialty", "noun", "0 (heiban)"),
    ]
    kanji = [
        kv_entry(
            "会", nid, 1, "onyomi", "かい", "kai", "meeting / company",
            [{"kanji": "会社員", "kana": "かいしゃいん", "romaji": "kaishain", "english": "company employee"}],
            [{"variant_id": "KANJI-N5-017-V2", "reading_type": "kunyomi", "reading_kana": "あ.います", "hint": "To meet (Node 23)"}],
        ),
        kv_entry(
            "社", nid, 1, "onyomi", "しゃ", "sha", "company / firm",
            [{"kanji": "会社員", "kana": "かいしゃいん", "romaji": "kaishain", "english": "company employee"}],
        ),
        kv_entry(
            "行", nid, 1, "onyomi", "こう", "kou", "bank (in 銀行)",
            [{"kanji": "銀行員", "kana": "ぎんこういん", "romaji": "ginkouin", "english": "bank employee"}],
            [{"variant_id": "KANJI-N5-019-V2", "reading_type": "kunyomi", "reading_kana": "い.きます", "hint": "To go (Node 21)"}],
        ),
    ]

    return build_standard_node(
        node_id=nid,
        batch_number=2,
        slug=slug,
        title=title,
        display_order=8,
        is_lab=is_lab,
        prerequisites=prerequisites_for(8),
        pedagogical_focus="Use additive particle も in place of は (never はも!) to express 'also / too' in affirmative and 'neither / also not' in parallel negatives.",
        grammar_summary={
            "rule_id": "GR-N5-08",
            "name": "Additive Particle も & Cumulative Identity",
            "syntax_pattern": "[N] も [Pred] (affirmative & negative parallelism)",
            "explanation": "も completely replaces topic marker は when the same predicate applies to another subject: 田中さんは会社員です。スミスさんも会社員です。In negative sentences, も means 'neither / also not'.",
            "particle_mechanics": "Never stack *はも together! Drop は and use も directly after the noun (私も, 田中さんも, これも).",
        },
        core_vocabulary=vocab,
        unlocked_kanji_variants=kanji,
        lesson_titles=[
            "Additive も: Replacing は",
            "Parallel Negatives with も",
            "Assembling Cumulative Sentences",
            "は vs も vs の Cloze",
            "Shared Roles & Majors Mastery",
        ],
        l1_syntax=(
            "Pattern: [N1] は [Pred]。[N2] も [Pred]。",
            "Replace は with も whenever a second person or item shares the same predicate.",
            "私も会社員です。",
            "Watashi mo kaishain desu.",
            "I am also a company employee.",
        ),
        l1_pairs=[
            ("も", "mo", "also / too"),
            ("会社員", "kaishain", "company employee"),
            ("銀行員", "ginkouin", "bank employee"),
            ("専門", "senmon", "major / specialty"),
        ],
        l1_mcs=[
            ("How do you say 'I am also a student'?", "私も学生です。", "Watashi mo gakusei desu.", "I am also a student.", "私も学生です。", [("私はも学生です。", "Never stack は and も."), ("私は学生もです。", "Wrong position for も."), ("私もは学生です。", "Never stack も and は.")], "も completely replaces は."),
            ("What does 銀行員 mean?", "田中さんは銀行員です。", "Tanaka-san wa ginkouin desu.", "Tanaka is a bank employee.", "bank employee", [("company employee", "Company employee is 会社員."), ("teacher", "先生."), ("university", "大学.")], "銀行 (bank) + 員 (member/staff)."),
            ("What does 会社員 mean?", "スミスさんは会社員です。", "Sumisu-san wa kaishain desu.", "Smith is a company employee.", "company employee", [("bank employee", "銀行員."), ("student", "学生."), ("major", "専門.")], "会社 (company) + 員 (staff)."),
            ("What does 専門 mean?", "私の専門は日本語です。", "Watashi no senmon wa nihongo desu.", "My major is Japanese.", "major / specialty", [("company", "会社."), ("library", "図書館."), ("umbrella", "傘.")], "専門 (senmon) = academic major/specialty."),
            ("Translate: 'This is also Tanaka's book.'", "これも田中さんの本です。", "Kore mo Tanaka-san no hon desu.", "This is also Tanaka's book.", "これも田中さんの本です。", [("これはも田中さんの本です。", "Never stack はも."), ("これも田中さんも本です。", "Only mark the repeated topic with も."), ("これは田中さんの本です。", "Missing も.")], "これ + も + 田中さんの本です."),
            ("Select the reading of 会社員:", "私は会社員です。", "Watashi wa kaishain desu.", "I am a company employee.", "かいしゃいん", [("ぎんこういん", "銀行員."), ("せんもん", "専門."), ("がくせい", "学生.")], "会 (かい) + 社 (しゃ) + 員 (いん)."),
            ("Select the reading of 銀行員:", "友達は銀行員です。", "Tomodachi wa ginkouin desu.", "My friend is a bank employee.", "ぎんこういん", [("かいしゃいん", "会社員."), ("せんもん", "専門."), ("だいがくせい", "大学生.")], "銀 (ぎん) + 行 (こう) + 員 (いん)."),
            ("Choose the correct follow-up after '田中さんは銀行員です。':", "スミスさんも銀行員です。", "Sumisu-san mo ginkouin desu.", "Smith is also a bank employee.", "スミスさんも銀行員です。", [("スミスさんは銀行員です。", "Doesn't show 'also'."), ("スミスさんはも銀行員です。", "Illegal はも."), ("スミスさんも会社員です。", "Different job, so don't use も.")], "Same predicate -> use も!"),
            ("Say 'My major is also Japanese.'", "私の専門も日本語です。", "Watashi no senmon mo nihongo desu.", "My major is also Japanese.", "私の専門も日本語です。", [("私の専門はも日本語です。", "Illegal はも."), ("私も専門は日本語です。", "Marks 私 instead of 専門."), ("私の専門は日本語です。", "Missing も.")], "Replace は with も after 私の専門."),
        ],
        l2_syntax=(
            "Pattern: [N1] は [X] ではありません。[N2] も [X] ではありません。",
            "In parallel negative sentences, も means 'neither / also not'.",
            "田中さんは銀行員ではありません。私も銀行員ではありません。",
            "Tanaka-san wa ginkouin dewa arimasen. Watashi mo ginkouin dewa arimasen.",
            "Tanaka is not a bank employee. I am not a bank employee either.",
        ),
        l2_pairs=[
            ("私も会社員です", "watashi mo kaishain desu", "I am also a company employee"),
            ("私も会社員ではありません", "watashi mo kaishain dewa arimasen", "I am not a company employee either"),
            ("銀行員ではありません", "ginkouin dewa arimasen", "is not a bank employee"),
            ("これも私のではありません", "kore mo watashi no dewa arimasen", "this is not mine either"),
        ],
        l2_mcs=[
            ("After '田中さんは会社員ではありません。', say 'Smith isn't a company employee either':", "スミスさんも会社員ではありません。", "Sumisu-san mo kaishain dewa arimasen.", "Smith is not a company employee either.", "スミスさんも会社員ではありません。", [("スミスさんはも会社員ではありません。", "Illegal はも."), ("スミスさんも会社員です。", "Wrong polarity."), ("スミスさんは会社員です。", "Wrong polarity.")], "Replace は with も for parallel negatives."),
            ("Say 'I am not a bank employee either.'", "私も銀行員ではありません。", "Watashi mo ginkouin dewa arimasen.", "I am not a bank employee either.", "私も銀行員ではありません。", [("私も銀行員です。", "Affirmative."), ("私は銀行員ではありません。", "Drops 'either'."), ("私も会社員ではありません。", "Company employee.")], "私 + も + 銀行員ではありません."),
            ("Say 'That umbrella is not mine either.'", "その傘も私のではありません。", "Sono kasa mo watashi no dewa arimasen.", "That umbrella is not mine either.", "その傘も私のではありません。", [("その傘はも私のではありません。", "Illegal はも."), ("その傘も私ではありません。", "Drops の."), ("その傘も私のです。", "Affirmative.")], "その傘 + も + 私のではありません."),
            ("Say 'My friend is not a student either.'", "友達も学生ではありません。", "Tomodachi mo gakusei dewa arimasen.", "My friend is not a student either.", "友達も学生ではありません。", [("友達はも学生ではありません。", "Illegal はも."), ("友達も先生ではありません。", "Teacher."), ("友達も学生です。", "Affirmative.")], "友達 + も + 学生ではありません."),
            ("Choose the TRUE negative contrast ('Ken is NOT a bank employee; he is a company employee'):", "ケンさんは銀行員ではありません。会社員です。", "Ken-san wa ginkouin dewa arimasen. Kaishain desu.", "Ken is not a bank employee. He is a company employee.", "ケンさんは銀行員ではありません。会社員です。", [("ケンさんも銀行員ではありません。会社員です。", "Unprompted も without context."), ("ケンさんは会社員ではありません。銀行員です。", "Swapped."), ("ケンさんは銀行員です。会社員です。", "Contradictory.")], "Use は when contrasting two different jobs."),
            ("Pick the valid parallel negative:", "これも本ではありません。それも本ではありません。", "Kore mo hon dewa arimasen. Sore mo hon dewa arimasen.", "Neither this nor that is a book.", "これも本ではありません。それも本ではありません。", [("これはも本ではありません。", "Illegal はも."), ("これも本です。", "Contradicts negative."), ("これもが本ではありません。", "Illegal もが.")], "Use も on both parallel items."),
            ("Say 'My major is not English either.'", "私の専門も英語ではありません。", "Watashi no senmon mo eigo dewa arimasen.", "My major is not English either.", "私の専門も英語ではありません。", [("私の専門はも英語ではありません。", "Illegal はも."), ("私の専門も日本語ではありません。", "Japanese."), ("私の専門も英語です。", "Affirmative.")], "私の専門 + も + 英語ではありません."),
            ("Translate: 'Neither Yuki nor Maria is a teacher.'", "ユキさんも先生ではありません。マリアさんも先生ではありません。", "Yuki-san mo sensei dewa arimasen. Maria-san mo sensei dewa arimasen.", "Neither Yuki nor Maria is a teacher.", "ユキさんも先生ではありません。マリアさんも先生ではありません。", [("ユキさんは先生です。マリアさんも先生です。", "Affirmative."), ("ユキさんも先生です。", "Affirmative."), ("ユキさんは学生ではありません。", "Wrong noun.")], "Pair も with ではありません on both."),
            ("Pick the grammatical sentence:", "あの方も日本人ではありません。", "Ano kata mo nihonjin dewa arimasen.", "That person is not Japanese either.", "あの方も日本人ではありません。", [("あの方はも日本人ではありません。", "Illegal はも."), ("あの方もが日本人ではありません。", "Illegal もが."), ("あの方を日本人ではありません。", "Wrong particle.")], "も stands alone without は or が."),
            ("Say 'That car is not Mr. Tanaka's either.'", "あの車も田中さんのではありません。", "Ano kuruma mo Tanaka-san no dewa arimasen.", "That car is not Mr. Tanaka's either.", "あの車も田中さんのではありません。", [("あの車も田中さんではありません。", "Drops の."), ("あの車も田中さんのです。", "Affirmative."), ("あの車はも田中さんのではありません。", "Illegal はも.")], "あの車 + も + 田中さんのではありません."),
            ("Choose the polite negative check: 'Isn't Mr. Smith a company employee either?'", "スミスさんも会社員ではありませんか。", "Sumisu-san mo kaishain dewa arimasen ka.", "Isn't Smith a company employee either?", "スミスさんも会社員ではありませんか。", [("スミスさんも会社員ですか。", "Affirmative."), ("スミスさんはも会社員ではありませんか。", "Illegal はも."), ("スミスさんも会社員ではありません。", "Statement.")], "も + ではありませんか."),
            ("What does これも辞書ではありません。 mean?", "これも辞書ではありません。", "Kore mo jisho dewa arimasen.", "This is not a dictionary either.", "This is not a dictionary either.", [("This is also a dictionary.", "Affirmative."), ("That is not a dictionary.", "これ = this."), ("This is also a book.", "辞書 = dictionary.")], "も + negative = 'not ... either'."),
            ("Say 'I am not American either.'", "私もアメリカ人ではありません。", "Watashi mo amerikajin dewa arimasen.", "I am not American either.", "私もアメリカ人ではありません。", [("私も日本人ではありません。", "Japanese."), ("私はもアメリカ人ではありません。", "Illegal はも."), ("私もアメリカ人です。", "Affirmative.")], "私 + も + アメリカ人ではありません."),
        ],
        l3_syntax=(
            "Assemble: [N] も [Predicate]",
            "Replace は directly with も — never include both は and も for the same noun.",
            "私も銀行員です。",
            "Watashi mo ginkouin desu.",
            "I am also a bank employee.",
        ),
        l3_wbs=[
            ("Build: 'I am also a student.'", "私も学生です。", "Watashi mo gakusei desu.", "I am also a student.", ["私", "も", "学生", "です"], ["は"], "私 + も + 学生 + です."),
            ("Build: 'I am also a company employee.'", "私も会社員です。", "Watashi mo kaishain desu.", "I am also a company employee.", ["私", "も", "会社員", "です"], ["は", "銀行員"], "私 + も + 会社員 + です."),
            ("Build: 'Tanaka is also a bank employee.'", "田中さんも銀行員です。", "Tanaka-san mo ginkouin desu.", "Tanaka is also a bank employee.", ["田中", "さん", "も", "銀行員", "です"], ["は"], "田中 + さん + も + 銀行員 + です."),
            ("Build: 'Smith is a company employee.'", "スミスさんは会社員です。", "Sumisu-san wa kaishain desu.", "Smith is a company employee.", ["スミス", "さん", "は", "会社員", "です"], ["銀行員"], "スミス + さん + は + 会社員 + です."),
            ("Build: 'My major is Japanese.'", "私の専門は日本語です。", "Watashi no senmon wa nihongo desu.", "My major is Japanese.", ["私", "の", "専門", "は", "日本語", "です"], ["も"], "私 + の + 専門 + は + 日本語 + です."),
            ("Build: 'My major is also Japanese.'", "私の専門も日本語です。", "Watashi no senmon mo nihongo desu.", "My major is also Japanese.", ["私", "の", "専門", "も", "日本語", "です"], ["は"], "Replace は with も."),
            ("Build: 'This is also my book.'", "これも私の本です。", "Kore mo watashi no hon desu.", "This is also my book.", ["これ", "も", "私", "の", "本", "です"], ["は"], "これ + も + 私 + の + 本 + です."),
            ("Build: 'That umbrella is also Tanaka's.'", "その傘も田中さんのです。", "Sono kasa mo Tanaka-san no desu.", "That umbrella is also Tanaka's.", ["その", "傘", "も", "田中", "さん", "の", "です"], ["は"], "その + 傘 + も."),
            ("Build: 'I am not a bank employee either.'", "私も銀行員ではありません。", "Watashi mo ginkouin dewa arimasen.", "I am not a bank employee either.", ["私", "も", "銀行員", "では", "ありません"], ["は"], "Parallel negative with も."),
            ("Build: 'Smith is not a company employee either.'", "スミスさんも会社員ではありません。", "Sumisu-san mo kaishain dewa arimasen.", "Smith is not a company employee either.", ["スミス", "さん", "も", "会社員", "では", "ありません"], ["は"], "スミス + さん + も."),
            ("Build: 'This is not mine either.'", "これも私のではありません。", "Kore mo watashi no dewa arimasen.", "This is not mine either.", ["これ", "も", "私", "の", "では", "ありません"], ["は"], "Keep の before ではありません."),
            ("Build: 'My friend is also a university student.'", "友達も大学の学生です。", "Tomodachi mo daigaku no gakusei desu.", "My friend is also a university student.", ["友達", "も", "大学", "の", "学生", "です"], ["は"], "友達 + も + 大学 + の + 学生 + です."),
            ("Build: 'That person is also a teacher.' (polite)", "あの方も先生です。", "Ano kata mo sensei desu.", "That person is also a teacher.", ["あの", "方", "も", "先生", "です"], ["は"], "あの + 方 + も + 先生 + です."),
            ("Build: 'What is your major?'", "あなたの専門は何ですか。", "Anata no senmon wa nan desu ka.", "What is your major?", ["あなた", "の", "専門", "は", "何", "です", "か"], ["誰"], "あなた + の + 専門 + は + 何 + です + か."),
        ],
        l4_syntax=(
            "Cloze Focus: Additive も vs Topic は",
            "Choose も when the predicate repeats; choose は for new or contrasting topics.",
            "田中さんは会社員です。私も会社員です。",
            "Tanaka-san wa kaishain desu. Watashi mo kaishain desu.",
            "Tanaka is a company employee. I am also a company employee.",
        ),
        l4_clozes=[
            ("Repeat the same job ('also'):", "田中さんは会社員です。スミスさん[___]会社員です。", "田中さんは会社員です。スミスさんも会社員です。", "Tanaka-san wa kaishain desu. Sumisu-san mo kaishain desu.", "Tanaka is a company employee. Smith is too.", "も", [("は", "Doesn't show 'also'."), ("の", "Possessive."), ("を", "Object.")], "Use も when the predicate is the same."),
            ("New topic marker:", "私[___]銀行員です。", "私は銀行員です。", "Watashi wa ginkouin desu.", "I am a bank employee.", "は", [("も", "No prior statement given."), ("を", "Object."), ("か", "Question.")], "Introduce a fresh topic with は."),
            ("Parallel negative ('either'):", "田中さんは学生ではありません。私[___]学生ではありません。", "田中さんは学生ではありません。私も学生ではありません。", "Tanaka-san wa gakusei dewa arimasen. Watashi mo gakusei dewa arimasen.", "Tanaka is not a student. I am not either.", "も", [("は", "Doesn't express 'either'."), ("が", "Wrong particle."), ("に", "Location.")], "も means 'either' with negatives."),
            ("Repeated ownership:", "この本は私のです。その本[___]私のです。", "この本は私のです。その本も私のです。", "Kono hon wa watashi no desu. Sono hon mo watashi no desu.", "This book is mine. That book is mine too.", "も", [("は", "No additive sense."), ("の", "Wrong position."), ("を", "Object.")], "Replace は with も."),
            ("Job noun 'company employee':", "私は[___]です。", "私は会社員です。", "Watashi wa kaishain desu.", "I am a company employee.", "会社員", [("銀行員", "Bank employee."), ("専門", "Major."), ("先生", "Teacher.")], "会社員 = company employee."),
            ("Job noun 'bank employee':", "友達は[___]です。", "友達は銀行員です。", "Tomodachi wa ginkouin desu.", "My friend is a bank employee.", "銀行員", [("会社員", "Company employee."), ("学生", "Student."), ("専門", "Major.")], "銀行員 = bank employee."),
            ("Noun 'major/specialty':", "私の[___]は日本語です。", "私の専門は日本語です。", "Watashi no senmon wa nihongo desu.", "My major is Japanese.", "専門", [("会社員", "Company employee."), ("銀行員", "Bank employee."), ("図書館", "Library.")], "専門 (senmon) = major."),
            ("Repeated major:", "私の専門は英語です。ケンさんの専門[___]英語です。", "私の専門は英語です。ケンさんの専門も英語です。", "Watashi no senmon wa eigo desu. Ken-san no senmon mo eigo desu.", "My major is English. Ken's is too.", "も", [("は", "Drops 'too'."), ("の", "Wrong."), ("を", "Object.")], "Use も after ケンさんの専門."),
            ("Possessive before 専門:", "あなた[___]専門は何ですか。", "あなたの専門は何ですか。", "Anata no senmon wa nan desu ka.", "What is your major?", "の", [("は", "Topic."), ("も", "Additive."), ("を", "Object.")], "Link あなた and 専門 with の."),
            ("Contrast with different predicate:", "田中さんは会社員です。スミスさん[___]銀行員です。", "田中さんは会社員です。スミスさんは銀行員です。", "Tanaka-san wa kaishain desu. Sumisu-san wa ginkouin desu.", "Tanaka is a company employee. Smith is a bank employee.", "は", [("も", "Different jobs! Don't use も."), ("の", "Possessive."), ("を", "Object.")], "Different predicate -> use は!"),
            ("Negative copula:", "私も銀行員[___]。", "私も銀行員ではありません。", "Watashi mo ginkouin dewa arimasen.", "I am not a bank employee either.", "ではありません", [("です", "Affirmative."), ("ですか", "Question."), ("ですね", "Softener.")], "Negate with ではありません."),
            ("Also not mine:", "その時計[___]私のではありません。", "その時計も私のではありません。", "Sono tokei mo watashi no dewa arimasen.", "That watch is not mine either.", "も", [("を", "Object."), ("に", "Location."), ("か", "Question.")], "Use も for parallel negatives."),
            ("Inclusive 'also' for person:", "あの[___]も学生です。", "あの方も学生です。", "Ano kata mo gakusei desu.", "That person is also a student.", "方", [("本", "Book."), ("車", "Car."), ("傘", "Umbrella.")], "Polite person = 方."),
            ("Question marker:", "あなたも会社員です[___]。", "あなたも会社員ですか。", "Anata mo kaishain desu ka.", "Are you also a company employee?", "か", [("ね", "Confirmation."), ("も", "Already used."), ("は", "Wrong.")], "End questions with か."),
        ],
        l5_syntax=(
            "Additive Conversation Patterns",
            "Use も when sharing an identity/major and switch back to は when something differs.",
            "田中さんは会社員です。私も会社員です。",
            "Tanaka-san wa kaishain desu. Watashi mo kaishain desu.",
            "Tanaka is a company employee. I am also a company employee.",
        ),
        l5_pairs=[
            ("私も", "watashi mo", "me too / I also"),
            ("会社員", "kaishain", "company employee"),
            ("銀行員", "ginkouin", "bank employee"),
            ("専門", "senmon", "major / specialty"),
        ],
        l5_items=[
            {"kind": "conv", "scenario": "Networking at a cafe", "partner": "田中", "partner_ja": "私は会社員です。スミスさんは？", "partner_en": "I am a company employee. And you, Mr. Smith?", "prompt": "Say you are a company employee too:", "ja": "私も会社員です。", "rom": "Watashi mo kaishain desu.", "en": "I am also a company employee.", "dists": [("私は会社員です。", "Misses the natural 'too'."), ("私はも会社員です。", "Illegal はも."), ("私も銀行員です。", "Different job shouldn't use も.")], "hint": "Replace は with も."},
            {"kind": "conv", "scenario": "Comparing professions", "partner": "ユキ", "partner_ja": "私は銀行員ではありません。学生です。", "partner_en": "I am not a bank employee. I am a student.", "prompt": "Say you aren't a bank employee either — you're a company employee:", "ja": "私も銀行員ではありません。会社員です。", "rom": "Watashi mo ginkouin dewa arimasen. Kaishain desu.", "en": "I am not a bank employee either. I am a company employee.", "dists": [("私も銀行員です。", "Polarity clash."), ("私はも銀行員ではありません。", "Illegal はも."), ("私も会社員ではありません。", "Contradicts prompt.")], "hint": "Parallel negative uses も."},
            {"kind": "conv", "scenario": "University orientation", "partner": "ケン", "partner_ja": "私の専門は日本語です。あなたの専門は何ですか。", "partner_en": "My major is Japanese. What is your major?", "prompt": "Reply that your major is Japanese too:", "ja": "私の専門も日本語です。", "rom": "Watashi no senmon mo nihongo desu.", "en": "My major is also Japanese.", "dists": [("私の専門はも日本語です。", "Illegal はも."), ("私も英語です。", "Different major & awkward."), ("専門ではありません。", "Nonsense.")], "hint": "私の専門 + も + 日本語です."},
            {"kind": "conv", "scenario": "Contrasting roles", "partner": "マリア", "partner_ja": "田中さんは会社員ですね。スミスさんも会社員ですか。", "partner_en": "Tanaka is a company employee, right? Is Smith one too?", "prompt": "Clarify that Smith is NOT — he is a bank employee:", "ja": "いいえ、スミスさんは会社員ではありません。銀行員です。", "rom": "Iie, Sumisu-san wa kaishain dewa arimasen. Ginkouin desu.", "en": "No, Smith is not a company employee. He is a bank employee.", "dists": [("はい、スミスさんも銀行員です。", "Different job -> don't use も!"), ("いいえ、スミスさんも会社員です。", "Contradictory."), ("スミスさんはも銀行員です。", "Illegal はも.")], "hint": "Switch back to は when the job differs."},
            {"kind": "mc", "prompt": "Which sentence is ungrammatical?", "ja": "私も学生です。", "rom": "Watashi mo gakusei desu.", "en": "I am also a student.", "correct": "私はも学生です。", "dists": [("私も学生です。", "Valid."), ("田中さんも学生です。", "Valid."), ("これも本です。", "Valid.")], "hint": "Never combine は + も."},
            {"kind": "mc", "prompt": "Choose the right reading of 銀行員:", "ja": "あの方は銀行員です。", "rom": "Ano kata wa ginkouin desu.", "en": "That person is a bank employee.", "correct": "ぎんこういん", "dists": [("かいしゃいん", "会社員."), ("せんもん", "専門."), ("がくせい", "学生.")], "hint": "銀行 (ぎんこう) + 員 (いん)."},
            {"kind": "mc", "prompt": "Choose the right reading of 会社員:", "ja": "私は会社員ではありません。", "rom": "Watashi wa kaishain dewa arimasen.", "en": "I am not a company employee.", "correct": "かいしゃいん", "dists": [("ぎんこういん", "銀行員."), ("かいしゃ", "Missing 員."), ("しゃいん", "Missing 会.")], "hint": "会社 (かいしゃ) + 員 (いん)."},
            {"kind": "mc", "prompt": "When should you use は instead of も?", "ja": "田中さんは会社員です。スミスさんは銀行員です。", "rom": "Tanaka-san wa kaishain desu. Sumisu-san wa ginkouin desu.", "en": "Tanaka is a company employee. Smith is a bank employee.", "correct": "When the predicate differs from the previous sentence", "dists": [("When the predicate is identical", "Use も there."), ("Whenever speaking negatively", "Parallel negatives use も."), ("Before every noun", "Only for topics.")], "hint": "Same -> も; different -> は."},
            {"kind": "mc", "prompt": "What does 私の専門も英語です。 mean?", "ja": "私の専門も英語です。", "rom": "Watashi no senmon mo eigo desu.", "en": "My major is also English.", "correct": "My major is also English.", "dists": [("My friend is Japanese.", "No 友達."), ("I am also a teacher.", "No 先生."), ("My company is in Japan.", "No 会社.")], "hint": "専門 = major."},
            {"kind": "mc", "prompt": "Pick the correct parallel negative:", "ja": "これも私のではありません。", "rom": "Kore mo watashi no dewa arimasen.", "en": "This is not mine either.", "correct": "これも私のではありません。", "dists": [("これはも私のではありません。", "Illegal はも."), ("これも私ではありません。", "Drops の."), ("これも私のです。", "Affirmative.")], "hint": "これ + も + 私のではありません."},
            {"kind": "mc", "prompt": "How do you ask 'What is your major?'", "ja": "あなたの専門は何ですか。", "rom": "Anata no senmon wa nan desu ka.", "en": "What is your major?", "correct": "あなたの専門は何ですか。", "dists": [("あなたの専門は誰ですか。", "誰 is for people."), ("あなたの専門はどこですか。", "どこ is for places."), ("あなたの専門はどれですか。", "どれ means which one.")], "hint": "Use 何 (nan) before ですか."},
            {"kind": "mc", "prompt": "Translate: 'Neither this nor that is a pen.'", "ja": "これもペンではありません。それもペンではありません。", "rom": "Kore mo pen dewa arimasen. Sore mo pen dewa arimasen.", "en": "Neither this nor that is a pen.", "correct": "これもペンではありません。それもペンではありません。", "dists": [("これはペンです。それもペンです。", "Affirmative."), ("これもペンです。", "Affirmative."), ("これはもペンではありません。", "Illegal はも.")], "hint": "Use も + ではありません for both."},
            {"kind": "mc", "prompt": "Select the correct sentence:", "ja": "スミスさんも大学はここです。", "rom": "Sumisu-san mo daigaku wa koko desu.", "en": "Smith's university is here too.", "correct": "スミスさんも大学はここです。", "dists": [("スミスさんはも大学はここです。", "Illegal はも."), ("スミスさんもを大学です。", "Illegal もを."), ("スミスさんもが大学です。", "Illegal もが.")], "hint": "も stands cleanly on its own."},
        ],
    )


def _node_09() -> Dict[str, Any]:
    nid = "N5-NODE-09"
    slug, title, is_lab = NODE_META[9]
    vocab = [
        make_vocab(vocab_id(9, 1), "まちがい", "間違い", "machigai", "mistake / error", "noun", "3 (nakadaka)"),
        make_vocab(vocab_id(9, 2), "ほんとう", "本当", "hontou", "true / really", "noun", "0 (heiban)"),
        make_vocab(vocab_id(9, 3), "ちがいます", "違います", "chigaimasu", "that's wrong / different", "verb", "4 (nakadaka)"),
        make_vocab(vocab_id(9, 4), "じゃありません", None, "ja arimasen", "is not (conversational polite)", "expression", "0 (heiban)"),
    ]
    kanji = [
        kv_entry(
            "間", nid, 1, "kunyomi", "ま", "ma", "interval / gap (in 間違い)",
            [{"kanji": "間違い", "kana": "まちがい", "romaji": "machigai", "english": "mistake / error"}],
            [{"variant_id": "KANJI-N5-020-V2", "reading_type": "kunyomi_spatial", "reading_kana": "あいだ", "hint": "Between (Node 14)"}],
        ),
    ]

    return build_standard_node(
        node_id=nid,
        batch_number=2,
        slug=slug,
        title=title,
        display_order=9,
        is_lab=is_lab,
        prerequisites=prerequisites_for(9),
        pedagogical_focus="Correct misconceptions politely using いいえ、違います, 間違いです, 本当ですか, and the conversational negative copula じゃありません (equivalent to ではありません).",
        grammar_summary={
            "rule_id": "GR-N5-09",
            "name": "Negative Deixis & Polar Discrimination",
            "syntax_pattern": "いいえ、違います / [N] じゃありません / 本当ですか",
            "explanation": "Use 違います ('That's wrong / different') to correct false statements concisely. In everyday spoken Japanese, じゃありません is the natural contraction of formal ではありません.",
            "particle_mechanics": "では contracts to じゃ in speech. Both ではありません (formal/written) and じゃありません (polite spoken) mean 'is not'.",
        },
        core_vocabulary=vocab,
        unlocked_kanji_variants=kanji,
        lesson_titles=[
            "Correcting Politely: 違います & じゃありません",
            "Formal vs Spoken Negative Contrast",
            "Assembling Correction Turns",
            "Negative Register & Polarity Cloze",
            "Fact-Checking & Clarification Mastery",
        ],
        l1_syntax=(
            "Pattern: いいえ、違います。[N] じゃありません。",
            "Use 違います to deny a wrong statement, and じゃありません as the spoken equivalent of ではありません.",
            "いいえ、違います。学生じゃありません。",
            "Iie, chigaimasu. Gakusei ja arimasen.",
            "No, that is wrong. I am not a student.",
        ),
        l1_pairs=[
            ("間違い", "machigai", "mistake / error"),
            ("本当", "hontou", "true / really"),
            ("違います", "chigaimasu", "is wrong / different"),
            ("じゃありません", "ja arimasen", "is not (spoken polite)"),
        ],
        l1_mcs=[
            ("How do you say 'No, that's wrong' politely?", "いいえ、違います。", "Iie, chigaimasu.", "No, that is wrong.", "いいえ、違います。", [("はい、違います。", "Clashes はい with denial."), ("いいえ、本当です。", "Means 'No, it's true.'"), ("いいえ、そうです。", "Clashes いいえ with そう.")], "違います politely corrects a mistake."),
            ("Which spoken form equals formal ではありません?", "田中さんは学生じゃありません。", "Tanaka-san wa gakusei ja arimasen.", "Tanaka is not a student.", "じゃありません", [("じゃです", "Ungrammatical."), ("ではです", "Ungrammatical."), ("ありません", "Needs じゃ or では before it.")], "では contracts to じゃ in speech."),
            ("How do you express surprise asking 'Really?'", "本当ですか。", "Hontou desu ka.", "Really?", "本当ですか。", [("間違いですか。", "Asks 'is it a mistake?'"), ("違いますか。", "Asks 'is it wrong?'"), ("そうです。", "Statement.")], "本当ですか = 'Really? / Is that true?'"),
            ("What does 間違い mean?", "それは間違いです。", "Sore wa machigai desu.", "That is a mistake.", "mistake / error", [("truth", "本当."), ("library", "図書館."), ("company", "会社.")], "間違い (machigai) = mistake."),
            ("Select the reading of 間違い:", "これは間違いではありません。", "Kore wa machigai dewa arimasen.", "This is not a mistake.", "まちがい", [("あいだがい", "間 reads ま in 間違い."), ("ほんとう", "本当."), ("ちがい", "違い.")], "間 (ま) + 違 (ちが) + い."),
            ("Select the reading of 本当:", "これは本当ですか。", "Kore wa hontou desu ka.", "Is this true?", "ほんとう", [("まちがい", "間違い."), ("ちがいます", "違います."), ("ほんとけい", "Incorrect.")], "本 (ほん) + 当 (とう)."),
            ("Say 'That is not true' (using じゃありません):", "それは本当じゃありません。", "Sore wa hontou ja arimasen.", "That is not true.", "それは本当じゃありません。", [("それは本当です。", "Affirmative."), ("それは本当じゃです。", "Ungrammatical."), ("それは間違いです。", "Says 'it is a mistake', not the literal phrasing.")], "本当 + じゃありません."),
            ("Which register fits everyday friendly-polite conversation?", "私は先生じゃありません。", "Watashi wa sensei ja arimasen.", "I am not a teacher.", "じゃありません", [("ではありません", "More formal/written (still polite)."), ("じゃないだ", "Ungrammatical."), ("ではです", "Ungrammatical.")], "じゃありません is natural spoken polite."),
            ("Translate: 'Is that a mistake?'", "それは間違いですか。", "Sore wa machigai desu ka.", "Is that a mistake?", "それは間違いですか。", [("それは本当ですか。", "Is that true?"), ("それは違います。", "Statement."), ("それは間違いじゃありません。", "Negative statement.")], "間違い + ですか."),
        ],
        l2_syntax=(
            "Pattern: いいえ、間違いではありません / じゃありません",
            "Contrast 違います (correction) with 本当 (truth) and 間違い (mistake) across formal and spoken negatives.",
            "いいえ、間違いじゃありません。",
            "Iie, machigai ja arimasen.",
            "No, it is not a mistake.",
        ),
        l2_pairs=[
            ("本当です", "hontou desu", "it is true"),
            ("本当じゃありません", "hontou ja arimasen", "it is not true"),
            ("間違いです", "machigai desu", "it is a mistake"),
            ("間違いじゃありません", "machigai ja arimasen", "it is not a mistake"),
            ("違います", "chigaimasu", "that is wrong / different"),
        ],
        l2_mcs=[
            ("Convert '私は会社員ではありません。' to natural spoken polite Japanese:", "私は会社員じゃありません。", "Watashi wa kaishain ja arimasen.", "I am not a company employee.", "私は会社員じゃありません。", [("私は会社員じゃです。", "Invalid."), ("私は会社員ではありません。", "Same formal version."), ("私は会社員です。", "Affirmative.")], "Swap では → じゃ."),
            ("Say 'That is NOT a mistake. It is true.'", "それは間違いじゃありません。本当です。", "Sore wa machigai ja arimasen. Hontou desu.", "That is not a mistake. It is true.", "それは間違いじゃありません。本当です。", [("それは本当じゃありません。間違いです。", "Reversed."), ("それは間違いです。本当です。", "Contradictory."), ("それは違います。", "Says the opposite.")], "Negate 間違い, affirm 本当."),
            ("Correct someone asking 'これはあなたの車ですか。':", "いいえ、違います。友達の車です。", "Iie, chigaimasu. Tomodachi no kuruma desu.", "No, that's wrong. It is my friend's car.", "いいえ、違います。友達の車です。", [("はい、違います。", "Polarity clash."), ("いいえ、本当です。", "Doesn't deny."), ("はい、友達の車です。", "Polarity clash.")], "Start with いいえ、違います。"),
            ("Say 'That person is not a bank employee' (spoken polite):", "あの方は銀行員じゃありません。", "Ano kata wa ginkouin ja arimasen.", "That person is not a bank employee.", "あの方は銀行員じゃありません。", [("あの方は銀行員です。", "Affirmative."), ("あの方は会社員じゃありません。", "Company employee."), ("あの方は銀行員じゃ。", "Incomplete.")], "銀行員 + じゃありません."),
            ("Pick the valid denial of '本当ですか。':", "いいえ、本当じゃありません。", "Iie, hontou ja arimasen.", "No, it is not true.", "いいえ、本当じゃありません。", [("はい、本当じゃありません。", "Polarity clash."), ("いいえ、本当です。", "Polarity clash."), ("いいえ、違いますか。", "Unnatural question.")], "Keep いいえ + じゃありません."),
            ("Say 'This dictionary is not mine' (spoken polite):", "この辞書は私じゃありません。", "Kono jisho wa watashi ja arimasen.", "This dictionary is not mine.", "この辞書は私のじゃありません。", [("この辞書は私じゃありません。", "Drops の!"), ("この辞書は私のです。", "Affirmative."), ("この辞書は私ので。", "Incomplete.")], "Always keep の before じゃありません too!"),
            ("Select the sentence that means 'No, I am not Tanaka':", "いいえ、違います。私は田中じゃありません。", "Iie, chigaimasu. Watashi wa Tanaka ja arimasen.", "No, that's wrong. I am not Tanaka.", "いいえ、違います。私は田中じゃありません。", [("いいえ、田中です。", "Polarity clash."), ("はい、違います。", "Polarity clash."), ("私はスミスじゃありません。", "Denies Smith.")], "いいえ、違います + 田中じゃありません."),
            ("Choose the negative question 'Isn't that a mistake?'", "それは間違いじゃありませんか。", "Sore wa machigai ja arimasen ka.", "Isn't that a mistake?", "それは間違いじゃありませんか。", [("それは間違いですか。", "Affirmative question."), ("それは間違いじゃありません。", "Statement."), ("それは本当ですか。", "Asks if true.")], "End じゃありません with か."),
            ("Say 'My major is not English' (spoken polite):", "私の専門は英語じゃありません。", "Watashi no senmon wa eigo ja arimasen.", "My major is not English.", "私の専門は英語じゃありません。", [("私の専門は日本語じゃありません。", "Japanese."), ("私の専門は英語です。", "Affirmative."), ("私も英語じゃありません。", "Unnatural も.")], "英語 + じゃありません."),
            ("Say 'The classroom is not here' (spoken polite):", "教室はここじゃありません。", "Kyoushitsu wa koko ja arimasen.", "The classroom is not here.", "教室はここじゃありません。", [("教室はこれじゃありません。", "Object pronoun."), ("教室はここです。", "Affirmative."), ("教室はあそこじゃありません。", "Over there.")], "ここ + じゃありません."),
            ("Pick the polite denial with NO polarity error:", "いいえ、違います。それは私のじゃありません。", "Iie, chigaimasu. Sore wa watashi no ja arimasen.", "No, that's wrong. That is not mine.", "いいえ、違います。それは私のじゃありません。", [("はい、違います。", "Clash."), ("いいえ、本当です。", "Clash."), ("いいえ、私のです。", "Clash.")], "いいえ pairs with 違います and じゃありません."),
            ("Translate: 'Is it NOT true?'", "本当じゃありませんか。", "Hontou ja arimasen ka.", "Isn't it true?", "本当じゃありませんか。", [("本当ですか。", "Is it true?"), ("間違いですか。", "Is it a mistake?"), ("違いますか。", "Is it wrong?")], "本当 + じゃありません + か."),
            ("Which phrase politely tells someone their assumption is incorrect?", "いいえ、違います。", "Iie, chigaimasu.", "No, that's not right.", "いいえ、違います。", [("はい、そうです。", "Agrees."), ("ああ、そうですか。", "Acknowledges."), ("どうぞよろしく。", "Introduction closing.")], "違います = different / wrong."),
        ],
        l3_syntax=(
            "Assemble: いいえ、違います。[N] じゃありません",
            "Place じゃありません directly at the end of spoken polite negative statements.",
            "いいえ、違います。これは間違いじゃありません。",
            "Iie, chigaimasu. Kore wa machigai ja arimasen.",
            "No, that is wrong. This is not a mistake.",
        ),
        l3_wbs=[
            ("Build: 'No, that is wrong.'", "いいえ、違います。", "Iie, chigaimasu.", "No, that is wrong.", ["いいえ", "違います"], ["はい", "そう"], "いいえ + 違います."),
            ("Build: 'Really?'", "本当ですか。", "Hontou desu ka.", "Really?", ["本当", "です", "か"], ["間違い"], "本当 + です + か."),
            ("Build: 'That is a mistake.'", "それは間違いです。", "Sore wa machigai desu.", "That is a mistake.", ["それ", "は", "間違い", "です"], ["本当"], "それ + は + 間違い + です."),
            ("Build: 'This is not a mistake.'", "これは間違いじゃありません。", "Kore wa machigai ja arimasen.", "This is not a mistake.", ["これ", "は", "間違い", "じゃありません"], ["です"], "これ + は + 間違い + じゃありません."),
            ("Build: 'That is not true.'", "それは本当じゃありません。", "Sore wa hontou ja arimasen.", "That is not true.", ["それ", "は", "本当", "じゃありません"], ["です"], "それ + は + 本当 + じゃありません."),
            ("Build: 'I am not a student.' (spoken polite)", "私は学生じゃありません。", "Watashi wa gakusei ja arimasen.", "I am not a student.", ["私", "は", "学生", "じゃありません"], ["先生"], "私 + は + 学生 + じゃありません."),
            ("Build: 'Tanaka is not a bank employee.' (spoken polite)", "田中さんは銀行員じゃありません。", "Tanaka-san wa ginkouin ja arimasen.", "Tanaka is not a bank employee.", ["田中", "さん", "は", "銀行員", "じゃありません"], ["会社員"], "田中 + さん + は + 銀行員 + じゃありません."),
            ("Build: 'This umbrella is not mine.' (spoken polite)", "この傘は私のじゃありません。", "Kono kasa wa watashi no ja arimasen.", "This umbrella is not mine.", ["この", "傘", "は", "私", "の", "じゃありません"], ["です"], "Keep の before じゃありません."),
            ("Build: 'The library is not here.' (spoken polite)", "図書館はここじゃありません。", "Toshokan wa koko ja arimasen.", "The library is not here.", ["図書館", "は", "ここ", "じゃありません"], ["あそこ"], "図書館 + は + ここ + じゃありません."),
            ("Build: 'Isn't that a mistake?'", "それは間違いじゃありませんか。", "Sore wa machigai ja arimasen ka.", "Isn't that a mistake?", ["それ", "は", "間違い", "じゃありません", "か"], ["本当"], "End with か."),
            ("Build: 'No, it is not Mr. Smith's car.' (spoken polite)", "いいえ、スミスさんの車じゃありません。", "Iie, Sumisu-san no kuruma ja arimasen.", "No, it is not Smith's car.", ["いいえ", "スミス", "さん", "の", "車", "じゃありません"], ["はい"], "いいえ + スミスさんの車 + じゃありません."),
            ("Build: 'That person is not a teacher.' (spoken polite)", "あの方は先生じゃありません。", "Ano kata wa sensei ja arimasen.", "That person is not a teacher.", ["あの", "方", "は", "先生", "じゃありません"], ["学生"], "あの + 方 + は + 先生 + じゃありません."),
            ("Build: 'Yes, it is true.'", "はい、本当です。", "Hai, hontou desu.", "Yes, it is true.", ["はい", "本当", "です"], ["いいえ", "間違い"], "はい + 本当 + です."),
            ("Build: 'That is also wrong.'", "それも間違いです。", "Sore mo machigai desu.", "That is also wrong.", ["それ", "も", "間違い", "です"], ["は"], "それ + も + 間違い + です."),
        ],
        l4_syntax=(
            "Cloze Focus: 違います, 本当, 間違い & じゃありません",
            "Discriminate between polite correction, truth, error, and spoken negative register.",
            "いいえ、違います。本当じゃありません。",
            "Iie, chigaimasu. Hontou ja arimasen.",
            "No, that is wrong. It is not true.",
        ),
        l4_clozes=[
            ("Polite correction verb:", "いいえ、[___]。", "いいえ、違います。", "Iie, chigaimasu.", "No, that is wrong.", "違います", [("本当", "Needs です."), ("間違い", "Needs です."), ("そうです", "Agrees.")], "いいえ、違います。"),
            ("Spoken negative copula:", "私は先生[___]。", "私は先生じゃありません。", "Watashi wa sensei ja arimasen.", "I am not a teacher.", "じゃありません", [("です", "Affirmative."), ("ですか", "Question."), ("か", "Incomplete.")], "Contracted polite negative = じゃありません."),
            ("Noun 'mistake':", "それは[___]です。", "それは間違いです。", "Sore wa machigai desu.", "That is a mistake.", "間違い", [("本当", "Truth."), ("車", "Car."), ("教室", "Classroom.")], "間違い (machigai) = mistake."),
            ("Noun 'true / really':", "[___]ですか。", "本当ですか。", "Hontou desu ka.", "Really?", "本当", [("間違い", "Mistake."), ("誰", "Who."), ("どこ", "Where.")], "本当ですか = 'Really?'"),
            ("Negate 'true':", "それは本当[___]。", "それは本当じゃありません。", "Sore wa hontou ja arimasen.", "That is not true.", "じゃありません", [("です", "Affirmative."), ("ですか", "Question."), ("ですね", "Softener.")], "Use じゃありません."),
            ("Negate 'mistake':", "これは間違い[___]。", "これは間違いじゃありません。", "Kore wa machigai ja arimasen.", "This is not a mistake.", "じゃありません", [("です", "Affirmative."), ("ではありませんか", "Question."), ("か", "Incomplete.")], "Statement negative = じゃありません."),
            ("Binary word matching 違います (with denial):", "[___]、それは違います。", "いいえ、それは違います。", "Iie, sore wa chigaimasu.", "No, that is wrong.", "いいえ", [("はい", "Polarity clash."), ("そう", "Doesn't fit."), ("ああ", "Aizuchi.")], "Always pair 違います with いいえ."),
            ("Possessive before じゃありません:", "あの車は私[___]じゃありません。", "あの車は私のじゃありません。", "Ano kuruma wa watashi no ja arimasen.", "That car is not mine.", "の", [("は", "Wrong."), ("を", "Object."), ("か", "Question.")], "Keep の to mean 'mine'."),
            ("Additive 'also a mistake':", "これ[___]間違いです。", "これも間違いです。", "Kore mo machigai desu.", "This is also a mistake.", "も", [("は", "Drops 'also'."), ("の", "Possessive."), ("を", "Object.")], "Use も for 'also'."),
            ("Negative check question:", "それは本当じゃありません[___]。", "それは本当じゃありませんか。", "Sore wa hontou ja arimasen ka.", "Isn't that true?", "か", [("ね", "Softener."), ("は", "Wrong."), ("の", "Wrong.")], "Questions end in か."),
            ("Place pronoun with negative:", "図書館は[___]じゃありません。", "図書館はここじゃありません。", "Toshokan wa koko ja arimasen.", "The library is not here.", "ここ", [("これ", "Object pronoun."), ("それ", "Object pronoun."), ("どれ", "Question word.")], "Use ここ for places."),
            ("Topic particle:", "その時計[___]田中さんのじゃありません。", "その時計は田中さんのじゃありません。", "Sono tokei wa Tanaka-san no ja arimasen.", "That watch is not Tanaka's.", "は", [("の", "Wrong."), ("を", "Object."), ("か", "Question.")], "Mark topic with は."),
            ("Formal equivalent of じゃ:", "私は銀行員で[___]ありません。", "私は銀行員ではありません。", "Watashi wa ginkouin dewa arimasen.", "I am not a bank employee.", "は", [("わ", "Spelled は."), ("を", "Wrong."), ("が", "Wrong.")], "Formal では uses は."),
            ("Affirming truth:", "はい、[___]です。", "はい、本当です。", "Hai, hontou desu.", "Yes, it is true.", "本当", [("間違い", "Mistake."), ("違います", "Wrong verb."), ("どこ", "Where.")], "はい、本当です。"),
        ],
        l5_syntax=(
            "Polite Fact-Checking & Corrections",
            "Combine いいえ、違います with じゃありません (spoken) or ではありません (formal) and 本当ですか.",
            "いいえ、違います。会社員じゃありません。",
            "Iie, chigaimasu. Kaishain ja arimasen.",
            "No, that's wrong. I am not a company employee.",
        ),
        l5_pairs=[
            ("いいえ、違います", "iie, chigaimasu", "no, that is wrong"),
            ("本当ですか", "hontou desu ka", "really?"),
            ("間違いです", "machigai desu", "it is a mistake"),
            ("じゃありません", "ja arimasen", "is not (spoken polite)"),
        ],
        l5_items=[
            {"kind": "conv", "scenario": "Checking a name card", "partner": "スミス", "partner_ja": "田中さんは銀行員ですね。", "partner_en": "Tanaka is a bank employee, right?", "prompt": "Correct him politely using 違います and じゃありません:", "ja": "いいえ、違います。銀行員じゃありません。会社員です。", "rom": "Iie, chigaimasu. Ginkouin ja arimasen. Kaishain desu.", "en": "No, that's wrong. He is not a bank employee. He is a company employee.", "dists": [("はい、違います。", "Polarity clash."), ("いいえ、銀行員です。", "Polarity clash."), ("本当ですか。", "Doesn't correct him.")], "hint": "いいえ、違います + 銀行員じゃありません + 会社員です."},
            {"kind": "conv", "scenario": "Surprising news", "partner": "ユキ", "partner_ja": "あの方は私の友達ではありません。先生です。", "partner_en": "That person is not my friend. He is a teacher.", "prompt": "React with surprise asking 'Really?':", "ja": "本当ですか。ああ、そうですか。", "rom": "Hontou desu ka. Aa, sou desu ka.", "en": "Really? Oh, I see.", "dists": [("いいえ、違います。", "Doesn't fit reacting politely."), ("間違いです。", "Too blunt."), ("これは私のです。", "Off topic.")], "hint": "本当ですか + aizuchi."},
            {"kind": "conv", "scenario": "Checking an umbrella", "partner": "ケン", "partner_ja": "この傘は田中さんのですね。", "partner_en": "This umbrella is Tanaka's, right?", "prompt": "Deny politely using じゃありません:", "ja": "いいえ、田中さんのじゃありません。スミスさんのです。", "rom": "Iie, Tanaka-san no ja arimasen. Sumisu-san no desu.", "en": "No, it is not Tanaka's. It is Smith's.", "dists": [("いいえ、田中さんじゃありません。", "Drops の."), ("はい、スミスさんのです。", "Polarity clash."), ("間違いじゃありません。", "Wrong meaning.")], "hint": "Keep の before じゃありません."},
            {"kind": "conv", "scenario": "Checking a mistake", "partner": "マリア", "partner_ja": "これは間違いですか。", "partner_en": "Is this a mistake?", "prompt": "Reassure her that it is not a mistake:", "ja": "いいえ、間違いじゃありません。", "rom": "Iie, machigai ja arimasen.", "en": "No, it is not a mistake.", "dists": [("はい、間違いじゃありません。", "Polarity clash."), ("いいえ、本当じゃありません。", "Says it is NOT true."), ("はい、そうです。", "Says it IS a mistake.")], "hint": "いいえ + 間違いじゃありません."},
            {"kind": "mc", "prompt": "Which pair means the exact same thing (formal vs spoken polite)?", "ja": "学生じゃありません。", "rom": "Gakusei ja arimasen.", "en": "I am not a student.", "correct": "ではありません / じゃありません", "dists": [("です / ですか", "Statement vs question."), ("本当 / 間違い", "Opposites."), ("はい / いいえ", "Opposites.")], "hint": "では contracts to じゃ."},
            {"kind": "mc", "prompt": "Select the reading of 間 in 間違い:", "ja": "間違いです。", "rom": "Machigai desu.", "en": "It is a mistake.", "correct": "ま", "dists": [("あいだ", "Spatial 'between' (Node 14)."), ("かん", "Onyomi in 時間."), ("ほん", "本.")], "hint": "間 = ま in 間違い."},
            {"kind": "mc", "prompt": "What does 本当じゃありませんか。 mean?", "ja": "本当じゃありませんか。", "rom": "Hontou ja arimasen ka.", "en": "Isn't it true?", "correct": "Isn't it true?", "dists": [("Is it a mistake?", "間違い."), ("No, it's wrong.", "違います."), ("Yes, really.", "本当です.")], "hint": "本当 + negative question."},
            {"kind": "mc", "prompt": "Pick the natural polite correction:", "ja": "いいえ、違います。", "rom": "Iie, chigaimasu.", "en": "No, that is wrong.", "correct": "いいえ、違います。", "dists": [("はい、違います。", "Polarity clash."), ("いいえ、そうです。", "Polarity clash."), ("そうですか。", "Not a correction.")], "hint": "いいえ + 違います."},
            {"kind": "mc", "prompt": "What is the kanji for 'mistake'?", "ja": "それは間違いではありません。", "rom": "Sore wa machigai dewa arimasen.", "en": "That is not a mistake.", "correct": "間違い", "dists": [("本当", "True."), ("学校", "School."), ("銀行", "Bank.")], "hint": "間 + 違 + い."},
            {"kind": "mc", "prompt": "Choose the right negative for 'not mine' in spoken polite speech:", "ja": "私のじゃありません。", "rom": "Watashi no ja arimasen.", "en": "It is not mine.", "correct": "私のじゃありません。", "dists": [("私じゃありません。", "Means 'It is not me.'"), ("私のではありませんか。", "Question."), ("私のです。", "Affirmative.")], "hint": "Keep の."},
            {"kind": "mc", "prompt": "Which sentence has a polarity mismatch?", "ja": "いいえ、本当じゃありません。", "rom": "Iie, hontou ja arimasen.", "en": "No, it is not true.", "correct": "はい、違います。", "dists": [("いいえ、違います。", "Consistent."), ("いいえ、間違いじゃありません。", "Consistent."), ("はい、本当です。", "Consistent.")], "hint": "Never pair はい with 違います."},
            {"kind": "mc", "prompt": "Select the reading of 本当:", "ja": "それは本当です。", "rom": "Sore wa hontou desu.", "en": "That is true.", "correct": "ほんとう", "dists": [("まちがい", "間違い."), ("ちがう", "違う."), ("ほんじ", "Incorrect.")], "hint": "本 + 当."},
            {"kind": "mc", "prompt": "Which phrase means 'Really? / Is that true?'", "ja": "本当ですか。", "rom": "Hontou desu ka.", "en": "Really?", "correct": "本当ですか。", "dists": [("間違いですか。", "Is it a mistake?"), ("誰ですか。", "Who is it?"), ("どこですか。", "Where is it?")], "hint": "本当 + ですか."},
        ],
    )


def _node_10() -> Dict[str, Any]:
    nid = "N5-NODE-10"
    slug, title, is_lab = NODE_META[10]
    # Milestone Lab 2: STRICTLY 0 new vocab, 0 new kanji
    return build_standard_node(
        node_id=nid,
        batch_number=2,
        slug=slug,
        title=title,
        display_order=10,
        is_lab=is_lab,
        prerequisites=prerequisites_for(10),
        pedagogical_focus="Synthesize Nodes 06–09 across 5 multi-turn dialogues covering lost-and-found ownership, campus tours, workplace/major intros, and polite corrections.",
        grammar_summary={
            "rule_id": "GR-N5-10",
            "name": "Milestone Lab 2: Campus Locations & Ownership",
            "syntax_pattern": "[N1] の [N2] / ここ・そこ・あそこ・どこ / [N] も / 違います・じゃありません",
            "explanation": "Zero new vocabulary or kanji. Combine possession (の), spatial coordinates (ここ/そこ/あそこ/どこ), inclusive topic も, and polite corrections (違います / じゃありません) in realistic campus and workplace scenarios.",
            "particle_mechanics": "Integrates の, も (replacing は), は (contrasting topics), and か across connected dialogue turns.",
        },
        core_vocabulary=[],
        unlocked_kanji_variants=[],
        lesson_titles=[
            "Lab Review: Ownership, Places & も",
            "Lab Drills: Correcting Misconceptions",
            "Lab Assembly: Multi-Clause Turns",
            "Lab Cloze: Batch 02 Particle Check",
            "5 Multi-Turn Roleplay Dialogues",
        ],
        l1_syntax=(
            "Synthesis: Nodes 06–09",
            "Link nouns with の, locate facilities with ここ/そこ/あそこ/どこ, share predicates with も, and correct politely with 違います / じゃありません.",
            "図書館はあそこです。私も大学です。",
            "Toshokan wa asoko desu. Watashi mo daigaku desu.",
            "The library is over there. I am at the university too.",
        ),
        l1_pairs=[
            ("誰の車ですか", "dare no kuruma desu ka", "whose car is it?"),
            ("図書館はどこですか", "toshokan wa doko desu ka", "where is the library?"),
            ("私も会社員です", "watashi mo kaishain desu", "I am also a company employee"),
            ("いいえ、違います", "iie, chigaimasu", "no, that is wrong"),
            ("本当ですか", "hontou desu ka", "really?"),
        ],
        l1_mcs=[
            ("Which phrase asks 'Whose watch is this?'", "これは誰の時計ですか。", "Kore wa dare no tokei desu ka.", "Whose watch is this?", "これは誰の時計ですか。", [("これはどの時計ですか。", "Which watch."), ("これは誰時計ですか。", "Missing の."), ("これは誰が時計ですか。", "Wrong particle.")], "誰 + の + 時計."),
            ("Which phrase means 'That is mine'?", "それは私のです。", "Sore wa watashi no desu.", "That is mine.", "それは私のです。", [("それは私です。", "Means 'That is me.'"), ("それは私はです。", "Invalid."), ("それは誰のです。", "Question.")], "Keep の."),
            ("Ask politely 'Excuse me, where is the classroom?'", "すみません。教室はどこですか。", "Sumimasen. Kyoushitsu wa doko desu ka.", "Excuse me. Where is the classroom?", "すみません。教室はどこですか。", [("教室はどれですか。", "Wrong question word."), ("教室はここです。", "Statement."), ("教室はあそこですか。", "Asks if over there.")], "すみません + 教室はどこですか."),
            ("Pick the reading of 学校:", "ここは学校です。", "Koko wa gakkou desu.", "Here is the school.", "がっこう", [("がくこう", "Missing geminate っ."), ("としょかん", "Library."), ("きょうしつ", "Classroom.")], "がっ + こう."),
            ("Pick the reading of 銀行員:", "私は銀行員です。", "Watashi wa ginkouin desu.", "I am a bank employee.", "ぎんこういん", [("かいしゃいん", "Company employee."), ("せんもん", "Major."), ("だいがく", "University.")], "ぎん + こう + いん."),
            ("Say 'I am also a company employee':", "私も会社員です。", "Watashi mo kaishain desu.", "I am also a company employee.", "私も会社員です。", [("私はも会社員です。", "Illegal はも."), ("私も銀行員です。", "Bank employee."), ("私は会社員です。", "Drops 'also'.")], "も replaces は."),
            ("Say 'My major is Japanese':", "私の専門は日本語です。", "Watashi no senmon wa nihongo desu.", "My major is Japanese.", "私の専門は日本語です。", [("私も専門は日本語です。", "Wrong particle."), ("私の専門は会社です。", "Company."), ("私の日本語は専門です。", "Reversed.")], "私の専門 + は + 日本語です."),
            ("Pick the spoken equivalent of ではありません:", "学生じゃありません。", "Gakusei ja arimasen.", "I am not a student.", "じゃありません", [("じゃです", "Invalid."), ("ではです", "Invalid."), ("ありません", "Incomplete.")], "では contracts to じゃ."),
            ("What does 本当ですか mean?", "本当ですか。", "Hontou desu ka.", "Really?", "Really? / Is that true?", [("Is it a mistake?", "間違いですか."), ("Where is it?", "どこですか."), ("Whose is it?", "誰のですか.")], "本当 = truth."),
            ("Which kanji word means 'mistake'?", "それは間違いです。", "Sore wa machigai desu.", "That is a mistake.", "間違い", [("本当", "Truth."), ("専門", "Major."), ("大学", "University.")], "間 + 違 + い."),
            ("Which spatial word means 'there (near listener)'?", "そこは図書館です。", "Soko wa toshokan desu.", "That place is the library.", "そこ", [("ここ", "Near speaker."), ("あそこ", "Far from both."), ("どこ", "Where.")], "そこ = near listener."),
            ("Pick the reading of 車 (car):", "これは友達の車です。", "Kore wa tomodachi no kuruma desu.", "This is my friend's car.", "くるま", [("しゃ", "Used in compounds."), ("かさ", "Umbrella."), ("じしょ", "Dictionary.")], "Standalone car = くるま."),
            ("Pick the polite denial expression:", "いいえ、違います。", "Iie, chigaimasu.", "No, that is wrong.", "いいえ、違います。", [("はい、そうです。", "Agrees."), ("ああ、そうですか。", "Aizuchi."), ("どうぞよろしく。", "Closing.")], "違います = wrong / different."),
        ],
        l2_syntax=(
            "Review: Negative Ownership, Places & Parallelism",
            "Align いいえ with ではありません / じゃありません / 違います, and use も for parallel negatives.",
            "これも私のではありません。",
            "Kore mo watashi no dewa arimasen.",
            "This is not mine either.",
        ),
        l2_pairs=[
            ("私のではありません", "watashi no dewa arimasen", "it is not mine"),
            ("私のじゃありません", "watashi no ja arimasen", "it is not mine (spoken)"),
            ("ここじゃありません", "koko ja arimasen", "it is not here"),
            ("私も銀行員ではありません", "watashi mo ginkouin dewa arimasen", "I am not a bank employee either"),
            ("間違いじゃありません", "machigai ja arimasen", "it is not a mistake"),
        ],
        l2_mcs=[
            ("Deny ownership of a watch (spoken polite):", "いいえ、私のじゃありません。", "Iie, watashi no ja arimasen.", "No, it is not mine.", "いいえ、私のじゃありません。", [("いいえ、私じゃありません。", "Drops の."), ("はい、私のじゃありません。", "Polarity clash."), ("いいえ、私のです。", "Polarity clash.")], "Keep の!"),
            ("Deny 'そこは図書館ですか。' from inside the classroom:", "いいえ、ここは図書館ではありません。教室です。", "Iie, koko wa toshokan dewa arimasen. Kyoushitsu desu.", "No, this is not the library. It is the classroom.", "いいえ、ここは図書館ではありません。教室です。", [("いいえ、そこは図書館ではありません。", "Perspective shift: そこ -> ここ."), ("はい、教室です。", "Polarity clash."), ("いいえ、教室ではありません。", "Denies classroom.")], "Partner's そこ -> your ここ."),
            ("Parallel negative: 'Smith is not a bank employee either':", "スミスさんも銀行員ではありません。", "Sumisu-san mo ginkouin dewa arimasen.", "Smith is not a bank employee either.", "スミスさんも銀行員ではありません。", [("スミスさんはも銀行員ではありません。", "Illegal はも."), ("スミスさんも会社員ではありません。", "Company employee."), ("スミスさんも銀行員です。", "Affirmative.")], "も + ではありません."),
            ("Deny 'それは間違いですか。':", "いいえ、間違いじゃありません。本当です。", "Iie, machigai ja arimasen. Hontou desu.", "No, it is not a mistake. It is true.", "いいえ、間違いじゃありません。本当です。", [("いいえ、本当じゃありません。", "Denies truth."), ("はい、間違いじゃありません。", "Polarity clash."), ("いいえ、間違いです。", "Polarity clash.")], "Negate 間違い, affirm 本当."),
            ("Contrast jobs without misusing も:", "いいえ、私は会社員じゃありません。銀行員です。", "Iie, watashi wa kaishain ja arimasen. Ginkouin desu.", "No, I am not a company employee. I am a bank employee.", "いいえ、私は会社員じゃありません。銀行員です。", [("いいえ、私も銀行員です。", "Clashes with 'not a company employee'."), ("私はも会社員じゃありません。", "Illegal はも."), ("はい、銀行員です。", "Polarity clash.")], "Use は for contrasting predicates."),
            ("Say 'That car over there is not my friend's':", "あの車は友達のではありません。", "Ano kuruma wa tomodachi no dewa arimasen.", "That car over there is not my friend's.", "あの車は友達のではありません。", [("あの車は友達ではありません。", "Drops の."), ("この車は友達のではありません。", "Near speaker."), ("あの車は友達のです。", "Affirmative.")], "友達の + ではありません."),
            ("Say 'My major is not English either':", "私の専門も英語ではありません。", "Watashi no senmon mo eigo dewa arimasen.", "My major is not English either.", "私の専門も英語ではありません。", [("私の専門はも英語ではありません。", "Illegal はも."), ("私の専門も英語です。", "Affirmative."), ("私の専門も日本語ではありません。", "Japanese.")], "私の専門 + も + 英語ではありません."),
            ("Say 'That place over there is not the university':", "あそこは大学じゃありません。", "Asoko wa daigaku ja arimasen.", "That place over there is not the university.", "あそこは大学じゃありません。", [("あれは大学じゃありません。", "Object pronoun."), ("あそこは大学です。", "Affirmative."), ("ここは大学じゃありません。", "Here.")], "あそこ + じゃありません."),
            ("Pick the valid correction with 違います:", "いいえ、違います。それは私のです。", "Iie, chigaimasu. Sore wa watashi no desu.", "No, that's wrong. That is mine.", "いいえ、違います。それは私のです。", [("はい、違います。", "Polarity clash."), ("いいえ、本当です。", "Wrong word."), ("そうです。それは私のではありません。", "Contradictory.")], "いいえ、違います + true statement."),
            ("Ask 'Isn't that your umbrella?' (spoken polite):", "その傘はあなたのじゃありませんか。", "Sono kasa wa anata no ja arimasen ka.", "Isn't that umbrella yours?", "その傘はあなたのじゃありませんか。", [("その傘はあなたじゃありませんか。", "Drops の."), ("その傘はあなたのですか。", "Affirmative question."), ("その傘はあなたのじゃありません。", "Statement.")], "あなたの + じゃありませんか."),
            ("Say 'This dictionary is not Tanaka's either':", "この辞書も田中さんのではありません。", "Kono jisho mo Tanaka-san no dewa arimasen.", "This dictionary is not Tanaka's either.", "この辞書も田中さんのではありません。", [("この辞書はも田中さんのではありません。", "Illegal はも."), ("この辞書も田中さんではありません。", "Drops の."), ("この辞書も田中さんのです。", "Affirmative.")], "この辞書 + も + 田中さんのではありません."),
            ("Choose the sentence with ZERO errors:", "ケンさんは大学の先生じゃありません。", "Ken-san wa daigaku no sensei ja arimasen.", "Ken is not a university teacher.", "ケンさんは大学の先生じゃありません。", [("ケンさんは学生の大学じゃありません。", "Reversed."), ("ケンさんはも大学の先生じゃありません。", "Illegal はも."), ("ケンさん大学の先生じゃありません。", "Missing は.")], "Clean の and じゃありません."),
            ("Deny '本当ですか。':", "いいえ、本当じゃありません。", "Iie, hontou ja arimasen.", "No, it is not true.", "いいえ、本当じゃありません。", [("はい、本当じゃありません。", "Polarity clash."), ("いいえ、本当です。", "Polarity clash."), ("はい、間違いです。", "Polarity clash.")], "Align いいえ + じゃありません."),
        ],
        l3_syntax=(
            "Assemble Connected Batch 02 Turns",
            "Combine の, ここ/そこ/あそこ/どこ, も, and 違います/じゃありません cleanly.",
            "すみません。田中さんの車はどこですか。",
            "Sumimasen. Tanaka-san no kuruma wa doko desu ka.",
            "Excuse me. Where is Mr. Tanaka's car?",
        ),
        l3_wbs=[
            ("Build: 'Whose car is this?'", "これは誰の車ですか。", "Kore wa dare no kuruma desu ka.", "Whose car is this?", ["これ", "は", "誰", "の", "車", "です", "か"], ["どれ"], "誰 + の + 車."),
            ("Build: 'No, that is not mine.' (spoken)", "いいえ、私のじゃありません。", "Iie, watashi no ja arimasen.", "No, that is not mine.", ["いいえ", "私", "の", "じゃありません"], ["はい"], "Keep の before じゃありません."),
            ("Build: 'Where is the library?'", "すみません。図書館はどこですか。", "Sumimasen. Toshokan wa doko desu ka.", "Excuse me. Where is the library?", ["すみません", "図書館", "は", "どこ", "です", "か"], ["どれ"], "すみません + 図書館はどこですか."),
            ("Build: 'The classroom is not here.' (spoken)", "教室はここじゃありません。", "Kyoushitsu wa koko ja arimasen.", "The classroom is not here.", ["教室", "は", "ここ", "じゃありません"], ["これ"], "ここ + じゃありません."),
            ("Build: 'I am also a company employee.'", "私も会社員です。", "Watashi mo kaishain desu.", "I am also a company employee.", ["私", "も", "会社員", "です"], ["は"], "私 + も + 会社員 + です."),
            ("Build: 'Smith is not a bank employee either.'", "スミスさんも銀行員ではありません。", "Sumisu-san mo ginkouin dewa arimasen.", "Smith is not a bank employee either.", ["スミス", "さん", "も", "銀行員", "では", "ありません"], ["は"], "スミス + さん + も."),
            ("Build: 'My major is also Japanese.'", "私の専門も日本語です。", "Watashi no senmon mo nihongo desu.", "My major is also Japanese.", ["私", "の", "専門", "も", "日本語", "です"], ["は"], "私 + の + 専門 + も."),
            ("Build: 'No, that is wrong. It is true.'", "いいえ、違います。本当です。", "Iie, chigaimasu. Hontou desu.", "No, that is wrong. It is true.", ["いいえ", "違います", "本当", "です"], ["間違い"], "いいえ、違います + 本当です."),
            ("Build: 'This is not a mistake.' (spoken)", "これは間違いじゃありません。", "Kore wa machigai ja arimasen.", "This is not a mistake.", ["これ", "は", "間違い", "じゃありません"], ["です"], "間違い + じゃありません."),
            ("Build: 'That over there is the university.'", "あそこは大学です。", "Asoko wa daigaku desu.", "Over there is the university.", ["あそこ", "は", "大学", "です"], ["あれ"], "あそこ + は + 大学 + です."),
            ("Build: 'Is my friend's car there?'", "友達の車はそこですか。", "Tomodachi no kuruma wa soko desu ka.", "Is my friend's car there?", ["友達", "の", "車", "は", "そこ", "です", "か"], ["それ"], "友達 + の + 車 + は + そこ."),
            ("Build: 'This umbrella is also my friend's.'", "この傘も友達のです。", "Kono kasa mo tomodachi no desu.", "This umbrella is also my friend's.", ["この", "傘", "も", "友達", "の", "です"], ["は"], "この + 傘 + も + 友達 + の + です."),
            ("Build: 'That is not Tanaka's dictionary.' (spoken)", "それは田中さんの辞書じゃありません。", "Sore wa Tanaka-san no jisho ja arimasen.", "That is not Tanaka's dictionary.", ["それ", "は", "田中", "さん", "の", "辞書", "じゃありません"], ["です"], "田中さん + の + 辞書 + じゃありません."),
            ("Build: 'Thank you very much.'", "ありがとうございます。", "Arigatou gozaimasu.", "Thank you very much.", ["ありがとう", "ございます"], ["すみません"], "Polite thanks."),
        ],
        l4_syntax=(
            "Batch 02 Particle Cloze Gauntlet",
            "Discriminate cleanly among の, も, は, か, and spatial words.",
            "これも田中さんの車じゃありません。",
            "Kore mo Tanaka-san no kuruma ja arimasen.",
            "This is not Tanaka's car either.",
        ),
        l4_clozes=[
            ("Possessive connector:", "これは友達[___]車です。", "これは友達の車です。", "Kore wa tomodachi no kuruma desu.", "This is my friend's car.", "の", [("は", "Topic."), ("も", "Additive."), ("を", "Object.")], "Owner + の + noun."),
            ("Pronoun substitution:", "その傘は私[___]じゃありません。", "その傘は私のじゃありません。", "Sono kasa wa watashi no ja arimasen.", "That umbrella is not mine.", "の", [("は", "Wrong."), ("が", "Wrong."), ("も", "Wrong.")], "Keep の!"),
            ("Additive particle:", "私は会社員です。ケンさん[___]会社員です。", "私は会社員です。ケンさんも会社員です。", "Watashi wa kaishain desu. Ken-san mo kaishain desu.", "I am a company employee. Ken is too.", "も", [("は", "No 'also'."), ("の", "Possessive."), ("を", "Object.")], "Same predicate -> も."),
            ("Contrast particle:", "私は銀行員です。ユキさん[___]学生です。", "私は銀行員です。ユキさんは学生です。", "Watashi wa ginkouin desu. Yuki-san wa gakusei desu.", "I am a bank employee. Yuki is a student.", "は", [("も", "Different predicate!"), ("の", "Possessive."), ("か", "Question.")], "Different predicate -> は."),
            ("Parallel negative:", "田中さんは先生ではありません。スミスさん[___]先生ではありません。", "田中さんは先生ではありません。スミスさんも先生ではありません。", "Tanaka-san wa sensei dewa arimasen. Sumisu-san mo sensei dewa arimasen.", "Tanaka is not a teacher. Smith isn't either.", "も", [("は", "Drops 'either'."), ("の", "Wrong."), ("を", "Object.")], "Parallel negative -> も."),
            ("Spatial question word:", "図書館は[___]ですか。", "図書館はどこですか。", "Toshokan wa doko desu ka.", "Where is the library?", "どこ", [("どれ", "Which object."), ("どの", "Which [N]."), ("誰", "Who.")], "Where = どこ."),
            ("Spatial near speaker:", "教室は[___]です。", "教室はここです。", "Kyoushitsu wa koko desu.", "The classroom is here.", "ここ", [("これ", "Object."), ("そこ", "Near listener."), ("あそこ", "Far away.")], "Here = ここ."),
            ("Spatial far away:", "学校は[___]です。", "学校はあそこです。", "Gakkou wa asoko desu.", "The school is over there.", "あそこ", [("あれ", "Object."), ("ここ", "Here."), ("そこ", "Near listener.")], "Over there = あそこ."),
            ("Polite opener:", "[___]。大学はどこですか。", "すみません。大学はどこですか。", "Sumimasen. Daigaku wa doko desu ka.", "Excuse me. Where is the university?", "すみません", [("はじめまして", "First meeting."), ("はい", "Yes."), ("いいえ", "No.")], "Excuse me = すみません."),
            ("Polite correction:", "いいえ、[___]。", "いいえ、違います。", "Iie, chigaimasu.", "No, that is wrong.", "違います", [("本当", "Needs です."), ("間違い", "Needs です."), ("そう", "Incomplete.")], "いいえ、違います。"),
            ("Spoken negative copula:", "私は銀行員[___]。", "私は銀行員じゃありません。", "Watashi wa ginkouin ja arimasen.", "I am not a bank employee.", "じゃありません", [("です", "Affirmative."), ("ですか", "Question."), ("ですね", "Softener.")], "Spoken polite = じゃありません."),
            ("Truth question:", "[___]ですか。", "本当ですか。", "Hontou desu ka.", "Really?", "本当", [("間違い", "Mistake."), ("どこ", "Where."), ("誰", "Who.")], "本当ですか."),
            ("Error noun:", "それは[___]じゃありません。", "それは間違いじゃありません。", "Sore wa machigai ja arimasen.", "That is not a mistake.", "間違い", [("本当", "Truth."), ("専門", "Major."), ("車", "Car.")], "間違い = mistake."),
            ("Major noun:", "あなたの[___]は何ですか。", "あなたの専門は何ですか。", "Anata no senmon wa nan desu ka.", "What is your major?", "専門", [("図書館", "Library."), ("教室", "Classroom."), ("会社員", "Company employee.")], "専門 = major."),
        ],
        l5_syntax=(
            "Milestone Lab 2: 5 Real-World Dialogues",
            "Complete connected campus and workplace dialogues using only Nodes 01–09 grammar and vocabulary.",
            "すみません。これは誰の辞書ですか。私のです。",
            "Sumimasen. Kore wa dare no jisho desu ka. Watashi no desu.",
            "Excuse me. Whose dictionary is this? It is mine.",
        ),
        l5_pairs=[
            ("誰のですか", "dare no desu ka", "whose is it?"),
            ("どこですか", "doko desu ka", "where is it?"),
            ("私もです", "watashi mo desu", "me too"),
            ("いいえ、違います", "iie, chigaimasu", "no, that's wrong"),
        ],
        l5_items=[
            # Dialogue 1: Lost-and-found (2 turns)
            {"kind": "conv", "scenario": "Dialogue 1/5 — Lost and Found (Turn 1)", "partner": "ユキ", "partner_ja": "すみません。この傘はあなたのですか。", "partner_en": "Excuse me. Is this umbrella yours?", "prompt": "Deny politely and say it belongs to your friend:", "ja": "いいえ、違います。私のじゃありません。友達のです。", "rom": "Iie, chigaimasu. Watashi no ja arimasen. Tomodachi no desu.", "en": "No, that's wrong. It is not mine. It is my friend's.", "dists": [("いいえ、私じゃありません。", "Drops の."), ("はい、友達のです。", "Polarity clash."), ("誰の傘ですか。", "Avoids answering.")], "hint": "Use 違います + keep の on both."},
            {"kind": "conv", "scenario": "Dialogue 1/5 — Lost and Found (Turn 2)", "partner": "ユキ", "partner_ja": "ああ、そうですか。お友達は今どこですか。", "partner_en": "Oh, I see. Where is your friend?", "prompt": "Tell her your friend is over there in the library (simple copula):", "ja": "友達はあそこです。図書館です。", "rom": "Tomodachi wa asoko desu. Toshokan desu.", "en": "My friend is over there. At the library.", "dists": [("友達はあれです。", "Use あそこ for location."), ("図書館じゃありません。", "Denies library."), ("誰の図書館ですか。", "Nonsense.")], "hint": "Point with あそこです."},
            # Dialogue 2: Campus Tour (2 turns)
            {"kind": "conv", "scenario": "Dialogue 2/5 — Campus Tour (Turn 1)", "partner": "スミス", "partner_ja": "すみません。ここは教室ですか。", "partner_en": "Excuse me. Is this the classroom?", "prompt": "Correct him: this is not the classroom, it is the library:", "ja": "いいえ、ここは教室じゃありません。図書館です。", "rom": "Iie, koko wa kyoushitsu ja arimasen. Toshokan desu.", "en": "No, this is not the classroom. It is the library.", "dists": [("はい、図書館です。", "Polarity clash."), ("いいえ、これは教室じゃありません。", "Use ここ for places."), ("ここは大学です。", "Wrong facility.")], "hint": "ここ + 教室じゃありません + 図書館です."},
            {"kind": "conv", "scenario": "Dialogue 2/5 — Campus Tour (Turn 2)", "partner": "スミス", "partner_ja": "ああ、本当ですか。教室はどこですか。", "partner_en": "Oh, really? Where is the classroom?", "prompt": "Point far across the campus:", "ja": "あそこです。", "rom": "Asoko desu.", "en": "It is over there.", "dists": [("あれです。", "Use あそこ for locations."), ("ここではありません。", "Doesn't help."), ("どの教室ですか。", "Answers with a question.")], "hint": "どこ -> あそこです."},
            # Dialogue 3: Workplace intro (2 turns)
            {"kind": "conv", "scenario": "Dialogue 3/5 — Workplace Intro (Turn 1)", "partner": "田中", "partner_ja": "はじめまして。私は会社員です。ケンさんは？", "partner_en": "Nice to meet you. I am a company employee. And you, Ken?", "prompt": "Reply that you are also a company employee:", "ja": "はじめまして。私も会社員です。", "rom": "Hajimemashite. Watashi mo kaishain desu.", "en": "Nice to meet you. I am also a company employee.", "dists": [("私はも会社員です。", "Illegal はも."), ("私も銀行員です。", "Different job shouldn't use も."), ("私は会社員じゃありません。", "Negative.")], "hint": "も replaces は."},
            {"kind": "conv", "scenario": "Dialogue 3/5 — Workplace Intro (Turn 2)", "partner": "田中", "partner_ja": "ああ、そうですか。マリアさんも会社員ですか。", "partner_en": "Oh, I see. Is Maria a company employee too?", "prompt": "Clarify that Maria is not — she is a bank employee:", "ja": "いいえ、マリアさんは会社員じゃありません。銀行員です。", "rom": "Iie, Maria-san wa kaishain ja arimasen. Ginkouin desu.", "en": "No, Maria is not a company employee. She is a bank employee.", "dists": [("はい、マリアさんも銀行員です。", "Mismatch & wrong も."), ("いいえ、マリアさんも会社員です。", "Contradiction."), ("マリアさんはも銀行員です。", "Illegal はも.")], "hint": "Switch back to は when contrasting."},
            # Dialogue 4: Majors (2 turns)
            {"kind": "conv", "scenario": "Dialogue 4/5 — Talking About Majors (Turn 1)", "partner": "アンナ", "partner_ja": "あなたの専門は何ですか。", "partner_en": "What is your major?", "prompt": "State that your major is Japanese:", "ja": "私の専門は日本語です。", "rom": "Watashi no senmon wa nihongo desu.", "en": "My major is Japanese.", "dists": [("私は日本語です。", "Says 'I am Japanese language.'"), ("私の専門も日本語です。", "No prior sentence to echo."), ("誰の専門ですか。", "Answers with a question.")], "hint": "私の専門は日本語です."},
            {"kind": "conv", "scenario": "Dialogue 4/5 — Talking About Majors (Turn 2)", "partner": "アンナ", "partner_ja": "本当ですか。私の専門も日本語です！", "partner_en": "Really? My major is also Japanese!", "prompt": "Respond warmly using aizuchi and soft confirmation:", "ja": "ああ、そうですか。同じですね。", "rom": "Aa, sou desu ka. Onaji desu ne.", "en": "Oh, really? The same, isn't it!", "dists": [("いいえ、違います。", "Contradicts her."), ("これは間違いです。", "Rude & wrong."), ("あなたのじゃありません。", "Makes no sense.")], "hint": "Acknowledge happily with ああ、そうですか + ね."},
            # Dialogue 5: Car check (2 turns)
            {"kind": "conv", "scenario": "Dialogue 5/5 — Parking Lot Check (Turn 1)", "partner": "ケン", "partner_ja": "あれはスミスさんの車ですね。", "partner_en": "That over there is Smith's car, right?", "prompt": "Correct Ken politely — it is Mr. Tanaka's car:", "ja": "いいえ、違います。スミスさんのじゃありません。田中さんの車です。", "rom": "Iie, chigaimasu. Sumisu-san no ja arimasen. Tanaka-san no kuruma desu.", "en": "No, that's wrong. It is not Smith's. It is Tanaka's car.", "dists": [("はい、田中さんの車です。", "Polarity clash."), ("いいえ、スミスさんじゃありません。", "Drops の."), ("あれは誰の車ですか。", "Doesn't correct Ken.")], "hint": "違います + スミスさんのじゃありません + 田中さんの車です."},
            {"kind": "conv", "scenario": "Dialogue 5/5 — Parking Lot Check (Turn 2)", "partner": "ケン", "partner_ja": "ああ、間違いでした。すみません。", "partner_en": "Oh, my mistake. Excuse me.", "prompt": "Reassure him politely ('That's no mistake / it's all right'):", "ja": "いいえ、大丈夫です。", "rom": "Iie, daijoubu desu.", "en": "No, it is all right.", "dists": [("はい、間違いです。", "Harsh."), ("いいえ、車じゃありません。", "Off topic."), ("どなたですか。", "Off topic.")], "hint": "Polite reassurance."},
            # 3 Synthesis MC checks
            {"kind": "mc", "prompt": "Choose the sentence that correctly replaces は with も:", "ja": "私も銀行員です。", "rom": "Watashi mo ginkouin desu.", "en": "I am also a bank employee.", "correct": "私も銀行員です。", "dists": [("私はも銀行員です。", "Illegal はも."), ("私もは銀行員です。", "Illegal もは."), ("私は銀行員もです。", "Wrong position.")], "hint": "Never stack は and も."},
            {"kind": "mc", "prompt": "Choose the valid sentence asking for campus directions:", "ja": "すみません。図書館はどこですか。", "rom": "Sumimasen. Toshokan wa doko desu ka.", "en": "Excuse me. Where is the library?", "correct": "すみません。図書館はどこですか。", "dists": [("図書館はどれですか。", "どれ is for objects."), ("図書館は誰ですか。", "誰 is for people."), ("図書館はあそこです。", "Statement.")], "hint": "Locations use どこ."},
            {"kind": "mc", "prompt": "Identify the sentence that correctly retains の in negation:", "ja": "この辞書は私のじゃありません。", "rom": "Kono jisho wa watashi no ja arimasen.", "en": "This dictionary is not mine.", "correct": "この辞書は私のじゃありません。", "dists": [("この辞書は私じゃありません。", "Says 'This dictionary is not me.'"), ("この辞書は私のではです。", "Invalid ending."), ("これ辞書は私のじゃありません。", "これ cannot precede a noun.")], "hint": "Keep の before じゃありません."},
        ],
    )


def build_batch_02() -> Dict[str, Dict[str, Any]]:
    # Seed prior vocab/kanji from Batch 01 so telemetry cross-references cleanly
    from generate_batch_01_v3 import build_batch_01

    b1 = build_batch_01()
    prior_vocab: List[Dict[str, Any]] = []
    prior_kanji: List[Dict[str, Any]] = []
    for doc in b1.values():
        prior_vocab.extend(doc.get("core_vocabulary", []))
        prior_kanji.extend(doc.get("unlocked_kanji_variants", []))

    builders = [_node_06, _node_07, _node_08, _node_09, _node_10]
    result: Dict[str, Dict[str, Any]] = {}

    for fn in builders:
        doc = fn()
        annotate_node_telemetry(doc, prior_vocab, prior_kanji)
        filename = f"node_{doc['node_id'].replace('N5-NODE-', 'N5_')}.json"
        validate_node_payload(filename, doc)
        result[filename] = doc
        prior_vocab.extend(doc.get("core_vocabulary", []))
        prior_kanji.extend(doc.get("unlocked_kanji_variants", []))

    return result


if __name__ == "__main__":
    batch = build_batch_02()
    for fname, doc in batch.items():
        screens = sum(len(l["screens"]) for l in doc["lessons"])
        print(
            f"[OK] {fname} | {doc['node_id']} | lab={doc['is_conversation_milestone_lab']} "
            f"| vocab={len(doc['core_vocabulary'])} | kanji={len(doc['unlocked_kanji_variants'])} "
            f"| screens={screens}"
        )
    print(f"Batch 02 validated successfully ({len(batch)} nodes).")
