#!/usr/bin/env python3
"""
Generator for Platypus JLPT N5 Batch 03 (N5-NODE-11 through N5-NODE-15).
Schema: 3.0.0-hive

Nodes:
  N5-NODE-11: inanimate-existence-arimasu
  N5-NODE-12: animate-existence-imasu
  N5-NODE-13: spatial-positions-above-below-inside
  N5-NODE-14: adjacency-and-proximity
  N5-NODE-15: conversation-milestone-lab-03 (Milestone Lab: 0 new vocab/kanji)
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
    "ありません": "ありません",
    "いません": "いません",
    "います": "います",
    "あります": "あります",
    "いえ": "いえ",
    "えき": "えき",
    "みせ": "みせ",
    "にわ": "にわ",
    "はこ": "はこ",
    "かぎ": "かぎ",
    "いす": "いす",
    "つくえ": "つくえ",
    "へや": "へや",
    "となり": "となり",
})


def _node_11() -> Dict[str, Any]:
    nid = "N5-NODE-11"
    slug, title, is_lab = NODE_META[11]
    vocab = [
        make_vocab(vocab_id(11, 1), "あります", None, "arimasu", "there is / exists (inanimate)", "verb", "3 (nakadaka)"),
        make_vocab(vocab_id(11, 2), "つくえ", "机", "tsukue", "desk", "noun", "0 (heiban)"),
        make_vocab(vocab_id(11, 3), "いす", "椅子", "isu", "chair", "noun", "0 (heiban)"),
        make_vocab(vocab_id(11, 4), "へや", "部屋", "heya", "room", "noun", "2 (odaka)"),
        make_vocab(vocab_id(11, 5), "かぎ", "鍵", "kagi", "key", "noun", "2 (odaka)"),
    ]
    kanji = [
        kv_entry(
            "机", nid, 1, "kunyomi", "つくえ", "tsukue", "desk",
            [{"kanji": "机", "kana": "つくえ", "romaji": "tsukue", "english": "desk"}],
        ),
        kv_entry(
            "部", nid, 1, "special_jukujikun", "へ", "he", "part / room (in 部屋)",
            [{"kanji": "部屋", "kana": "へや", "romaji": "heya", "english": "room"}],
        ),
        kv_entry(
            "屋", nid, 1, "kunyomi", "や", "ya", "roof / room / shop",
            [{"kanji": "部屋", "kana": "へや", "romaji": "heya", "english": "room"}],
        ),
    ]

    return build_standard_node(
        node_id=nid,
        batch_number=3,
        slug=slug,
        title=title,
        display_order=11,
        is_lab=is_lab,
        prerequisites=prerequisites_for(11),
        pedagogical_focus="State the location and existence of inanimate objects using [Place] に [Inanimate N] が あります / ありません.",
        grammar_summary={
            "rule_id": "GR-N5-11",
            "name": "Inanimate Existence (〜があります / ありません)",
            "syntax_pattern": "[Place] に [Inanimate N] が あります / ありません",
            "explanation": "Use あります for non-living things (furniture, books, keys, buildings). Mark the static location with に and the existing thing with が. Negate with ありません (there is not).",
            "particle_mechanics": "Existence sentences pair location に + subject が (e.g., 部屋に机があります). In negative sentences, が often shifts to contrastive は (鍵はありません).",
        },
        core_vocabulary=vocab,
        unlocked_kanji_variants=kanji,
        lesson_titles=[
            "Inanimate Existence: あります",
            "Nothing There: ありません",
            "Assembling Existence Sentences",
            "に vs が vs は Cloze",
            "Room Inventory Mastery",
        ],
        l1_syntax=(
            "Pattern: [Place] に [Inanimate N] が あります",
            "Mark the location with に, the non-living object with が, and finish with あります.",
            "部屋に机があります。",
            "Heya ni tsukue ga arimasu.",
            "There is a desk in the room.",
        ),
        l1_pairs=[
            ("あります", "arimasu", "there is (inanimate)"),
            ("机", "tsukue", "desk"),
            ("椅子", "isu", "chair"),
            ("部屋", "heya", "room"),
            ("鍵", "kagi", "key"),
        ],
        l1_mcs=[
            ("Say 'There is a chair in the room':", "部屋に椅子があります。", "Heya ni isu ga arimasu.", "There is a chair in the room.", "部屋に椅子があります。", [("部屋で椅子があります。", "Static existence takes に, not で."), ("部屋に椅子をあります。", "あります takes が, never を."), ("部屋に机があります。", "机 means desk.")], "Place に + object が + あります."),
            ("Which particle marks the static location of あります?", "教室に机があります。", "Kyoushitsu ni tsukue ga arimasu.", "There is a desk in the classroom.", "に", [("で", "で marks action locations (Node 18)."), ("を", "Object marker."), ("へ", "Direction marker.")], "Existence takes に."),
            ("Which particle marks the existing thing before あります?", "ここに鍵があります。", "Koko ni kagi ga arimasu.", "There is a key here.", "が", [("を", "あります is intransitive; never use を."), ("に", "Marks the place."), ("へ", "Direction.")], "Object + が + あります."),
            ("What does 部屋 mean?", "私の部屋はここです。", "Watashi no heya wa koko desu.", "My room is here.", "room", [("desk", "机."), ("chair", "椅子."), ("key", "鍵.")], "部屋 (heya) = room."),
            ("What does 机 mean?", "あそこに机があります。", "Asoko ni tsukue ga arimasu.", "There is a desk over there.", "desk", [("chair", "椅子."), ("room", "部屋."), ("key", "鍵.")], "机 (tsukue) = desk."),
            ("What does 鍵 mean?", "ここに車の鍵があります。", "Koko ni kuruma no kagi ga arimasu.", "There is a car key here.", "key", [("umbrella", "傘."), ("watch", "時計."), ("dictionary", "辞書.")], "鍵 (kagi) = key."),
            ("Select the reading of 椅子:", "あそこに椅子があります。", "Asoko ni isu ga arimasu.", "There is a chair over there.", "いす", [("つくえ", "机."), ("かぎ", "鍵."), ("へや", "部屋.")], "椅子 = いす."),
            ("Ask 'What is in the room?'", "部屋に何がありますか。", "Heya ni nani ga arimasu ka.", "What is in the room?", "部屋に何がありますか。", [("部屋に誰がありますか。", "誰 is for people."), ("部屋にどこがありますか。", "どこ is for places."), ("部屋に何はありますか。", "Question words take が.")], "何 (nani) + が + ありますか."),
        ],
        l2_syntax=(
            "Pattern: [Place] に [N] はありません / 何もありません",
            "Negate あります with ありません. Use 何もありません to say 'there is nothing'.",
            "部屋に鍵はありません。",
            "Heya ni kagi wa arimasen.",
            "There is no key in the room.",
        ),
        l2_pairs=[
            ("鍵があります", "kagi ga arimasu", "there is a key"),
            ("鍵はありません", "kagi wa arimasen", "there is no key"),
            ("何もありません", "nani mo arimasen", "there is nothing"),
            ("部屋に椅子がありません", "heya ni isu ga arimasen", "there is no chair in the room"),
            ("車はここにありません", "kuruma wa koko ni arimasen", "the car is not here"),
        ],
        l2_mcs=[
            ("Say 'There is no desk in the room':", "部屋に机はありません。", "Heya ni tsukue wa arimasen.", "There is no desk in the room.", "部屋に机はありません。", [("部屋に机があります。", "Affirmative."), ("部屋に机ではない。", "Wrong copula."), ("部屋に机をありません。", "Wrong particle.")], "Replace あります with ありません."),
            ("Say 'There is nothing here':", "ここに何もありません。", "Koko ni nani mo arimasen.", "There is nothing here.", "ここに何もありません。", [("ここに何があります。", "Ungrammatical."), ("ここに何もあります。", "も + negative = nothing."), ("ここに誰もありません。", "誰 is for people.")], "何 + も + ありません = nothing."),
            ("Say 'There is no chair in the classroom':", "教室に椅子がありません。", "Kyoushitsu ni isu ga arimasen.", "There is no chair in the classroom.", "教室に椅子がありません。", [("教室に椅子があります。", "Affirmative."), ("教室に机がありません。", "Desk."), ("教室で椅子がありません。", "Use に.")], "教室に + 椅子が + ありません."),
            ("Say 'The key is not here':", "鍵はここにありません。", "Kagi wa koko ni arimasen.", "The key is not here.", "鍵はここにありません。", [("鍵はここにあります。", "Affirmative."), ("鍵はここではありません。", "Copula phrasing rather than existence verb."), ("鍵はここにをありません。", "Wrong particle.")], "Topic + は + place + にありません."),
            ("Say 'There is no umbrella in my room':", "私の部屋に傘はありません。", "Watashi no heya ni kasa wa arimasen.", "There is no umbrella in my room.", "私の部屋に傘はありません。", [("私の部屋に傘があります。", "Affirmative."), ("私の部屋に鍵はありません。", "Key."), ("私の部屋で傘はありません。", "Use に.")], "Place に + item は + ありません."),
            ("Choose the negative question 'Isn't there a dictionary in the library?'", "図書館に辞書はありませんか。", "Toshokan ni jisho wa arimasen ka.", "Isn't there a dictionary in the library?", "図書館に辞書はありませんか。", [("図書館に辞書はありますか。", "Affirmative question."), ("図書館に辞書はありません。", "Statement."), ("図書館に辞書があります。", "Affirmative.")], "End ありません with か."),
            ("Say 'There is no clock in the classroom':", "教室に時計がありません。", "Kyoushitsu ni tokei ga arimasen.", "There is no clock in the classroom.", "教室に時計がありません。", [("教室に時計があります。", "Affirmative."), ("教室に本がありません。", "Book."), ("教室で時計がありません。", "Use に.")], "時計 + がありません."),
            ("Reply 'No, there isn't' to 'ここにペンはありますか。':", "いいえ、ありません。", "Iie, arimasen.", "No, there isn't.", "いいえ、ありません。", [("いいえ、あります。", "Polarity clash."), ("はい、ありません。", "Polarity clash."), ("いいえ、違います。", "Less accurate for existence.")], "Align いいえ with ありません."),
            ("Say 'My car is not there (over there)':", "私の車はあそこにありません。", "Watashi no kuruma wa asoko ni arimasen.", "My car is not over there.", "私の車はあそこにありません。", [("私の車はあそこにあります。", "Affirmative."), ("私の車はここにありません。", "Here."), ("私の車はそこにありません。", "Near listener.")], "あそこに + ありません."),
            ("Pick the valid sentence using 何も:", "教室に何もありません。", "Kyoushitsu ni nani mo arimasen.", "There is nothing in the classroom.", "教室に何もありません。", [("教室に何もあります。", "Must be negative!"), ("教室に何もです。", "Ungrammatical."), ("教室に何がありませ。", "Typo.")], "Always pair 何も with negative ありません."),
            ("Translate: 'There are no books here either':", "ここにも本はありません。", "Koko ni mo hon wa arimasen.", "There are no books here either.", "ここにも本はありません。", [("ここもに本はありません。", "Wrong order: に + も."), ("ここにも本はあります。", "Affirmative."), ("ここに本もあります。", "Affirmative.")], "Place に + も."),
            ("Say 'There is no pen on the desk' (using ここに):", "ここにペンはありません。", "Koko ni pen wa arimasen.", "There is no pen here.", "ここにペンはありません。", [("ここにペンがあります。", "Affirmative."), ("ここでペンはありません。", "Use に."), ("ここに本はありません。", "Book.")], "ここに + ペンは + ありません."),
            ("What does 部屋に何もありません。 mean?", "部屋に何もありません。", "Heya ni nani mo arimasen.", "There is nothing in the room.", "There is nothing in the room.", [("Something is in the room.", "Affirmative."), ("What is in the room?", "Question."), ("No one is in the room.", "Use いません for people.")], "何もありません = nothing."),
        ],
        l3_syntax=(
            "Assemble: [Place] に [Inanimate N] が あります / ありません",
            "Place location + に first, then item + が (or は in negatives), then あります / ありません.",
            "部屋に椅子があります。",
            "Heya ni isu ga arimasu.",
            "There is a chair in the room.",
        ),
        l3_wbs=[
            ("Build: 'There is a desk in the room.'", "部屋に机があります。", "Heya ni tsukue ga arimasu.", "There is a desk in the room.", ["部屋", "に", "机", "が", "あります"], ["を", "で"], "部屋 + に + 机 + が + あります."),
            ("Build: 'There is a chair in the classroom.'", "教室に椅子があります。", "Kyoushitsu ni isu ga arimasu.", "There is a chair in the classroom.", ["教室", "に", "椅子", "が", "あります"], ["を"], "教室 + に + 椅子 + が + あります."),
            ("Build: 'There is a key here.'", "ここに鍵があります。", "Koko ni kagi ga arimasu.", "There is a key here.", ["ここ", "に", "鍵", "が", "あります"], ["これ"], "ここ + に + 鍵 + が + あります."),
            ("Build: 'There is a book over there.'", "あそこに本があります。", "Asoko ni hon ga arimasu.", "There is a book over there.", ["あそこ", "に", "本", "が", "あります"], ["あれ"], "あそこ + に + 本 + が + あります."),
            ("Build: 'There is a dictionary in the library.'", "図書館に辞書があります。", "Toshokan ni jisho ga arimasu.", "There is a dictionary in the library.", ["図書館", "に", "辞書", "が", "あります"], ["で"], "図書館 + に + 辞書 + が + あります."),
            ("Build: 'What is in the room?'", "部屋に何がありますか。", "Heya ni nani ga arimasu ka.", "What is in the room?", ["部屋", "に", "何", "が", "あります", "か"], ["は", "誰"], "何 + が + ありますか."),
            ("Build: 'Where is the key?'", "鍵はどこにありますか。", "Kagi wa doko ni arimasu ka.", "Where is the key?", ["鍵", "は", "どこ", "に", "あります", "か"], ["を"], "鍵 + は + どこ + に + ありますか."),
            ("Build: 'The car key is here.'", "車の鍵はここにあります。", "Kuruma no kagi wa koko ni arimasu.", "The car key is here.", ["車", "の", "鍵", "は", "ここ", "に", "あります"], ["が"], "車 + の + 鍵 + は + ここ + に + あります."),
            ("Build: 'There is no chair in the room.'", "部屋に椅子はありません。", "Heya ni isu wa arimasen.", "There is no chair in the room.", ["部屋", "に", "椅子", "は", "ありません"], ["あります"], "部屋 + に + 椅子 + は + ありません."),
            ("Build: 'There is nothing here.'", "ここに何もありません。", "Koko ni nani mo arimasen.", "There is nothing here.", ["ここ", "に", "何", "も", "ありません"], ["が"], "何 + も + ありません."),
            ("Build: 'There is no umbrella there.'", "そこに傘がありません。", "Soko ni kasa ga arimasen.", "There is no umbrella there.", ["そこ", "に", "傘", "が", "ありません"], ["あります"], "そこ + に + 傘 + が + ありません."),
            ("Build: 'Is there a clock in the classroom?'", "教室に時計がありますか。", "Kyoushitsu ni tokei ga arimasu ka.", "Is there a clock in the classroom?", ["教室", "に", "時計", "が", "あります", "か"], ["で"], "End with ありますか."),
            ("Build: 'There is a pen in my room.'", "私の部屋にペンがあります。", "Watashi no heya ni pen ga arimasu.", "There is a pen in my room.", ["私", "の", "部屋", "に", "ペン", "が", "あります"], ["を"], "私 + の + 部屋 + に + ペン + が + あります."),
            ("Build: 'There is also a desk there.'", "そこにも机があります。", "Soko ni mo tsukue ga arimasu.", "There is also a desk there.", ["そこ", "に", "も", "机", "が", "あります"], ["は"], "そこ + に + も."),
        ],
        l4_syntax=(
            "Cloze Focus: Location に & Subject が (Existence)",
            "Mark static location with に and existing inanimate item with が (or は in negative/topic sentences).",
            "教室に机があります。椅子もあります。",
            "Kyoushitsu ni tsukue ga arimasu. Isu mo arimasu.",
            "There is a desk in the classroom. There is also a chair.",
        ),
        l4_clozes=[
            ("Static location marker:", "部屋[___]机があります。", "部屋に机があります。", "Heya ni tsukue ga arimasu.", "There is a desk in the room.", "に", [("で", "Action site marker."), ("を", "Object marker."), ("へ", "Direction.")], "Existence takes に."),
            ("Existence subject marker:", "教室に椅子[___]あります。", "教室に椅子があります。", "Kyoushitsu ni isu ga arimasu.", "There is a chair in the classroom.", "が", [("を", "Never use を with あります."), ("に", "Location marker."), ("で", "Action site.")], "Use が before あります."),
            ("Inanimate existence verb:", "ここに鍵が[___]。", "ここに鍵があります。", "Koko ni kagi ga arimasu.", "There is a key here.", "あります", [("です", "Copula, not existence."), ("違います", "Means 'is wrong'."), ("も", "Particle.")], "Use あります for non-living things."),
            ("Negative existence verb:", "部屋に時計は[___]。", "部屋に時計はありません。", "Heya ni tokei wa arimasen.", "There is no clock in the room.", "ありません", [("あります", "Affirmative."), ("じゃありません", "For nouns, not あります."), ("ではありません", "For nouns.")], "Negate あります with ありません."),
            ("Nothing ('nani mo'):", "ここに何[___]ありません。", "ここに何もありません。", "Koko ni nani mo arimasen.", "There is nothing here.", "も", [("が", "Use も with negative."), ("は", "Wrong."), ("を", "Wrong.")], "何もありません = nothing."),
            ("Noun 'desk':", "教室に[___]があります。", "教室に机があります。", "Kyoushitsu ni tsukue ga arimasu.", "There is a desk in the classroom.", "机", [("部屋", "Room."), ("鍵", "Key."), ("椅子", "Chair.")], "机 (tsukue) = desk."),
            ("Noun 'chair':", "部屋に[___]がありません。", "部屋に椅子がありません。", "Heya ni isu ga arimasen.", "There is no chair in the room.", "椅子", [("机", "Desk."), ("鍵", "Key."), ("車", "Car.")], "椅子 (isu) = chair."),
            ("Noun 'room':", "私の[___]に本があります。", "私の部屋に本があります。", "Watashi no heya ni hon ga arimasu.", "There is a book in my room.", "部屋", [("机", "Desk."), ("鍵", "Key."), ("傘", "Umbrella.")], "部屋 (heya) = room."),
            ("Noun 'key':", "車の[___]はどこにありますか。", "車の鍵はどこにありますか。", "Kuruma no kagi wa doko ni arimasu ka.", "Where is the car key?", "鍵", [("椅子", "Chair."), ("机", "Desk."), ("部屋", "Room.")], "鍵 (kagi) = key."),
            ("Topic particle with where-question:", "辞書[___]どこにありますか。", "辞書はどこにありますか。", "Jisho wa doko ni arimasu ka.", "Where is the dictionary?", "は", [("を", "Wrong."), ("に", "Goes after どこ."), ("で", "Wrong.")], "Mark the known item with は."),
            ("Location particle after どこ:", "傘はどこ[___]ありますか。", "傘はどこにありますか。", "Kasa wa doko ni arimasu ka.", "Where is the umbrella?", "に", [("が", "Wrong."), ("を", "Wrong."), ("で", "Action location.")], "どこ + に + ありますか."),
            ("Additive location ('also here'):", "ここに[___]机があります。", "ここにも机があります。", "Koko ni mo tsukue ga arimasu.", "There is also a desk here.", "も", [("は", "No 'also'."), ("が", "Wrong."), ("を", "Wrong.")], "に + も = also in/at."),
            ("Question marker:", "図書館に本がありま[___]か。", "図書館に本がありますか。", "Toshokan ni hon ga arimasu ka.", "Are there books in the library?", "す", [("せ", "Missing ん."), ("し", "Past."), ("で", "Wrong.")], "ます + か."),
            ("Question word 'what':", "部屋に[___]がありますか。", "部屋に何がありますか。", "Heya ni nani ga arimasu ka.", "What is in the room?", "何", [("誰", "For people."), ("どこ", "For places."), ("どれ", "Which one.")], "Inanimate 'what' = 何."),
        ],
        l5_syntax=(
            "Existence Q&A Patterns",
            "Ask [Place] に何がありますか or [Item] はどこにありますか to locate belongings and furniture.",
            "鍵はどこにありますか。部屋にあります。",
            "Kagi wa doko ni arimasu ka. Heya ni arimasu.",
            "Where is the key? It is in the room.",
        ),
        l5_pairs=[
            ("あります", "arimasu", "there is (inanimate)"),
            ("何もありません", "nani mo arimasen", "there is nothing"),
            ("部屋に机があります", "heya ni tsukue ga arimasu", "there is a desk in the room"),
            ("どこにありますか", "doko ni arimasu ka", "where is it located?"),
        ],
        l5_items=[
            {"kind": "conv", "scenario": "Looking for a key", "partner": "田中", "partner_ja": "すみません。車の鍵はどこにありますか。", "partner_en": "Excuse me. Where is the car key?", "prompt": "Say it is in your room:", "ja": "私の部屋にあります。", "rom": "Watashi no heya ni arimasu.", "en": "It is in my room.", "dists": [("私の部屋であります。", "Use に for existence."), ("私の部屋はありません。", "Nonsense."), ("何もありません。", "Doesn't answer location.")], "hint": "[Place] に + あります."},
            {"kind": "conv", "scenario": "Checking a classroom", "partner": "ユキ", "partner_ja": "教室に何がありますか。", "partner_en": "What is in the classroom?", "prompt": "Tell her there is a desk and a chair:", "ja": "机と椅子があります。", "rom": "Tsukue to isu ga arimasu.", "en": "There is a desk and a chair.", "dists": [("机をあります。", "Use が."), ("机と椅子です。", "Doesn't use existence verb."), ("何もありません。", "Wrong meaning.")], "hint": "Use が + あります."},
            {"kind": "conv", "scenario": "Empty storage room", "partner": "ケン", "partner_ja": "部屋に椅子がありますか。", "partner_en": "Is there a chair in the room?", "prompt": "Say there is nothing in the room:", "ja": "いいえ、何もありません。", "rom": "Iie, nani mo arimasen.", "en": "No, there is nothing.", "dists": [("はい、何もありません。", "Polarity clash."), ("いいえ、何があります。", "Ungrammatical."), ("いいえ、机があります。", "Wrong meaning.")], "hint": "いいえ + 何もありません."},
            {"kind": "conv", "scenario": "Library search", "partner": "スミス", "partner_ja": "ここに辞書はありますか。", "partner_en": "Is there a dictionary here?", "prompt": "Tell him there isn't one here; it's over there:", "ja": "いいえ、ここにはありません。あそこにあります。", "rom": "Iie, koko ni wa arimasen. Asoko ni arimasu.", "en": "No, there isn't one here. It is over there.", "dists": [("いいえ、ここにあります。", "Polarity clash."), ("はい、あそこにあります。", "Polarity clash."), ("いいえ、どこにあります。", "Question word.")], "hint": "Negate ここ, affirm あそこ."},
            {"kind": "mc", "prompt": "Which sentence uses the correct existence particles?", "ja": "部屋に机があります。", "rom": "Heya ni tsukue ga arimasu.", "en": "There is a desk in the room.", "correct": "部屋に机があります。", "dists": [("部屋で机があります。", "Action marker で."), ("部屋に机をあります。", "Object marker を."), ("部屋へ机があります。", "Direction marker へ.")], "hint": "[Place] に [Thing] が あります."},
            {"kind": "mc", "prompt": "Pick the reading of 部屋:", "ja": "私の部屋です。", "rom": "Watashi no heya desu.", "en": "It is my room.", "correct": "へや", "dists": [("ぶや", "Special reading is へや."), ("つくえ", "机."), ("いす", "椅子.")], "hint": "Special reading: へや."},
            {"kind": "mc", "prompt": "Pick the reading of 机:", "ja": "机があります。", "rom": "Tsukue ga arimasu.", "en": "There is a desk.", "correct": "つくえ", "dists": [("いす", "椅子."), ("かぎ", "鍵."), ("へや", "部屋.")], "hint": "机 = つくえ."},
            {"kind": "mc", "prompt": "What does 何もありません mean?", "ja": "ここに何もありません。", "rom": "Koko ni nani mo arimasen.", "en": "There is nothing here.", "correct": "There is nothing", "dists": [("What is there?", "何がありますか."), ("There is everything", "Wrong."), ("No one is here", "Animate uses いません.")], "hint": "何 + も + negative."},
            {"kind": "mc", "prompt": "Which item uses あります?", "ja": "鍵があります。", "rom": "Kagi ga arimasu.", "en": "There is a key.", "correct": "鍵 (key)", "dists": [("Students (people)", "Animate uses います (Node 12)."), ("Dogs", "Animate."), ("Cats", "Animate.")], "hint": "Inanimate things take あります."},
            {"kind": "mc", "prompt": "Choose the right negative of あります:", "ja": "椅子はありません。", "rom": "Isu wa arimasen.", "en": "There is no chair.", "correct": "ありません", "dists": [("じゃありません", "Noun copula negative."), ("ではありません", "Noun copula negative."), ("ちがいます", "Means 'is wrong'.")], "hint": "Verb ます -> ません."},
            {"kind": "mc", "prompt": "How do you ask 'Where is my umbrella?' using あります?", "ja": "私の傘はどこにありますか。", "rom": "Watashi no kasa wa doko ni arimasu ka.", "en": "Where is my umbrella?", "correct": "私の傘はどこにありますか。", "dists": [("私の傘はどこでありまか。", "Wrong particle & typo."), ("私の傘はどこにですか。", "Extra に."), ("私の傘はどれにありますか。", "どれ instead of どこ.")], "hint": "どこ + に + ありますか."},
            {"kind": "mc", "prompt": "Select the sentence meaning 'There is also a chair here':", "ja": "ここにも椅子があります。", "rom": "Koko ni mo isu ga arimasu.", "en": "There is also a chair here.", "correct": "ここにも椅子があります。", "dists": [("ここもに椅子があります。", "Wrong order."), ("ここにも机があります。", "Desk."), ("ここに椅子もあります。", "Emphasizes 'a chair too' rather than 'here too'.")], "hint": "Place + に + も."},
            {"kind": "mc", "prompt": "Identify the kanji for 'key':", "ja": "ここに鍵があります。", "rom": "Koko ni kagi ga arimasu.", "en": "There is a key here.", "correct": "鍵", "dists": [("机", "Desk."), ("傘", "Umbrella."), ("時計", "Clock.")], "hint": "かぎ = 鍵."},
        ],
    )


def _node_12() -> Dict[str, Any]:
    nid = "N5-NODE-12"
    slug, title, is_lab = NODE_META[12]
    vocab = [
        make_vocab(vocab_id(12, 1), "います", None, "imasu", "there is / exists (animate)", "verb", "2 (odaka)"),
        make_vocab(vocab_id(12, 2), "いぬ", "犬", "inu", "dog", "noun", "2 (odaka)"),
        make_vocab(vocab_id(12, 3), "ねこ", "猫", "neko", "cat", "noun", "1 (atamadaka)"),
        make_vocab(vocab_id(12, 4), "おとこ", "男", "otoko", "man / male", "noun", "3 (odaka)"),
        make_vocab(vocab_id(12, 5), "おんな", "女", "onna", "woman / female", "noun", "3 (odaka)"),
        make_vocab(vocab_id(12, 6), "こども", "子供", "kodomo", "child / children", "noun", "0 (heiban)"),
    ]
    kanji = [
        kv_entry(
            "犬", nid, 1, "kunyomi", "いぬ", "inu", "dog",
            [{"kanji": "犬", "kana": "いぬ", "romaji": "inu", "english": "dog"}],
        ),
        kv_entry(
            "猫", nid, 1, "kunyomi", "ねこ", "neko", "cat",
            [{"kanji": "猫", "kana": "ねこ", "romaji": "neko", "english": "cat"}],
        ),
        kv_entry(
            "男", nid, 1, "kunyomi", "おとこ", "otoko", "man / male",
            [{"kanji": "男の子", "kana": "おとこのこ", "romaji": "otoko no ko", "english": "boy"}],
        ),
        kv_entry(
            "女", nid, 1, "kunyomi", "おんな", "onna", "woman / female",
            [{"kanji": "女の子", "kana": "おんなのこ", "romaji": "onna no ko", "english": "girl"}],
        ),
        kv_entry(
            "子", nid, 1, "kunyomi", "こ", "ko", "child",
            [{"kanji": "子供", "kana": "こども", "romaji": "kodomo", "english": "child"}],
        ),
    ]

    return build_standard_node(
        node_id=nid,
        batch_number=3,
        slug=slug,
        title=title,
        display_order=12,
        is_lab=is_lab,
        prerequisites=prerequisites_for(12),
        pedagogical_focus="Distinguish animate existence (〜がいます / いません for people and animals) from inanimate existence (〜があります / ありません).",
        grammar_summary={
            "rule_id": "GR-N5-12",
            "name": "Animate Existence (〜がいます / いません)",
            "syntax_pattern": "[Place] に [Animate N] が います / いません",
            "explanation": "Use います / いません for people and animals (living beings that move under their own power). Continue using あります / ありません for objects, furniture, and places.",
            "particle_mechanics": "Just like あります, います takes location に + subject が (e.g., 部屋に猫がいます). Ask 'who is there?' with 誰がいますか, and say 'no one' with 誰もいません.",
        },
        core_vocabulary=vocab,
        unlocked_kanji_variants=kanji,
        lesson_titles=[
            "Animate Existence: います",
            "No One There: いません & います vs あります",
            "Assembling Living-Being Sentences",
            "います vs あります Cloze",
            "Pets & People Mastery",
        ],
        l1_syntax=(
            "Pattern: [Place] に [Person / Animal] が います",
            "Use います for people and animals, keeping the exact same [Place] に [Subject] が order.",
            "部屋に猫がいます。",
            "Heya ni neko ga imasu.",
            "There is a cat in the room.",
        ),
        l1_pairs=[
            ("います", "imasu", "there is (animate)"),
            ("犬", "inu", "dog"),
            ("猫", "neko", "cat"),
            ("男", "otoko", "man"),
            ("女", "onna", "woman"),
            ("子供", "kodomo", "child"),
        ],
        l1_mcs=[
            ("Say 'There is a dog here':", "ここに犬がいます。", "Koko ni inu ga imasu.", "There is a dog here.", "ここに犬がいます。", [("ここに犬があります。", "Dogs are animate — use います!"), ("ここに猫がいます。", "Cat, not dog."), ("ここに犬をいます。", "Use が, never を.")], "Animals take います."),
            ("Say 'There is a child in the classroom':", "教室に子供がいます。", "Kyoushitsu ni kodomo ga imasu.", "There is a child in the classroom.", "教室に子供がいます。", [("教室に子供があります。", "People take います!"), ("教室で子供がいます。", "Static location takes に."), ("教室に子供です。", "Unnatural.")], "People take います."),
            ("Which verb fits 'a book' (本)?", "机に本があります。", "Tsukue ni hon ga arimasu.", "There is a book on the desk.", "あります", [("います", "Only for living beings."), ("ちがいます", "Means 'is wrong'."), ("じゃありません", "Negative copula.")], "Inanimate = あります; animate = います."),
            ("What does 男の子 mean?", "あそこに男の子がいます。", "Asoko ni otoko no ko ga imasu.", "There is a boy over there.", "boy", [("girl", "女の子."), ("man", "男の人."), ("dog", "犬.")], "男 (male) + の + 子 (child) = boy."),
            ("What does 女の子 mean?", "図書館に女の子がいます。", "Toshokan ni onna no ko ga imasu.", "There is a girl in the library.", "girl", [("boy", "男の子."), ("woman", "女の人."), ("cat", "猫.")], "女 (female) + の + 子 (child) = girl."),
            ("Ask 'Who is in the room?'", "部屋に誰がいますか。", "Heya ni dare ga imasu ka.", "Who is in the room?", "部屋に誰がいますか。", [("部屋に誰がありますか。", "People take います!"), ("部屋に何がいますか。", "People take 誰, not 何."), ("部屋に誰はいますか。", "Question words take が.")], "誰 + が + いますか."),
            ("Select the reading of 猫:", "あそこに猫がいます。", "Asoko ni neko ga imasu.", "There is a cat over there.", "ねこ", [("いぬ", "犬."), ("こども", "子供."), ("おとこ", "男.")], "猫 = ねこ."),
        ],
        l2_syntax=(
            "Pattern: [Place] に [Animate N] はいません / 誰もいません",
            "Negate います with いません. Say 'no one is there' with 誰もいません.",
            "教室に誰もいません。",
            "Kyoushitsu ni dare mo imasen.",
            "There is no one in the classroom.",
        ),
        l2_pairs=[
            ("犬がいます", "inu ga imasu", "there is a dog"),
            ("犬はいません", "inu wa imasen", "there is no dog"),
            ("誰もいません", "dare mo imasen", "there is no one"),
            ("男の人", "otoko no hito", "man"),
            ("女の人", "onna no hito", "woman"),
        ],
        l2_mcs=[
            ("Say 'There is no one in the room':", "部屋に誰もいません。", "Heya ni dare mo imasen.", "There is no one in the room.", "部屋に誰もいません。", [("部屋に何もありません。", "Means 'nothing' (inanimate)."), ("部屋に誰もいます。", "Must be negative!"), ("部屋に誰もありません。", "People take いません.")], "誰 + も + いません = no one."),
            ("Say 'Mr. Tanaka is not here':", "田中さんはここにいません。", "Tanaka-san wa koko ni imasen.", "Tanaka is not here.", "田中さんはここにいません。", [("田中さんはここにありません。", "People take いません!"), ("田中さんはここにいます。", "Affirmative."), ("田中さんはここではありません。", "Less natural than いません.")], "Use いません for people."),
            ("Say 'There is no cat over there':", "あそこに猫はいません。", "Asoko ni neko wa imasen.", "There is no cat over there.", "あそこに猫はいません。", [("あそこに猫はありません。", "Animals take いません!"), ("あそこに犬はいません。", "Dog."), ("あそこに猫はいます。", "Affirmative.")], "猫 + は + いません."),
            ("Say 'There are no children in the library':", "図書館に子供はいません。", "Toshokan ni kodomo wa imasen.", "There are no children in the library.", "図書館に子供はいません。", [("図書館に子供はありません。", "Use いません."), ("図書館に子供がいます。", "Affirmative."), ("図書館で子供はいません。", "Use に.")], "子供 + は + いません."),
            ("Choose the correct inanimate vs animate contrast:", "犬はいません。でも、机はあります。", "Inu wa imasen. Demo, tsukue wa arimasu.", "There is no dog, but there is a desk.", "犬はいません。机はあります。", [("犬はありません。机はいます。", "Both verbs swapped!"), ("犬はいません。机はいません。", "Desk must use あります."), ("犬はありません。机はあります。", "Dog must use いません.")], "Dog -> いません; desk -> あります."),
            ("Reply 'No, he isn't' to 'ここに先生はいますか。':", "いいえ、いません。", "Iie, imasen.", "No, he/she isn't.", "いいえ、いません。", [("いいえ、ありません。", "Wrong verb."), ("はい、いません。", "Polarity clash."), ("いいえ、います。", "Polarity clash.")], "Echo いません."),
            ("Say 'There is no dog here either':", "ここにも犬はいません。", "Koko ni mo inu wa imasen.", "There is no dog here either.", "ここにも犬はいません。", [("ここもに犬はいません。", "Wrong order."), ("ここにも犬はありません。", "Use いません."), ("ここにも犬はいます。", "Affirmative.")], "に + も + いません."),
            ("Pick the valid negative question:", "教室に学生はいませんか。", "Kyoushitsu ni gakusei wa imasen ka.", "Aren't there any students in the classroom?", "教室に学生はいませんか。", [("教室に学生はありませんか。", "Use いません."), ("教室に学生はいますか。", "Affirmative question."), ("教室に学生はいません。", "Statement.")], "いません + か."),
            ("Say 'No woman is in the room':", "部屋に女の人はいません。", "Heya ni onna no hito wa imasen.", "There is no woman in the room.", "部屋に女の人はいません。", [("部屋に男の人はいません。", "Man."), ("部屋に女の人はありません。", "Use いません."), ("部屋に女の人はいます。", "Affirmative.")], "女の人 + は + いません."),
            ("Say 'No boy is here':", "ここに男の子はいません。", "Koko ni otoko no ko wa imasen.", "There is no boy here.", "ここに男の子はいません。", [("ここに女の子はいません。", "Girl."), ("ここに男の子はありません。", "Use いません."), ("ここに男の子はいます。", "Affirmative.")], "男の子 + は + いません."),
            ("Pick the grammatical sentence:", "図書館に誰もいません。", "Toshokan ni dare mo imasen.", "There is no one in the library.", "図書館に誰もいません。", [("図書館に誰もいます。", "Must be negative."), ("図書館に何もいません。", "Use 誰 for people."), ("図書館で誰もいません。", "Use に.")], "誰 + も + いません."),
            ("Translate: 'Smith is not in the classroom':", "スミスさんは教室にいません。", "Sumisu-san wa kyoushitsu ni imasen.", "Smith is not in the classroom.", "スミスさんは教室にいません。", [("スミスさんは教室にありません。", "Use いません."), ("スミスさんは教室にいます。", "Affirmative."), ("スミスさんは図書館にいません。", "Library.")], "教室に + いません."),
            ("Which phrase correctly contrasts 'nobody' vs 'nothing'?", "誰もいません / 何もありません", "dare mo imasen / nani mo arimasen", "no one / nothing", "誰もいません / 何もありません", [("何もいません / 誰もありません", "Both swapped!"), ("誰もいます / 何もありません", "First is affirmative!"), ("誰もあります / 何もいません", "Wrong verbs.")], "誰+いません = no one; 何+ありません = nothing."),
        ],
        l3_syntax=(
            "Assemble: [Place] に [Person/Animal] が います / いません",
            "Always choose います/いません for living beings.",
            "教室に先生がいます。",
            "Kyoushitsu ni sensei ga imasu.",
            "There is a teacher in the classroom.",
        ),
        l3_wbs=[
            ("Build: 'There is a cat in the room.'", "部屋に猫がいます。", "Heya ni neko ga imasu.", "There is a cat in the room.", ["部屋", "に", "猫", "が", "います"], ["あります"], "部屋 + に + 猫 + が + います."),
            ("Build: 'There is a dog here.'", "ここに犬がいます。", "Koko ni inu ga imasu.", "There is a dog here.", ["ここ", "に", "犬", "が", "います"], ["あります"], "ここ + に + 犬 + が + います."),
            ("Build: 'There is a child over there.'", "あそこに子供がいます。", "Asoko ni kodomo ga imasu.", "There is a child over there.", ["あそこ", "に", "子供", "が", "います"], ["あります"], "あそこ + に + 子供 + が + います."),
            ("Build: 'There is a boy in the classroom.'", "教室に男の子がいます。", "Kyoushitsu ni otoko no ko ga imasu.", "There is a boy in the classroom.", ["教室", "に", "男", "の", "子", "が", "います"], ["女"], "男 + の + 子."),
            ("Build: 'There is a girl in the library.'", "図書館に女の子がいます。", "Toshokan ni onna no ko ga imasu.", "There is a girl in the library.", ["図書館", "に", "女", "の", "子", "が", "います"], ["男"], "女 + の + 子."),
            ("Build: 'Who is in the room?'", "部屋に誰がいますか。", "Heya ni dare ga imasu ka.", "Who is in the room?", ["部屋", "に", "誰", "が", "います", "か"], ["何", "あります"], "誰 + が + いますか."),
            ("Build: 'Where is Mr. Tanaka?'", "田中さんはどこにいますか。", "Tanaka-san wa doko ni imasu ka.", "Where is Mr. Tanaka?", ["田中", "さん", "は", "どこ", "に", "います", "か"], ["あります"], "田中 + さん + は + どこ + に + いますか."),
            ("Build: 'There is no one in the classroom.'", "教室に誰もいません。", "Kyoushitsu ni dare mo imasen.", "There is no one in the classroom.", ["教室", "に", "誰", "も", "いません"], ["何", "ありません"], "誰 + も + いません."),
            ("Build: 'My friend is not here.'", "友達はここにいません。", "Tomodachi wa koko ni imasen.", "My friend is not here.", ["友達", "は", "ここ", "に", "いません"], ["ありません"], "友達 + は + ここ + に + いません."),
            ("Build: 'There is a man over there.'", "あそこに男の人がいます。", "Asoko ni otoko no hito ga imasu.", "There is a man over there.", ["あそこ", "に", "男", "の", "人", "が", "います"], ["女"], "男 + の + 人."),
            ("Build: 'There is a woman here.'", "ここに女の人がいます。", "Koko ni onna no hito ga imasu.", "There is a woman here.", ["ここ", "に", "女", "の", "人", "が", "います"], ["男"], "女 + の + 人."),
            ("Build: 'There is no cat in my room.'", "私の部屋に猫はいません。", "Watashi no heya ni neko wa imasen.", "There is no cat in my room.", ["私", "の", "部屋", "に", "猫", "は", "いません"], ["犬", "あります"], "私 + の + 部屋 + に + 猫 + は + いません."),
            ("Build: 'The teacher is in the library.'", "先生は図書館にいます。", "Sensei wa toshokan ni imasu.", "The teacher is in the library.", ["先生", "は", "図書館", "に", "います"], ["あります"], "先生 + は + 図書館 + に + います."),
            ("Build: 'Is there a dog there?'", "そこに犬がいますか。", "Soko ni inu ga imasu ka.", "Is there a dog there?", ["そこ", "に", "犬", "が", "います", "か"], ["あります"], "そこ + に + 犬 + が + います + か."),
        ],
        l4_syntax=(
            "Cloze Focus: います/いません vs あります/ありません",
            "Choose います for living beings (people & animals) and あります for non-living things.",
            "部屋に猫がいます。机もあります。",
            "Heya ni neko ga imasu. Tsukue mo arimasu.",
            "There is a cat in the room. There is also a desk.",
        ),
        l4_clozes=[
            ("Dog (animate):", "ここに犬が[___]。", "ここに犬がいます。", "Koko ni inu ga imasu.", "There is a dog here.", "います", [("あります", "For inanimate things."), ("です", "Copula."), ("いません", "Negative.")], "Animals take います."),
            ("Desk (inanimate):", "部屋に机が[___]。", "部屋に机があります。", "Heya ni tsukue ga arimasu.", "There is a desk in the room.", "あります", [("います", "For living beings."), ("いません", "Animate negative."), ("です", "Copula.")], "Furniture takes あります."),
            ("No one ('dare mo'):", "教室に[___]もいません。", "教室に誰もいません。", "Kyoushitsu ni dare mo imasen.", "There is no one in the classroom.", "誰", [("何", "For inanimate."), ("どこ", "Where."), ("どれ", "Which.")], "誰もいません = no one."),
            ("Negative animate verb:", "田中さんはここに[___]。", "田中さんはここにいません。", "Tanaka-san wa koko ni imasen.", "Tanaka is not here.", "いません", [("ありません", "For inanimate."), ("います", "Affirmative."), ("じゃありません", "Noun copula.")], "Negate います with いません."),
            ("Nothing ('nani mo'):", "机に何も[___]。", "机に何もありません。", "Tsukue ni nani mo arimasen.", "There is nothing on the desk.", "ありません", [("いません", "For people/animals."), ("あります", "Affirmative."), ("です", "Copula.")], "何もありません = nothing."),
            ("Kanji 'dog':", "あそこに[___]がいます。", "あそこに犬がいます。", "Asoko ni inu ga imasu.", "There is a dog over there.", "犬", [("猫", "Cat."), ("机", "Desk."), ("鍵", "Key.")], "犬 (inu) = dog."),
            ("Kanji 'cat':", "部屋に[___]がいます。", "部屋に猫がいます。", "Heya ni neko ga imasu.", "There is a cat in the room.", "猫", [("犬", "Dog."), ("子", "Child."), ("男", "Man.")], "猫 (neko) = cat."),
            ("Kanji 'boy':", "そこに[___]の子がいます。", "そこに男の子がいます。", "Soko ni otoko no ko ga imasu.", "There is a boy there.", "男", [("女", "Female."), ("犬", "Dog."), ("猫", "Cat.")], "男の子 = boy."),
            ("Kanji 'girl':", "教室に[___]の子がいます。", "教室に女の子がいます。", "Kyoushitsu ni onna no ko ga imasu.", "There is a girl in the classroom.", "女", [("男", "Male."), ("犬", "Dog."), ("猫", "Cat.")], "女の子 = girl."),
            ("Noun 'child':", "図書館に[___]がいます。", "図書館に子供がいます。", "Toshokan ni kodomo ga imasu.", "There is a child in the library.", "子供", [("机", "Desk."), ("椅子", "Chair."), ("鍵", "Key.")], "子供 (kodomo) = child."),
            ("Location particle:", "図書館[___]先生がいます。", "図書館に先生がいます。", "Toshokan ni sensei ga imasu.", "There is a teacher in the library.", "に", [("で", "Action site."), ("を", "Object."), ("へ", "Direction.")], "Existence takes に."),
            ("Subject particle:", "教室に猫[___]います。", "教室に猫がいます。", "Kyoushitsu ni neko ga imasu.", "There is a cat in the classroom.", "が", [("を", "Never use を."), ("に", "Location."), ("で", "Action site.")], "Use が before います."),
            ("Asking 'who':", "ここに[___]がいますか。", "ここに誰がいますか。", "Koko ni dare ga imasu ka.", "Who is here?", "誰", [("何", "Inanimate."), ("どこ", "Place."), ("どれ", "Which object.")], "Who = 誰."),
            ("Connector inside 男の子:", "男[___]子がいます。", "男の子がいます。", "Otoko no ko ga imasu.", "There is a boy.", "の", [("は", "Topic."), ("が", "Subject."), ("を", "Object.")], "男 + の + 子."),
        ],
        l5_syntax=(
            "Animate vs Inanimate Discrimination",
            "Switch seamlessly between います/いません (people, dogs, cats) and あります/ありません (furniture, keys, books).",
            "部屋に猫がいます。鍵もあります。",
            "Heya ni neko ga imasu. Kagi mo arimasu.",
            "There is a cat in the room. There is also a key.",
        ),
        l5_pairs=[
            ("います", "imasu", "there is (animate)"),
            ("誰もいません", "dare mo imasen", "no one is there"),
            ("男の子", "otoko no ko", "boy"),
            ("女の子", "onna no ko", "girl"),
        ],
        l5_items=[
            {"kind": "conv", "scenario": "Looking for a pet", "partner": "ユキ", "partner_ja": "猫はどこにいますか。", "partner_en": "Where is the cat?", "prompt": "Say it is in your room:", "ja": "私の部屋にいます。", "rom": "Watashi no heya ni imasu.", "en": "It is in my room.", "dists": [("私の部屋にあります。", "Cats are animate -> います."), ("私の部屋でいます。", "Use に."), ("何もありません。", "Wrong meaning.")], "hint": "Animate -> に + います."},
            {"kind": "conv", "scenario": "Checking the classroom", "partner": "スミス", "partner_ja": "教室に誰がいますか。", "partner_en": "Who is in the classroom?", "prompt": "Say no one is there:", "ja": "誰もいません。", "rom": "Dare mo imasen.", "en": "There is no one.", "dists": [("何もありません。", "Means 'nothing'."), ("誰もいます。", "Must be negative."), ("誰もありません。", "People take いません.")], "hint": "誰 + も + いません."},
            {"kind": "conv", "scenario": "Looking for Tanaka", "partner": "ケン", "partner_ja": "すみません。田中先生はここにいますか。", "partner_en": "Excuse me. Is Professor Tanaka here?", "prompt": "Say he isn't here; he's in the library:", "ja": "いいえ、ここにはいません。図書館にいます。", "rom": "Iie, koko ni wa imasen. Toshokan ni imasu.", "en": "No, he is not here. He is in the library.", "dists": [("いいえ、ここにはありません。", "Wrong verb."), ("はい、図書館にいます。", "Polarity clash."), ("いいえ、ここにいます。", "Polarity clash.")], "hint": "Use いません and います."},
            {"kind": "conv", "scenario": "Spotting people", "partner": "マリア", "partner_ja": "あそこに誰がいますか。", "partner_en": "Who is over there?", "prompt": "Tell her there is a boy and a dog:", "ja": "男の子と犬がいます。", "rom": "Otoko no ko to inu ga imasu.", "en": "There is a boy and a dog.", "dists": [("男の子と犬があります。", "Both are animate!"), ("女の子と猫がいます。", "Wrong pair."), ("何もありません。", "Wrong.")], "hint": "男の子 + と + 犬 + がいます."},
            {"kind": "mc", "prompt": "Which sentence uses the RIGHT existence verb?", "ja": "教室に子供がいます。", "rom": "Kyoushitsu ni kodomo ga imasu.", "en": "There is a child in the classroom.", "correct": "教室に子供がいます。", "dists": [("教室に子供があります。", "Animate needs います."), ("教室に椅子がいます。", "Inanimate needs あります."), ("教室に机がいます。", "Inanimate needs あります.")], "hint": "Living = います; non-living = あります."},
            {"kind": "mc", "prompt": "Select the reading of 犬:", "ja": "犬がいます。", "rom": "Inu ga imasu.", "en": "There is a dog.", "correct": "いぬ", "dists": [("ねこ", "猫."), ("おとこ", "男."), ("おんな", "女.")], "hint": "いぬ = 犬."},
            {"kind": "mc", "prompt": "Select the reading of 子供:", "ja": "子供がいます。", "rom": "Kodomo ga imasu.", "en": "There is a child.", "correct": "こども", "dists": [("おとこ", "男."), ("おんな", "女."), ("いぬ", "犬.")], "hint": "こども = 子供."},
            {"kind": "mc", "prompt": "What does 図書館に誰もいません。 mean?", "ja": "図書館に誰もいません。", "rom": "Toshokan ni dare mo imasen.", "en": "There is no one in the library.", "correct": "There is no one in the library.", "dists": [("There is nothing in the library.", "何もありません."), ("Who is in the library?", "Question."), ("Someone is in the library.", "Affirmative.")], "hint": "誰もいません = no one."},
            {"kind": "mc", "prompt": "Pick the correct phrase for 'a woman':", "ja": "女の人", "rom": "onna no hito", "en": "woman", "correct": "女の人", "dists": [("男の人", "Man."), ("女の子", "Girl."), ("男の子", "Boy.")], "hint": "女 + の + 人."},
            {"kind": "mc", "prompt": "Pick the sentence with a verb error:", "ja": "鍵があります。", "rom": "Kagi ga arimasu.", "en": "There is a key.", "correct": "猫があります。", "dists": [("猫がいます。", "Correct."), ("本があります。", "Correct."), ("先生がいます。", "Correct.")], "hint": "Cats are living beings!"},
            {"kind": "mc", "prompt": "Which particle follows 誰 in 'ここに誰[___]いますか。'?", "ja": "ここに誰がいますか。", "rom": "Koko ni dare ga imasu ka.", "en": "Who is here?", "correct": "が", "dists": [("は", "Forbidden after 誰."), ("を", "Wrong."), ("に", "Location.")], "hint": "Question word 誰 takes が."},
            {"kind": "mc", "prompt": "Choose the right negative for 'there is no dog':", "ja": "犬はいません。", "rom": "Inu wa imasen.", "en": "There is no dog.", "correct": "いません", "dists": [("ありません", "Inanimate."), ("じゃありません", "Noun copula."), ("ではありません", "Noun copula.")], "hint": "います -> いません."},
            {"kind": "mc", "prompt": "How do you say 'There is a cat AND a desk in the room'?", "ja": "部屋に猫がいます。机もあります。", "rom": "Heya ni neko ga imasu. Tsukue mo arimasu.", "en": "There is a cat in the room. There is also a desk.", "correct": "部屋に猫がいます。机もあります。", "dists": [("部屋に猫と机がいます。", "Can't use います for 机 cleanly."), ("部屋に猫と机があります。", "Can't use あります for 猫."), ("部屋に猫があります。", "Wrong verb.")], "hint": "Split into います for 猫 and あります for 机!"},
        ],
    )


def _node_13() -> Dict[str, Any]:
    nid = "N5-NODE-13"
    slug, title, is_lab = NODE_META[13]
    vocab = [
        make_vocab(vocab_id(13, 1), "うえ", "上", "ue", "on / above / top", "noun", "0 (heiban)"),
        make_vocab(vocab_id(13, 2), "した", "下", "shita", "under / below / bottom", "noun", "0 (heiban)"),
        make_vocab(vocab_id(13, 3), "なか", "中", "naka", "inside / in", "noun", "1 (atamadaka)"),
        make_vocab(vocab_id(13, 4), "まえ", "前", "mae", "in front of / front", "noun", "1 (atamadaka)"),
        make_vocab(vocab_id(13, 5), "うしろ", "後ろ", "ushiro", "behind / back", "noun", "0 (heiban)"),
    ]
    kanji = [
        kv_entry(
            "上", nid, 1, "kunyomi_spatial", "うえ", "ue", "on / above / top",
            [{"kanji": "上", "kana": "うえ", "romaji": "ue", "english": "top / above"}],
            [{"variant_id": "KANJI-N5-029-V2", "reading_type": "onyomi", "reading_kana": "じょう", "hint": "Skillful (上手, Node 49)"}],
        ),
        kv_entry(
            "下", nid, 1, "kunyomi_spatial", "した", "shita", "under / below / bottom",
            [{"kanji": "下", "kana": "した", "romaji": "shita", "english": "bottom / under"}],
        ),
        kv_entry(
            "中", nid, 2, "kunyomi_spatial", "なか", "naka", "inside (spatial noun)",
            [{"kanji": "中", "kana": "なか", "romaji": "naka", "english": "inside"}],
        ),
        kv_entry(
            "前", nid, 1, "kunyomi_spatial", "まえ", "mae", "in front / before",
            [{"kanji": "前", "kana": "まえ", "romaji": "mae", "english": "front"}],
            [{"variant_id": "KANJI-N5-031-V2", "reading_type": "onyomi", "reading_kana": "ぜん", "hint": "AM / before noon (午前, Node 28)"}],
        ),
        kv_entry(
            "後", nid, 1, "kunyomi_spatial", "うし.ろ", "ushi.ro", "behind / back",
            [{"kanji": "後ろ", "kana": "うしろ", "romaji": "ushiro", "english": "behind"}],
            [{"variant_id": "KANJI-N5-032-V2", "reading_type": "onyomi", "reading_kana": "ご", "hint": "PM / afternoon (午後, Node 28)"}],
        ),
    ]

    return build_standard_node(
        node_id=nid,
        batch_number=3,
        slug=slug,
        title=title,
        display_order=13,
        is_lab=is_lab,
        prerequisites=prerequisites_for(13),
        pedagogical_focus="Anchor locations precisely using [Reference] の [上/下/中/前/後ろ] に [N] が [あります/います].",
        grammar_summary={
            "rule_id": "GR-N5-13",
            "name": "Core Spatial Positions (上・下・中・前・後ろ)",
            "syntax_pattern": "[Ref] の [上/下/中/前/後ろ] に [N] が [あります/います]",
            "explanation": "Position nouns (上 above/on, 下 under, 中 inside, 前 in front, 後ろ behind) act like nouns linked to a reference object with の: 机の上 (the top of the desk → on the desk).",
            "particle_mechanics": "Combine [Ref] + の + [Position] as a single location phrase before に (e.g., 椅子の上に猫がいます). Keep います for living beings and あります for objects.",
        },
        core_vocabulary=vocab,
        unlocked_kanji_variants=kanji,
        lesson_titles=[
            "Spatial Nouns: 上・下・中・前・後ろ",
            "Not There: Spatial Negatives",
            "Assembling Spatial Anchor Sentences",
            "の + Position + に Cloze",
            "Describing Room Layouts",
        ],
        l1_syntax=(
            "Pattern: [Ref] の [Position] に [N] が [あります/います]",
            "Link the reference object to the position word with の, then mark the whole location with に.",
            "机の上に本があります。鍵もあります。",
            "Tsukue no ue ni hon ga arimasu. Kagi mo arimasu.",
            "There is a book on the desk. There is also a key.",
        ),
        l1_pairs=[
            ("上", "ue", "on / above"),
            ("下", "shita", "under / below"),
            ("中", "naka", "inside"),
            ("前", "mae", "in front of"),
            ("後ろ", "ushiro", "behind"),
        ],
        l1_mcs=[
            ("Say 'There is a book on the desk':", "机の上に本があります。", "Tsukue no ue ni hon ga arimasu.", "There is a book on the desk.", "机の上に本があります。", [("机の下に本があります。", "下 = under."), ("机の中に本があります。", "中 = inside."), ("机上に本があります。", "Missing の.")], "上 (ue) = on/above."),
            ("Say 'There is a cat under the chair':", "椅子の下に猫がいます。", "Isu no shita ni neko ga imasu.", "There is a cat under the chair.", "椅子の下に猫がいます。", [("椅子の下に猫があります。", "Use います for cats."), ("椅子の上に猫がいます。", "On top."), ("椅子の後ろに猫がいます。", "Behind.")], "下 (shita) = under; cat = います."),
            ("Say 'The key is inside the room':", "鍵は部屋の中にあります。", "Kagi wa heya no naka ni arimasu.", "The key is inside the room.", "鍵は部屋の中にあります。", [("鍵は部屋の前にあります。", "In front."), ("鍵は部屋の下にあります。", "Under."), ("鍵は部屋の上にいます。", "Wrong position & verb.")], "中 (naka) = inside."),
            ("Say 'There is a dog in front of the library':", "図書館の前に犬がいます。", "Toshokan no mae ni inu ga imasu.", "There is a dog in front of the library.", "図書館の前に犬がいます。", [("図書館の後ろに犬がいます。", "Behind."), ("図書館の前に犬があります。", "Dogs take います."), ("図書館の中に犬がいます。", "Inside.")], "前 (mae) = in front of."),
            ("Say 'There is a boy behind the car':", "車の後ろに男の子がいます。", "Kuruma no ushiro ni otoko no ko ga imasu.", "There is a boy behind the car.", "車の後ろに男の子がいます。", [("車の前に男の子がいます。", "In front."), ("車の下に男の子がいます。", "Under."), ("車の後ろに男の子があります。", "Use います.")], "後ろ (ushiro) = behind."),
            ("Select the reading of 後ろ:", "椅子の後ろに傘があります。", "Isu no ushiro ni kasa ga arimasu.", "There is an umbrella behind the chair.", "うしろ", [("まえ", "前."), ("うえ", "上."), ("した", "下.")], "後 (うし) + ろ."),
            ("Select the reading of 中 (spatial 'inside'):", "部屋の中に机があります。", "Heya no naka ni tsukue ga arimasu.", "There is a desk inside the room.", "なか", [("まえ", "前."), ("うえ", "上."), ("うしろ", "後ろ.")], "Spatial 中 = なか."),
            ("Which particle connects 机 and 上?", "机の上にペンがあります。", "Tsukue no ue ni pen ga arimasu.", "There is a pen on the desk.", "の", [("に", "Goes after 上."), ("が", "Goes after ペン."), ("は", "Wrong.")], "Reference + の + Position."),
        ],
        l2_syntax=(
            "Pattern: [Ref] の [Position] に [N] はありません / いません",
            "Negate spatial statements accurately using ありません (objects) or いません (people/animals).",
            "机の下に猫はいません。",
            "Tsukue no shita ni neko wa imasen.",
            "There is no cat under the desk.",
        ),
        l2_pairs=[
            ("机の上にあります", "tsukue no ue ni arimasu", "it is on the desk"),
            ("机の上にありません", "tsukue no ue ni arimasen", "it is not on the desk"),
            ("椅子の下にいます", "isu no shita ni imasu", "it is under the chair"),
            ("椅子の下にいません", "isu no shita ni imasen", "it is not under the chair"),
            ("部屋の中にありません", "heya no naka ni arimasen", "it is not inside the room"),
        ],
        l2_mcs=[
            ("Say 'The key is not on the desk':", "鍵は机の上にありません。", "Kagi wa tsukue no ue ni arimasen.", "The key is not on the desk.", "鍵は机の上にありません。", [("鍵は机の上にあります。", "Affirmative."), ("鍵は机の下にありません。", "Under."), ("鍵は机の上にいません。", "Key is inanimate.")], "上 + にありません."),
            ("Say 'There is no dog behind the car':", "車の後ろに犬はいません。", "Kuruma no ushiro ni inu wa imasen.", "There is no dog behind the car.", "車の後ろに犬はいません。", [("車の後ろに犬はありません。", "Use いません."), ("車の前に犬はいません。", "In front."), ("車の後ろに犬はいます。", "Affirmative.")], "後ろに + 犬はいません."),
            ("Say 'There is no dictionary inside the room':", "部屋の中に辞書はありません。", "Heya no naka ni jisho wa arimasen.", "There is no dictionary inside the room.", "部屋の中に辞書はありません。", [("部屋の中に辞書はあります。", "Affirmative."), ("部屋の上に辞書はありません。", "On top."), ("部屋の中に辞書はいません。", "Inanimate.")], "中に + 辞書はありません."),
            ("Say 'There is no child in front of the school':", "学校の前に子供はいません。", "Gakkou no mae ni kodomo wa imasen.", "There is no child in front of the school.", "学校の前に子供はいません。", [("学校の前に子供はありません。", "Use いません."), ("学校の後ろに子供はいません。", "Behind."), ("学校の前に子供はいます。", "Affirmative.")], "前に + 子供はいません."),
            ("Say 'The umbrella is not under the chair':", "傘は椅子の下にありません。", "Kasa wa isu no shita ni arimasen.", "The umbrella is not under the chair.", "傘は椅子の下にありません。", [("傘は椅子の上にあります。", "Affirmative & on top."), ("傘は椅子の下にいません。", "Inanimate."), ("傘は椅子の後ろにありません。", "Behind.")], "下に + ありません."),
            ("Correct someone asking 'ペンは机の上にありますか。' (it's under the desk):", "いいえ、机の上にありません。下にあります。", "Iie, tsukue no ue ni arimasen. Shita ni arimasu.", "No, it is not on the desk. It is under it.", "いいえ、机の上にありません。下にあります。", [("はい、下にあります。", "Polarity clash."), ("いいえ、机の下にありません。", "Denies the true spot."), ("いいえ、上にあります。", "Polarity clash.")], "Deny 上, affirm 下."),
            ("Correct someone asking '猫は部屋の中にいますか。' (it's behind the chair):", "いいえ、中にいません。椅子の後ろにいます。", "Iie, naka ni imasen. Isu no ushiro ni imasu.", "No, it is not inside. It is behind the chair.", "いいえ、中にいません。椅子の後ろにいます。", [("いいえ、中にありません。", "Wrong verb."), ("はい、後ろにいます。", "Polarity clash."), ("いいえ、後ろにいません。", "Denies the true spot.")], "Use いません/います."),
            ("Say 'There is no clock behind the desk':", "机の後ろに時計はありません。", "Tsukue no ushiro ni tokei wa arimasen.", "There is no clock behind the desk.", "机の後ろに時計はありません。", [("机の前に時計はありません。", "In front."), ("机の後ろに時計はあります。", "Affirmative."), ("机の後ろに時計はいません。", "Inanimate.")], "後ろに + ありません."),
            ("Say 'There is no student in front of the library':", "図書館の前に学生はいません。", "Toshokan no mae ni gakusei wa imasen.", "There is no student in front of the library.", "図書館の前に学生はいません。", [("図書館の前に学生はありません。", "Use いません."), ("図書館の後ろに学生はいません。", "Behind."), ("図書館の前に学生はいます。", "Affirmative.")], "前に + いません."),
            ("Say 'The watch is not inside the car':", "時計は車の中にありません。", "Tokei wa kuruma no naka ni arimasen.", "The watch is not inside the car.", "時計は車の中にありません。", [("時計は車の中にあります。", "Affirmative."), ("時計は車の下にありません。", "Under."), ("時計は車の上にありません。", "On top.")], "車の中に + ありません."),
            ("Choose the negative question 'Isn't the key on the desk?'", "鍵は机の上にありませんか。", "Kagi wa tsukue no ue ni arimasen ka.", "Isn't the key on the desk?", "鍵は机の上にありませんか。", [("鍵は机の上にありますか。", "Affirmative question."), ("鍵は机の上にありません。", "Statement."), ("鍵は机の下にありませんか。", "Under.")], "End ありません with か."),
            ("Say 'There is nothing under the desk':", "机の下に何もありません。", "Tsukue no shita ni nani mo arimasen.", "There is nothing under the desk.", "机の下に何もありません。", [("机の下に何もいます。", "Wrong verb & polarity."), ("机の下に誰もいません。", "No one."), ("机の上に何もありません。", "On top.")], "下に + 何もありません."),
            ("Say 'There is no one behind the classroom':", "教室の後ろに誰もいません。", "Kyoushitsu no ushiro ni dare mo imasen.", "There is no one behind the classroom.", "教室の後ろに誰もいません。", [("教室の後ろに何もありません。", "Nothing."), ("教室の前に誰もいません。", "In front."), ("教室の後ろに誰もありません。", "Wrong verb.")], "後ろに + 誰もいません."),
        ],
        l3_syntax=(
            "Assemble: [Ref] の [上/下/中/前/後ろ] に [N] が [あります/います]",
            "Keep [Ref] + の + [Position] together right before に.",
            "部屋の中に椅子があります。椅子の下に猫がいます。",
            "Heya no naka ni isu ga arimasu. Isu no shita ni neko ga imasu.",
            "There is a chair inside the room. There is a cat under the chair.",
        ),
        l3_wbs=[
            ("Build: 'There is a book on the desk.'", "机の上に本があります。", "Tsukue no ue ni hon ga arimasu.", "There is a book on the desk.", ["机", "の", "上", "に", "本", "が", "あります"], ["下"], "机 + の + 上 + に."),
            ("Build: 'There is a cat under the chair.'", "椅子の下に猫がいます。", "Isu no shita ni neko ga imasu.", "There is a cat under the chair.", ["椅子", "の", "下", "に", "猫", "が", "います"], ["あります"], "椅子 + の + 下 + に."),
            ("Build: 'The key is inside the room.'", "鍵は部屋の中にあります。", "Kagi wa heya no naka ni arimasu.", "The key is inside the room.", ["鍵", "は", "部屋", "の", "中", "に", "あります"], ["外"], "部屋 + の + 中 + に."),
            ("Build: 'There is a dog in front of the library.'", "図書館の前に犬がいます。", "Toshokan no mae ni inu ga imasu.", "There is a dog in front of the library.", ["図書館", "の", "前", "に", "犬", "が", "います"], ["後ろ"], "図書館 + の + 前 + に."),
            ("Build: 'There is a boy behind the car.'", "車の後ろに男の子がいます。", "Kuruma no ushiro ni otoko no ko ga imasu.", "There is a boy behind the car.", ["車", "の", "後ろ", "に", "男", "の", "子", "が", "います"], ["前"], "車 + の + 後ろ + に."),
            ("Build: 'There is a pen on the desk.'", "机の上にペンがあります。", "Tsukue no ue ni pen ga arimasu.", "There is a pen on the desk.", ["机", "の", "上", "に", "ペン", "が", "あります"], ["下"], "机 + の + 上 + に."),
            ("Build: 'There is an umbrella behind the chair.'", "椅子の後ろに傘があります。", "Isu no ushiro ni kasa ga arimasu.", "There is an umbrella behind the chair.", ["椅子", "の", "後ろ", "に", "傘", "が", "あります"], ["前"], "椅子 + の + 後ろ + に."),
            ("Build: 'There is a dictionary inside the classroom.'", "教室の中に辞書があります。", "Kyoushitsu no naka ni jisho ga arimasu.", "There is a dictionary inside the classroom.", ["教室", "の", "中", "に", "辞書", "が", "あります"], ["上"], "教室 + の + 中 + に."),
            ("Build: 'There is a teacher in front of the school.'", "学校の前に先生がいます。", "Gakkou no mae ni sensei ga imasu.", "There is a teacher in front of the school.", ["学校", "の", "前", "に", "先生", "が", "います"], ["あります"], "学校 + の + 前 + に."),
            ("Build: 'The watch is under the desk.'", "時計は机の下にあります。", "Tokei wa tsukue no shita ni arimasu.", "The watch is under the desk.", ["時計", "は", "机", "の", "下", "に", "あります"], ["上"], "時計 + は + 机 + の + 下 + に."),
            ("Build: 'The key is not on the desk.'", "鍵は机の上にありません。", "Kagi wa tsukue no ue ni arimasen.", "The key is not on the desk.", ["鍵", "は", "机", "の", "上", "に", "ありません"], ["あります"], "上 + に + ありません."),
            ("Build: 'There is no cat under the chair.'", "椅子の下に猫はいません。", "Isu no shita ni neko wa imasen.", "There is no cat under the chair.", ["椅子", "の", "下", "に", "猫", "は", "いません"], ["ありません"], "下 + に + 猫 + は + いません."),
            ("Build: 'There is nothing inside the car.'", "車の中に何もありません。", "Kuruma no naka ni nani mo arimasen.", "There is nothing inside the car.", ["車", "の", "中", "に", "何", "も", "ありません"], ["誰"], "中 + に + 何 + も + ありません."),
            ("Build: 'Is there a dog behind the school?'", "学校の後ろに犬がいますか。", "Gakkou no ushiro ni inu ga imasu ka.", "Is there a dog behind the school?", ["学校", "の", "後ろ", "に", "犬", "が", "います", "か"], ["前"], "後ろ + に + 犬 + が + います + か."),
        ],
        l4_syntax=(
            "Cloze Focus: Spatial Nouns & の / に",
            "Anchor locations cleanly using の between reference and position, then に.",
            "部屋の中に犬がいます。",
            "Heya no naka ni inu ga imasu.",
            "There is a dog inside the room.",
        ),
        l4_clozes=[
            ("Genitive link:", "机[___]上に本があります。", "机の上に本があります。", "Tsukue no ue ni hon ga arimasu.", "There is a book on the desk.", "の", [("に", "Goes after 上."), ("は", "Wrong."), ("を", "Wrong.")], "Reference + の + position."),
            ("On / above:", "椅子の[___]に猫がいます。", "椅子の上に猫がいます。", "Isu no ue ni neko ga imasu.", "There is a cat on the chair.", "上", [("下", "Under."), ("中", "Inside."), ("前", "Front.")], "上 = on/above."),
            ("Under / below:", "机の[___]に傘があります。", "机の下に傘があります。", "Tsukue no shita ni kasa ga arimasu.", "There is an umbrella under the desk.", "下", [("上", "On."), ("中", "Inside."), ("後ろ", "Behind.")], "下 = under."),
            ("Inside:", "部屋の[___]に鍵があります。", "部屋の中に鍵があります。", "Heya no naka ni kagi ga arimasu.", "There is a key inside the room.", "中", [("上", "Above."), ("下", "Below."), ("前", "In front.")], "中 = inside."),
            ("In front of:", "図書館の[___]に車があります。", "図書館の前に車があります。", "Toshokan no mae ni kuruma ga arimasu.", "There is a car in front of the library.", "前", [("後ろ", "Behind."), ("中", "Inside."), ("下", "Under.")], "前 = in front of."),
            ("Behind:", "車の[___]に犬がいます。", "車の後ろに犬がいます。", "Kuruma no ushiro ni inu ga imasu.", "There is a dog behind the car.", "後ろ", [("前", "In front."), ("上", "On top."), ("中", "Inside.")], "後ろ = behind."),
            ("Location particle after 上:", "机の上[___]ペンがあります。", "机の上にペンがあります。", "Tsukue no ue ni pen ga arimasu.", "There is a pen on the desk.", "に", [("で", "Action site."), ("の", "Already used."), ("を", "Object.")], "Position + に."),
            ("Animate verb:", "学校の後ろに子供が[___]。", "学校の後ろに子供がいます。", "Gakkou no ushiro ni kodomo ga imasu.", "There is a child behind the school.", "います", [("あります", "Inanimate."), ("です", "Copula."), ("いません", "Negative.")], "Children take います."),
            ("Inanimate verb:", "部屋の中に辞書が[___]。", "部屋の中に辞書があります。", "Heya no naka ni jisho ga arimasu.", "There is a dictionary inside the room.", "あります", [("います", "Animate."), ("です", "Copula."), ("ありません", "Negative.")], "Books/dictionaries take あります."),
            ("Negative animate:", "図書館の前に学生は[___]。", "図書館の前に学生はいません。", "Toshokan no mae ni gakusei wa imasen.", "There are no students in front of the library.", "いません", [("ありません", "Inanimate."), ("います", "Affirmative."), ("じゃありません", "Noun copula.")], "People take いません."),
            ("Negative inanimate:", "車の中に時計は[___]。", "車の中に時計はありません。", "Kuruma no naka ni tokei wa arimasen.", "There is no watch inside the car.", "ありません", [("いません", "Animate."), ("あります", "Affirmative."), ("ではありません", "Noun copula.")], "Objects take ありません."),
            ("Topic particle:", "本[___]机の上にあります。", "本は机の上にあります。", "Hon wa tsukue no ue ni arimasu.", "The book is on the desk.", "は", [("が", "Use は for known topic."), ("を", "Wrong."), ("に", "Wrong.")], "Known item + は."),
            ("Nothing under desk:", "机の下に何[___]ありません。", "机の下に何もありません。", "Tsukue no shita ni nani mo arimasen.", "There is nothing under the desk.", "も", [("が", "Use も with negative."), ("は", "Wrong."), ("を", "Wrong.")], "何もありません."),
            ("Question marker:", "部屋の中に猫がいます[___]。", "部屋の中に猫がいますか。", "Heya no naka ni neko ga imasu ka.", "Is there a cat inside the room?", "か", [("ね", "Softener."), ("に", "Wrong."), ("の", "Wrong.")], "Questions end in か."),
        ],
        l5_syntax=(
            "Spatial Anchoring Exchange",
            "Answer どこにありますか / いますか with exact [Ref] の [上/下/中/前/後ろ] に coordinates.",
            "鍵はどこにありますか。机の上にあります。",
            "Kagi wa doko ni arimasu ka. Tsukue no ue ni arimasu.",
            "Where is the key? It is on the desk.",
        ),
        l5_pairs=[
            ("机の上", "tsukue no ue", "on the desk"),
            ("椅子の下", "isu no shita", "under the chair"),
            ("部屋の中", "heya no naka", "inside the room"),
            ("車の後ろ", "kuruma no ushiro", "behind the car"),
        ],
        l5_items=[
            {"kind": "conv", "scenario": "Finding a lost key", "partner": "ユキ", "partner_ja": "すみません。鍵はどこにありますか。", "partner_en": "Excuse me. Where is the key?", "prompt": "Say it is on the desk:", "ja": "机の上にあります。", "rom": "Tsukue no ue ni arimasu.", "en": "It is on the desk.", "dists": [("机の下にあります。", "Under."), ("机の中にいます。", "Wrong position & verb."), ("机上にあります。", "Missing の.")], "hint": "机 + の + 上 + にあります."},
            {"kind": "conv", "scenario": "Searching for the cat", "partner": "ケン", "partner_ja": "猫はどこにいますか。", "partner_en": "Where is the cat?", "prompt": "Tell him it is under the chair:", "ja": "椅子の下にいます。", "rom": "Isu no shita ni imasu.", "en": "It is under the chair.", "dists": [("椅子の下にあります。", "Cats take います."), ("椅子の上にいます。", "On top."), ("椅子の前にいます。", "In front.")], "hint": "椅子 + の + 下 + にいます."},
            {"kind": "conv", "scenario": "Checking in front of the library", "partner": "田中", "partner_ja": "図書館の前にスミスさんはいますか。", "partner_en": "Is Mr. Smith in front of the library?", "prompt": "Say no, he is behind the library:", "ja": "いいえ、前にいません。図書館の後ろにいます。", "rom": "Iie, mae ni imasen. Toshokan no ushiro ni imasu.", "en": "No, he is not in front. He is behind the library.", "dists": [("いいえ、前にありません。", "Wrong verb."), ("はい、後ろにいます。", "Polarity clash."), ("いいえ、後ろにいません。", "Denies true spot.")], "hint": "Negate 前, affirm 後ろ."},
            {"kind": "conv", "scenario": "Checking inside the car", "partner": "マリア", "partner_ja": "車の中に傘はありますか。", "partner_en": "Is there an umbrella inside the car?", "prompt": "Confirm yes, it is inside:", "ja": "はい、車の中にあります。", "rom": "Hai, kuruma no naka ni arimasu.", "en": "Yes, it is inside the car.", "dists": [("はい、車の中にいます。", "Umbrella is inanimate."), ("いいえ、あります。", "Polarity clash."), ("はい、車の下にあります。", "Under.")], "hint": "車 + の + 中 + にあります."},
            {"kind": "mc", "prompt": "Select the reading of 前:", "ja": "学校の前にいます。", "rom": "Gakkou no mae ni imasu.", "en": "He/she is in front of the school.", "correct": "まえ", "dists": [("うしろ", "後ろ."), ("うえ", "上."), ("した", "下.")], "hint": "前 = まえ."},
            {"kind": "mc", "prompt": "Select the reading of 後ろ:", "ja": "車の後ろにあります。", "rom": "Kuruma no ushiro ni arimasu.", "en": "It is behind the car.", "correct": "うしろ", "dists": [("まえ", "前."), ("なか", "中."), ("うえ", "上.")], "hint": "後ろ = うしろ."},
            {"kind": "mc", "prompt": "Which sentence has the right particle order?", "ja": "部屋の中に机があります。", "rom": "Heya no naka ni tsukue ga arimasu.", "en": "There is a desk inside the room.", "correct": "部屋の中に机があります。", "dists": [("部屋にの中机があります。", "Scrambled."), ("部屋の中机にがあります。", "Scrambled."), ("部屋での中机があります。", "Wrong particle で.")], "hint": "[Ref] + の + [Position] + に."},
            {"kind": "mc", "prompt": "What does 机の下に何もありません。 mean?", "ja": "机の下に何もありません。", "rom": "Tsukue no shita ni nani mo arimasen.", "en": "There is nothing under the desk.", "correct": "There is nothing under the desk.", "dists": [("There is something on the desk.", "Wrong position & polarity."), ("No one is under the desk.", "Nobody is 誰もいません."), ("There is a pen under the desk.", "No pen mentioned.")], "hint": "下 = under; 何もありません = nothing."},
            {"kind": "mc", "prompt": "Select the spatial kanji for 'inside':", "ja": "部屋の中です。", "rom": "Heya no naka desu.", "en": "It is inside the room.", "correct": "中", "dists": [("上", "Above."), ("下", "Below."), ("前", "Front.")], "hint": "中 (naka) = inside."},
            {"kind": "mc", "prompt": "Select the spatial kanji for 'on/above':", "ja": "本は机の上にあります。", "rom": "Hon wa tsukue no ue ni arimasu.", "en": "The book is on the desk.", "correct": "上", "dists": [("下", "Under."), ("中", "Inside."), ("前", "Front.")], "hint": "上 (ue) = on/above."},
            {"kind": "mc", "prompt": "Choose the right sentence for 'The dog is behind the chair':", "ja": "犬は椅子の後ろにいます。", "rom": "Inu wa isu no ushiro ni imasu.", "en": "The dog is behind the chair.", "correct": "犬は椅子の後ろにいます。", "dists": [("犬は椅子の後ろにあります。", "Dogs take います."), ("犬は椅子の前にいます。", "In front."), ("犬は椅子の上にいます。", "On top.")], "hint": "後ろ + に + います."},
            {"kind": "mc", "prompt": "Choose the right sentence for 'There is no dictionary on the desk':", "ja": "机の上に辞書はありません。", "rom": "Tsukue no ue ni jisho wa arimasen.", "en": "There is no dictionary on the desk.", "correct": "机の上に辞書はありません。", "dists": [("机の上に辞書はいません。", "Inanimate."), ("机の下に辞書はありません。", "Under."), ("机の上に辞書があります。", "Affirmative.")], "hint": "上 + に + 辞書はありません."},
            {"kind": "mc", "prompt": "Which particle always goes between [Ref] and [上/下/中/前/後ろ]?", "ja": "椅子の下に本があります。", "rom": "Isu no shita ni hon ga arimasu.", "en": "There is a book under the chair.", "correct": "の", "dists": [("に", "Goes after the position noun."), ("が", "Marks the existing thing."), ("を", "Object marker.")], "hint": "Link reference to spatial noun with の."},
        ],
    )


def _node_14() -> Dict[str, Any]:
    nid = "N5-NODE-14"
    slug, title, is_lab = NODE_META[14]
    vocab = [
        make_vocab(vocab_id(14, 1), "みぎ", "右", "migi", "right (side)", "noun", "0 (heiban)"),
        make_vocab(vocab_id(14, 2), "ひだり", "左", "hidari", "left (side)", "noun", "0 (heiban)"),
        make_vocab(vocab_id(14, 3), "あいだ", "間", "aida", "between", "noun", "0 (heiban)"),
        make_vocab(vocab_id(14, 4), "となり", "隣", "tonari", "next to / beside", "noun", "0 (heiban)"),
        make_vocab(vocab_id(14, 5), "ちかく", "近く", "chikaku", "near / vicinity", "noun", "1 (atamadaka)"),
        make_vocab(vocab_id(14, 6), "そと", "外", "soto", "outside", "noun", "1 (atamadaka)"),
    ]
    kanji = [
        kv_entry(
            "右", nid, 1, "kunyomi_spatial", "みぎ", "migi", "right",
            [{"kanji": "右", "kana": "みぎ", "romaji": "migi", "english": "right"}],
        ),
        kv_entry(
            "左", nid, 1, "kunyomi_spatial", "ひだり", "hidari", "left",
            [{"kanji": "左", "kana": "ひだり", "romaji": "hidari", "english": "left"}],
        ),
        kv_entry(
            "間", nid, 2, "kunyomi_spatial", "あいだ", "aida", "between (spatial noun)",
            [{"kanji": "間", "kana": "あいだ", "romaji": "aida", "english": "between"}],
        ),
        kv_entry(
            "近", nid, 1, "kunyomi_spatial", "ちか.く", "chika.ku", "near / nearby",
            [{"kanji": "近く", "kana": "ちかく", "romaji": "chikaku", "english": "near / vicinity"}],
            [{"variant_id": "KANJI-N5-035-V2", "reading_type": "kunyomi", "reading_kana": "ちか.い", "hint": "Close/near adj (Node 44)"}],
        ),
        kv_entry(
            "外", nid, 1, "kunyomi_spatial", "そと", "soto", "outside",
            [{"kanji": "外", "kana": "そと", "romaji": "soto", "english": "outside"}],
        ),
    ]

    return build_standard_node(
        node_id=nid,
        batch_number=3,
        slug=slug,
        title=title,
        display_order=14,
        is_lab=is_lab,
        prerequisites=prerequisites_for(14),
        pedagogical_focus="Describe directional relations and neighborhood proximity using 右, 左, 隣, 近く, 外, and [A] と [B] の 間.",
        grammar_summary={
            "rule_id": "GR-N5-14",
            "name": "Adjacency & Proximity (右・左・間・隣・近く・外)",
            "syntax_pattern": "[Ref] の [右/左/隣/近く/外] / [A] と [B] の間",
            "explanation": "Use 右 (right), 左 (left), 隣 (next to, usually same category), 近く (near), and 外 (outside) after [Ref] の. For 'between A and B', join A and B with と before の間.",
            "particle_mechanics": "Notice と links the two landmarks for 間: 机と椅子の間 (between the desk and the chair). Finish the location phrase with に + あります/います.",
        },
        core_vocabulary=vocab,
        unlocked_kanji_variants=kanji,
        lesson_titles=[
            "Left, Right, Next To, Near, Outside & Between",
            "Negative Proximity & Contrast",
            "Assembling Landmark Descriptions",
            "と・の・に Spatial Cloze",
            "Neighborhood Navigation Mastery",
        ],
        l1_syntax=(
            "Pattern: [A] と [B] の間 に / [Ref] の [右/左/隣/近く/外] に",
            "Use と to pair two landmarks with 間 (between). Use の after single landmarks.",
            "机と椅子の間に傘があります。",
            "Tsukue to isu no aida ni kasa ga arimasu.",
            "There is an umbrella between the desk and the chair.",
        ),
        l1_pairs=[
            ("右", "migi", "right"),
            ("左", "hidari", "left"),
            ("間", "aida", "between"),
            ("隣", "tonari", "next to"),
            ("近く", "chikaku", "near / vicinity"),
            ("外", "soto", "outside"),
        ],
        l1_mcs=[
            ("Say 'The library is next to the classroom':", "図書館は教室の隣にあります。", "Toshokan wa kyoushitsu no tonari ni arimasu.", "The library is next to the classroom.", "図書館は教室の隣にあります。", [("図書館は教室の外にあります。", "外 = outside."), ("図書館は教室の中にあります。", "中 = inside."), ("図書館は教室の隣にいます。", "Inanimate -> あります.")], "隣 (tonari) = next to."),
            ("Say 'There is a cat between the desk and the chair':", "机と椅子の間に猫がいます。", "Tsukue to isu no aida ni neko ga imasu.", "There is a cat between the desk and the chair.", "机と椅子の間に猫がいます。", [("机の椅子の間に猫がいます。", "Use と between A and B!"), ("机と椅子の間に猫があります。", "Cats take います."), ("机と椅子の隣に猫がいます。", "隣 is not used with two landmarks.")], "[A] と [B] の間に."),
            ("Say 'There is a dog outside the room':", "部屋の外に犬がいます。", "Heya no soto ni inu ga imasu.", "There is a dog outside the room.", "部屋の外に犬がいます。", [("部屋の中に犬がいます。", "中 = inside."), ("部屋の外に犬があります。", "Dogs take います."), ("部屋の隣に犬がいます。", "隣 = next to.")], "外 (soto) = outside."),
            ("Say 'The key is to the right of the book':", "鍵は本の右にあります。", "Kagi wa hon no migi ni arimasu.", "The key is to the right of the book.", "鍵は本の右にあります。", [("鍵は本の左にあります。", "左 = left."), ("鍵は本の上にあります。", "上 = on top."), ("鍵は本の右にいます。", "Inanimate.")], "右 (migi) = right."),
            ("Say 'My car is near the school':", "私の車は学校の近くにあります。", "Watashi no kuruma wa gakkou no chikaku ni arimasu.", "My car is near the school.", "私の車は学校の近くにあります。", [("私の車は学校の外にあります。", "Outside."), ("私の車は学校の近くです。", "Okay, but あります is exact existence."), ("私の車は学校の近くにいます。", "Car is inanimate.")], "近く (chikaku) = near."),
            ("Select the reading of 左:", "左に図書館があります。", "Hidari ni toshokan ga arimasu.", "There is a library on the left.", "ひだり", [("みぎ", "右."), ("となり", "隣."), ("そと", "外.")], "左 = ひだり."),
            ("Select the reading of 隣:", "学校の隣に大学があります。", "Gakkou no tonari ni daigaku ga arimasu.", "There is a university next to the school.", "となり", [("ちかく", "近く."), ("あいだ", "間."), ("そと", "外.")], "隣 = となり."),
        ],
        l2_syntax=(
            "Pattern: [Ref] の [右/左/隣/近く/外] に [N] はありません / いません",
            "Deny proximity accurately using ありません (things/buildings) or いません (people/animals).",
            "図書館は駅の近くにありません。",
            "Toshokan wa eki no chikaku ni arimasen.",
            "The library is not near the station.",
        ),
        l2_pairs=[
            ("右にあります", "migi ni arimasu", "it is on the right"),
            ("左にありません", "hidari ni arimasen", "it is not on the left"),
            ("隣にあります", "tonari ni arimasu", "it is next to it"),
            ("近くにありません", "chikaku ni arimasen", "it is not nearby"),
            ("外にいません", "soto ni imasen", "is not outside"),
        ],
        l2_mcs=[
            ("Say 'The library is not next to the school':", "図書館は学校の隣にありません。", "Toshokan wa gakkou no tonari ni arimasen.", "The library is not next to the school.", "図書館は学校の隣にありません。", [("図書館は学校の隣にあります。", "Affirmative."), ("図書館は学校の中にありません。", "Inside."), ("図書館は学校の隣にいません。", "Inanimate.")], "隣 + にありません."),
            ("Say 'There is no dog outside':", "外に犬はいません。", "Soto ni inu wa imasen.", "There is no dog outside.", "外に犬はいません。", [("外に犬はありません。", "Dogs take いません."), ("中に犬はいません。", "Inside."), ("外に犬はいます。", "Affirmative.")], "外に + 犬はいません."),
            ("Say 'My pen is not to the left of the dictionary':", "私のペンは辞書の左にありません。", "Watashi no pen wa jisho no hidari ni arimasen.", "My pen is not to the left of the dictionary.", "私のペンは辞書の左にありません。", [("私のペンは辞書の右にありません。", "Right."), ("私のペンは辞書の左にあります。", "Affirmative."), ("私のペンは辞書の左にいません。", "Inanimate.")], "左に + ありません."),
            ("Say 'The car is not between the school and the library':", "車は学校と図書館の間にありません。", "Kuruma wa gakkou to toshokan no aida ni arimasen.", "The car is not between the school and the library.", "車は学校と図書館の間にありません。", [("車は学校と図書館の間にあります。", "Affirmative."), ("車は学校と図書館の隣にありません。", "Use 間 for two landmarks."), ("車は学校の図書館の間にありません。", "Use と between A and B.")], "学校 + と + 図書館 + の間にありません."),
            ("Say 'There is no university near here':", "この近くに大学はありません。", "Kono chikaku ni daigaku wa arimasen.", "There is no university near here.", "この近くに大学はありません。", [("この近くに大学はあります。", "Affirmative."), ("この外に大学はありません。", "Outside."), ("この近くに大学はいません。", "Inanimate.")], "この近くに + ありません."),
            ("Say 'There is no child outside the classroom':", "教室の外に子供はいません。", "Kyoushitsu no soto ni kodomo wa imasen.", "There is no child outside the classroom.", "教室の外に子供はいません。", [("教室の外に子供はありません。", "Use いません."), ("教室の中に子供はいません。", "Inside."), ("教室の外に子供はいます。", "Affirmative.")], "外に + 子供はいません."),
            ("Say 'The key is not to the right of the clock':", "鍵は時計の右にありません。", "Kagi wa tokei no migi ni arimasen.", "The key is not to the right of the clock.", "鍵は時計の右にありません。", [("鍵は時計の左にありません。", "Left."), ("鍵は時計の右にあります。", "Affirmative."), ("鍵は時計の右にいません。", "Inanimate.")], "右に + ありません."),
            ("Correct someone asking '猫は外にいますか。' (it's inside):", "いいえ、外にいません。部屋の中にいます。", "Iie, soto ni imasen. Heya no naka ni imasu.", "No, it is not outside. It is inside the room.", "いいえ、外にいません。部屋の中にいます。", [("いいえ、外にありません。", "Wrong verb."), ("はい、中にいます。", "Polarity clash."), ("いいえ、中にいません。", "Denies true location.")], "Deny 外, affirm 中."),
            ("Correct someone asking '図書館は右にありますか。' (it's on the left):", "いいえ、右にありません。左にあります。", "Iie, migi ni arimasen. Hidari ni arimasu.", "No, it is not on the right. It is on the left.", "いいえ、右にありません。左にあります。", [("はい、左にあります。", "Polarity clash."), ("いいえ、左にありません。", "Denies true spot."), ("いいえ、右にあります。", "Polarity clash.")], "Deny 右, affirm 左."),
            ("Say 'There is no cat between the chair and the desk':", "椅子と机の間に猫はいません。", "Isu to tsukue no aida ni neko wa imasen.", "There is no cat between the chair and the desk.", "椅子と机の間に猫はいません。", [("椅子と机の間に猫はありません。", "Cats take いません."), ("椅子と机の間に猫はいます。", "Affirmative."), ("椅子の机の間に猫はいません。", "Use と between A and B.")], "間に + 猫はいません."),
            ("Say 'No teacher is next to Mr. Tanaka':", "田中さんの隣に先生はいません。", "Tanaka-san no tonari ni sensei wa imasen.", "No teacher is next to Mr. Tanaka.", "田中さんの隣に先生はいません。", [("田中さんの隣に先生はありません。", "People take いません."), ("田中さんの隣に先生はいます。", "Affirmative."), ("田中さんの後ろに先生はいません。", "Behind.")], "隣に + いません."),
            ("Say 'My friend is not outside the library':", "友達は図書館の外にいません。", "Tomodachi wa toshokan no soto ni imasen.", "My friend is not outside the library.", "友達は図書館の外にいません。", [("友達は図書館の外にありません。", "Use いません."), ("友達は図書館の中にいません。", "Inside."), ("友達は図書館の外にいます。", "Affirmative.")], "外に + いません."),
            ("Say 'There is nothing near the car':", "車の近くに何もありません。", "Kuruma no chikaku ni nani mo arimasen.", "There is nothing near the car.", "車の近くに何もありません。", [("車の近くに誰もいません。", "Nobody."), ("車の近くに何もあります。", "Must be negative."), ("車の外に何もありません。", "Outside.")], "近くに + 何もありません."),
        ],
        l3_syntax=(
            "Assemble: [A] と [B] の間 に / [Ref] の [右/左/隣/近く/外] に",
            "Always link two landmarks with と before の間.",
            "教室と図書館の間にあります。",
            "Kyoushitsu to toshokan no aida ni arimasu.",
            "It is between the classroom and the library.",
        ),
        l3_wbs=[
            ("Build: 'There is a pen to the right of the book.'", "本の右にペンがあります。", "Hon no migi ni pen ga arimasu.", "There is a pen to the right of the book.", ["本", "の", "右", "に", "ペン", "が", "あります"], ["左"], "本 + の + 右 + に."),
            ("Build: 'There is a watch to the left of the dictionary.'", "辞書の左に時計があります。", "Jisho no hidari ni tokei ga arimasu.", "There is a watch to the left of the dictionary.", ["辞書", "の", "左", "に", "時計", "が", "あります"], ["右"], "辞書 + の + 左 + に."),
            ("Build: 'The library is next to the classroom.'", "図書館は教室の隣にあります。", "Toshokan wa kyoushitsu no tonari ni arimasu.", "The library is next to the classroom.", ["図書館", "は", "教室", "の", "隣", "に", "あります"], ["外"], "教室 + の + 隣 + に."),
            ("Build: 'There is a dog outside the room.'", "部屋の外に犬がいます。", "Heya no soto ni inu ga imasu.", "There is a dog outside the room.", ["部屋", "の", "外", "に", "犬", "が", "います"], ["中", "あります"], "部屋 + の + 外 + に."),
            ("Build: 'My car is near the school.'", "私の車は学校の近くにあります。", "Watashi no kuruma wa gakkou no chikaku ni arimasu.", "My car is near the school.", ["私", "の", "車", "は", "学校", "の", "近く", "に", "あります"], ["外"], "学校 + の + 近く + に."),
            ("Build: 'There is an umbrella between the desk and the chair.'", "机と椅子の間に傘があります。", "Tsukue to isu no aida ni kasa ga arimasu.", "There is an umbrella between the desk and the chair.", ["机", "と", "椅子", "の", "間", "に", "傘", "が", "あります"], ["隣"], "机 + と + 椅子 + の + 間 + に."),
            ("Build: 'There is a cat between the car and the school.'", "車と学校の間に猫がいます。", "Kuruma to gakkou no aida ni neko ga imasu.", "There is a cat between the car and the school.", ["車", "と", "学校", "の", "間", "に", "猫", "が", "います"], ["あります"], "車 + と + 学校 + の + 間 + に."),
            ("Build: 'Mr. Smith is next to Mr. Tanaka.'", "スミスさんは田中さんの隣にいます。", "Sumisu-san wa Tanaka-san no tonari ni imasu.", "Smith is next to Tanaka.", ["スミス", "さん", "は", "田中", "さん", "の", "隣", "に", "います"], ["あります"], "田中 + さん + の + 隣 + に."),
            ("Build: 'There is a child outside.'", "外に子供がいます。", "Soto ni kodomo ga imasu.", "There is a child outside.", ["外", "に", "子供", "が", "います"], ["中"], "外 + に + 子供 + が + います."),
            ("Build: 'Is there a university near here?'", "この近くに大学がありますか。", "Kono chikaku ni daigaku ga arimasu ka.", "Is there a university near here?", ["この", "近く", "に", "大学", "が", "あります", "か"], ["これ"], "この + 近く + に."),
            ("Build: 'The key is on the right.'", "鍵は右にあります。", "Kagi wa migi ni arimasu.", "The key is on the right.", ["鍵", "は", "右", "に", "あります"], ["左"], "鍵 + は + 右 + に + あります."),
            ("Build: 'The classroom is on the left.'", "教室は左にあります。", "Kyoushitsu wa hidari ni arimasu.", "The classroom is on the left.", ["教室", "は", "左", "に", "あります"], ["右"], "教室 + は + 左 + に + あります."),
            ("Build: 'There is no dog outside.'", "外に犬はいません。", "Soto ni inu wa imasen.", "There is no dog outside.", ["外", "に", "犬", "は", "いません"], ["ありません"], "外 + に + 犬 + は + いません."),
            ("Build: 'The library is not near here.'", "図書館はこの近くにありません。", "Toshokan wa kono chikaku ni arimasen.", "The library is not near here.", ["図書館", "は", "この", "近く", "に", "ありません"], ["あります"], "この + 近く + に + ありません."),
        ],
        l4_syntax=(
            "Cloze Focus: と・の・に with Adjacency Nouns",
            "Use と to join two landmarks before の間, and match kanji to exact directions.",
            "机と椅子の間に猫がいます。",
            "Tsukue to isu no aida ni neko ga imasu.",
            "There is a cat between the desk and the chair.",
        ),
        l4_clozes=[
            ("Connector for 'between A and B':", "机[___]椅子の間に鍵があります。", "机と椅子の間に鍵があります。", "Tsukue to isu no aida ni kagi ga arimasu.", "There is a key between the desk and the chair.", "と", [("の", "Use と between A and B."), ("は", "Wrong."), ("に", "Goes after 間.")], "[A] と [B] の間."),
            ("Kanji 'between':", "学校と図書館の[___]に車があります。", "学校と図書館の間に車があります。", "Gakkou to toshokan no aida ni kuruma ga arimasu.", "There is a car between the school and library.", "間", [("隣", "Next to."), ("中", "Inside."), ("外", "Outside.")], "間 (aida) = between."),
            ("Kanji 'right':", "本の[___]にペンがあります。", "本の右にペンがあります。", "Hon no migi ni pen ga arimasu.", "There is a pen to the right of the book.", "右", [("左", "Left."), ("前", "Front."), ("後ろ", "Behind.")], "右 (migi) = right."),
            ("Kanji 'left':", "辞書の[___]に時計があります。", "辞書の左に時計があります。", "Jisho no hidari ni tokei ga arimasu.", "There is a watch to the left of the dictionary.", "左", [("右", "Right."), ("上", "Top."), ("下", "Bottom.")], "左 (hidari) = left."),
            ("Kanji 'next to':", "教室の[___]に図書館があります。", "教室の隣に図書館があります。", "Kyoushitsu no tonari ni toshokan ga arimasu.", "There is a library next to the classroom.", "隣", [("外", "Outside."), ("中", "Inside."), ("下", "Under.")], "隣 (tonari) = next to."),
            ("Kanji 'near':", "大学の[___]に私の部屋があります。", "大学の近くに私の部屋があります。", "Daigaku no chikaku ni watashi no heya ga arimasu.", "My room is near the university.", "近く", [("外", "Outside."), ("間", "Between."), ("右", "Right.")], "近く (chikaku) = near."),
            ("Kanji 'outside':", "部屋の[___]に犬がいます。", "部屋の外に犬がいます。", "Heya no soto ni inu ga imasu.", "There is a dog outside the room.", "外", [("中", "Inside."), ("上", "On top."), ("下", "Under.")], "外 (soto) = outside."),
            ("Determiner before 近く:", "[___]近くに図書館があります。", "この近くに図書館があります。", "Kono chikaku ni toshokan ga arimasu.", "There is a library near here.", "この", [("これ", "Standalone."), ("ここ", "Not before 近く."), ("どれ", "Question.")], "この近く = near here."),
            ("Genitive before 隣:", "田中さん[___]隣にスミスさんがいます。", "田中さんの隣にスミスさんがいます。", "Tanaka-san no tonari ni Sumisu-san ga imasu.", "Smith is next to Tanaka.", "の", [("と", "Use の for single landmark."), ("は", "Wrong."), ("に", "Goes after 隣.")], "田中さんの隣."),
            ("Location particle after 間:", "机と椅子の間[___]傘があります。", "机と椅子の間に傘があります。", "Tsukue to isu no aida ni kasa ga arimasu.", "There is an umbrella between the desk and chair.", "に", [("の", "Already used."), ("を", "Object."), ("で", "Action site.")], "間に + あります."),
            ("Animate verb outside:", "部屋の外に子供が[___]。", "部屋の外に子供がいます。", "Heya no soto ni kodomo ga imasu.", "There is a child outside the room.", "います", [("あります", "Inanimate."), ("です", "Copula."), ("いません", "Negative.")], "Children take います."),
            ("Inanimate verb nearby:", "学校の近くに車がありま[___]。", "学校の近くに車があります。", "Gakkou no chikaku ni kuruma ga arimasu.", "There is a car near the school.", "す", [("せ", "Missing ん."), ("し", "Past."), ("で", "Wrong.")], "あります."),
            ("Genitive before 間:", "本と辞書[___]間にペンがあります。", "本と辞書の間にペンがあります。", "Hon to jisho no aida ni pen ga arimasu.", "There is a pen between the book and dictionary.", "の", [("と", "Already used between nouns."), ("に", "Goes after 間."), ("は", "Wrong.")], "[A] と [B] の間."),
            ("Question marker:", "図書館の隣に学校があります[___]。", "図書館の隣に学校がありますか。", "Toshokan no tonari ni gakkou ga arimasu ka.", "Is there a school next to the library?", "か", [("ね", "Softener."), ("に", "Wrong."), ("の", "Wrong.")], "Questions end in か."),
        ],
        l5_syntax=(
            "Landmark & Proximity Directions",
            "Give clear relative directions using 右, 左, 隣, 近く, 外, and [A] と [B] の間.",
            "図書館は教室の隣にあります。",
            "Toshokan wa kyoushitsu no tonari ni arimasu.",
            "The library is next to the classroom.",
        ),
        l5_pairs=[
            ("右 / 左", "migi / hidari", "right / left"),
            ("隣", "tonari", "next to"),
            ("近く", "chikaku", "near / vicinity"),
            ("A と B の間", "A to B no aida", "between A and B"),
        ],
        l5_items=[
            {"kind": "conv", "scenario": "Finding the classroom", "partner": "スミス", "partner_ja": "すみません。教室はどこですか。", "partner_en": "Excuse me. Where is the classroom?", "prompt": "Say it is next to the library:", "ja": "図書館の隣にあります。", "rom": "Toshokan no tonari ni arimasu.", "en": "It is next to the library.", "dists": [("図書館の外にいます。", "Wrong position & verb."), ("図書館と隣です。", "Incorrect phrasing."), ("図書館の中にありません。", "Negative & unhelpful.")], "hint": "図書館 + の + 隣 + にあります."},
            {"kind": "conv", "scenario": "Finding a parked car", "partner": "ケン", "partner_ja": "田中さんの車はどこにありますか。", "partner_en": "Where is Mr. Tanaka's car?", "prompt": "Say it is between the school and the library:", "ja": "学校と図書館の間にあります。", "rom": "Gakkou to toshokan no aida ni arimasu.", "en": "It is between the school and the library.", "dists": [("学校の図書館の間にあります。", "Use と between A and B."), ("学校と図書館の隣にあります。", "Wrong spatial noun."), ("学校と図書館の間にいます。", "Car is inanimate.")], "hint": "[A] + と + [B] + の + 間 + にあります."},
            {"kind": "conv", "scenario": "Looking for a pet", "partner": "ユキ", "partner_ja": "犬は部屋の中にいますか。", "partner_en": "Is the dog inside the room?", "prompt": "Say no, it is outside:", "ja": "いいえ、中にいません。外にいます。", "rom": "Iie, naka ni imasen. Soto ni imasu.", "en": "No, it is not inside. It is outside.", "dists": [("いいえ、中にありません。", "Wrong verb."), ("はい、外にいます。", "Polarity clash."), ("いいえ、外にいません。", "Denies outside.")], "hint": "Negate 中, affirm 外."},
            {"kind": "conv", "scenario": "Spotting a university", "partner": "マリア", "partner_ja": "この近くに大学がありますか。", "partner_en": "Is there a university near here?", "prompt": "Confirm yes, it is on the left:", "ja": "はい、あります。左にあります。", "rom": "Hai, arimasu. Hidari ni arimasu.", "en": "Yes, there is. It is on the left.", "dists": [("はい、います。", "Inanimate."), ("いいえ、左にあります。", "Polarity clash."), ("はい、右にあります。", "Right instead of left.")], "hint": "はい、あります + 左にあります."},
            {"kind": "mc", "prompt": "Select the reading of 間 in '机と椅子の間':", "ja": "机と椅子の間にあります。", "rom": "Tsukue to isu no aida ni arimasu.", "en": "It is between the desk and chair.", "correct": "あいだ", "dists": [("ま", "Reading in 間違い (Node 09)."), ("かん", "Onyomi in 時間."), ("となり", "隣.")], "hint": "Spatial 間 = あいだ."},
            {"kind": "mc", "prompt": "Select the reading of 外:", "ja": "外に犬がいます。", "rom": "Soto ni inu ga imasu.", "en": "There is a dog outside.", "correct": "そと", "dists": [("なか", "中."), ("うえ", "上."), ("した", "下.")], "hint": "外 = そと."},
            {"kind": "mc", "prompt": "Select the reading of 右:", "ja": "右にあります。", "rom": "Migi ni arimasu.", "en": "It is on the right.", "correct": "みぎ", "dists": [("ひだり", "左."), ("ちかく", "近く."), ("まえ", "前.")], "hint": "右 = みぎ."},
            {"kind": "mc", "prompt": "Choose the right pattern for 'between A and B':", "ja": "本と辞書の間にペンがあります。", "rom": "Hon to jisho no aida ni pen ga arimasu.", "en": "There is a pen between the book and dictionary.", "correct": "A と B の間に", "dists": [("A の B の間に", "Missing と."), ("A と B 間に", "Missing の."), ("A は B の間に", "Wrong particle.")], "hint": "Link A and B with と."},
            {"kind": "mc", "prompt": "What does 近くに mean?", "ja": "学校の近くにあります。", "rom": "Gakkou no chikaku ni arimasu.", "en": "It is near the school.", "correct": "near / in the vicinity of", "dists": [("far from", "Opposite."), ("inside", "中に."), ("behind", "後ろに.")], "hint": "近く = vicinity / near."},
            {"kind": "mc", "prompt": "Pick the correct kanji pair for 'left / right':", "ja": "左と右", "rom": "hidari to migi", "en": "left and right", "correct": "左 / 右", "dists": [("上 / 下", "Up / down."), ("前 / 後", "Front / back."), ("中 / 外", "Inside / outside.")], "hint": "左 (hidari), 右 (migi)."},
            {"kind": "mc", "prompt": "Choose the right sentence for 'Smith is next to Tanaka':", "ja": "スミスさんは田中さんの隣にいます。", "rom": "Sumisu-san wa Tanaka-san no tonari ni imasu.", "en": "Smith is next to Tanaka.", "correct": "スミスさんは田中さんの隣にいます。", "dists": [("スミスさんは田中さんの隣にあります。", "People take います."), ("スミスさんは田中さんの外にいます。", "Outside."), ("スミスさんは田中さんの間にいます。", "Needs two people.")], "hint": "隣に + います."},
            {"kind": "mc", "prompt": "What is the opposite of 外 (outside)?", "ja": "部屋の外 / 部屋の中", "rom": "heya no soto / heya no naka", "en": "outside / inside the room", "correct": "中 (inside)", "dists": [("上 (above)", "Opposite is 下."), ("前 (front)", "Opposite is 後ろ."), ("右 (right)", "Opposite is 左.")], "hint": "外 ↔ 中."},
            {"kind": "mc", "prompt": "Select the sentence meaning 'There is no library near here':", "ja": "この近くに図書館はありません。", "rom": "Kono chikaku ni toshokan wa arimasen.", "en": "There is no library near here.", "correct": "この近くに図書館はありません。", "dists": [("この近くに図書館はあります。", "Affirmative."), ("この外に図書館はありません。", "Outside."), ("この近くに図書館はいません。", "Inanimate.")], "hint": "この近くに + ありません."},
        ],
    )


def _node_15() -> Dict[str, Any]:
    nid = "N5-NODE-15"
    slug, title, is_lab = NODE_META[15]
    # Milestone Lab 3: STRICTLY 0 new vocab, 0 new kanji
    return build_standard_node(
        node_id=nid,
        batch_number=3,
        slug=slug,
        title=title,
        display_order=15,
        is_lab=is_lab,
        prerequisites=prerequisites_for(15),
        pedagogical_focus="Synthesize Nodes 11–14 (plus Gateway Exam 01 readiness across Nodes 01–15) in 5 multi-turn dialogues: apartment layout, pet search, lost keys, campus tour, and landmark directions.",
        grammar_summary={
            "rule_id": "GR-N5-15",
            "name": "Milestone Lab 3: Describing Rooms & Neighborhoods",
            "syntax_pattern": "[Place] に [N] が あります/います / [Ref] の [Position] に / [A] と [B] の間 に",
            "explanation": "Zero new vocabulary or kanji. Combine inanimate あります, animate います, core positions (上・下・中・前・後ろ), and adjacency/proximity (右・左・間・隣・近く・外) across connected real-world dialogues.",
            "particle_mechanics": "Reviews に (existence site), が (existing subject), の (spatial link), と (landmark pairing for 間), and は (negative/topic).",
        },
        core_vocabulary=[],
        unlocked_kanji_variants=[],
        lesson_titles=[
            "Lab Review: Rooms, Pets & Positions",
            "Lab Drills: Negative Existence & Contrast",
            "Lab Assembly: Layout Descriptions",
            "Lab Cloze: Batch 03 Particle Check",
            "5 Multi-Turn Roleplay Dialogues",
        ],
        l1_syntax=(
            "Synthesis: Nodes 11–14 (Gateway 01 Readiness)",
            "Describe rooms and neighborhoods accurately using あります vs います and full spatial anchors.",
            "机の上に本があります。椅子の下に猫がいます。",
            "Tsukue no ue ni hon ga arimasu. Isu no shita ni neko ga imasu.",
            "There is a book on the desk. There is a cat under the chair.",
        ),
        l1_pairs=[
            ("あります / います", "arimasu / imasu", "exist (inanimate / animate)"),
            ("上 / 下 / 中", "ue / shita / naka", "on / under / inside"),
            ("前 / 後ろ", "mae / ushiro", "front / behind"),
            ("右 / 左 / 隣", "migi / hidari / tonari", "right / left / next to"),
            ("A と B の間", "A to B no aida", "between A and B"),
        ],
        l1_mcs=[
            ("Which verb is for furniture, keys, and buildings?", "部屋に机があります。", "Heya ni tsukue ga arimasu.", "There is a desk in the room.", "あります", [("います", "For people/animals."), ("いません", "Animate negative."), ("ちがいます", "Means wrong.")], "Inanimate = あります."),
            ("Which verb is for people, dogs, and cats?", "部屋に猫がいます。", "Heya ni neko ga imasu.", "There is a cat in the room.", "います", [("あります", "For objects."), ("ありません", "Inanimate negative."), ("じゃありません", "Noun copula.")], "Animate = います."),
            ("What does '何もありません' mean?", "ここに何もありません。", "Koko ni nani mo arimasen.", "There is nothing here.", "There is nothing", [("There is no one", "誰もいません."), ("What is here?", "何がありますか."), ("There is everything", "Wrong.")], "何 + も + ありません."),
            ("What does '誰もいません' mean?", "教室に誰もいません。", "Kyoushitsu ni dare mo imasen.", "There is no one in the classroom.", "There is no one", [("There is nothing", "何もありません."), ("Who is here?", "誰がいますか."), ("Everyone is here", "Wrong.")], "誰 + も + いません."),
            ("Pick the reading of 部屋:", "私の部屋はここです。", "Watashi no heya wa koko desu.", "My room is here.", "へや", [("ぶや", "Special reading is へや."), ("つくえ", "Desk."), ("いす", "Chair.")], "部屋 = へや."),
            ("Pick the reading of 後ろ:", "椅子の後ろにあります。", "Isu no ushiro ni arimasu.", "It is behind the chair.", "うしろ", [("まえ", "Front."), ("あと", "After."), ("うえ", "Above.")], "後ろ = うしろ."),
            ("Pick the reading of 間 in 'AとBの間':", "机と椅子の間にあります。", "Tsukue to isu no aida ni arimasu.", "It is between the desk and chair.", "あいだ", [("ま", "Used in 間違い."), ("かん", "Used in 時間."), ("となり", "隣.")], "Spatial 間 = あいだ."),
            ("Pick the reading of 近く:", "学校の近くにあります。", "Gakkou no chikaku ni arimasu.", "It is near the school.", "ちかく", [("そと", "Outside."), ("となり", "Next to."), ("なか", "Inside.")], "近く = ちかく."),
            ("Which particle connects A and B in 'A [___] B の間'?", "教室と図書館の間にあります。", "Kyoushitsu to toshokan no aida ni arimasu.", "It is between the classroom and library.", "と", [("の", "Use と between A and B."), ("に", "Goes after 間."), ("は", "Wrong.")], "[A] と [B] の間."),
            ("Which word means 'girl'?", "あそこに女の子がいます。", "Asoko ni onna no ko ga imasu.", "There is a girl over there.", "女の子", [("男の子", "Boy."), ("女の人", "Woman."), ("男の人", "Man.")], "女 + の + 子."),
            ("Which word means 'outside'?", "部屋の外に犬がいます。", "Heya no soto ni inu ga imasu.", "There is a dog outside the room.", "外", [("中", "Inside."), ("隣", "Next to."), ("下", "Under.")], "外 = outside."),
            ("Which sentence is grammatically sound?", "机の上に鍵があります。", "Tsukue no ue ni kagi ga arimasu.", "There is a key on the desk.", "机の上に鍵があります。", [("机の上で鍵があります。", "Use に."), ("机の上に鍵をあります。", "Use が."), ("机上に鍵がいます。", "Missing の & wrong verb.")], "[Ref] の [Pos] に [N] が あります."),
            ("Which particle marks the static location in existence sentences?", "図書館に先生がいます。", "Toshokan ni sensei ga imasu.", "There is a teacher in the library.", "に", [("で", "Action site."), ("を", "Object."), ("へ", "Direction.")], "Static existence takes に."),
        ],
        l2_syntax=(
            "Review: Negative Existence & Spatial Corrections",
            "Align いいえ with ありません/いません and contrast true vs false locations cleanly.",
            "いいえ、机の上にありません。下にあります。",
            "Iie, tsukue no ue ni arimasen. Shita ni arimasu.",
            "No, it is not on the desk. It is under it.",
        ),
        l2_pairs=[
            ("何もありません", "nani mo arimasen", "there is nothing"),
            ("誰もいません", "dare mo imasen", "there is no one"),
            ("右にありません", "migi ni arimasen", "not on the right"),
            ("外にいません", "soto ni imasen", "not outside"),
            ("隣にありません", "tonari ni arimasen", "not next to it"),
        ],
        l2_mcs=[
            ("Correct '鍵は机の上にありますか。' (it's under the desk):", "いいえ、上にありません。下にあります。", "Iie, ue ni arimasen. Shita ni arimasu.", "No, it is not on top. It is under it.", "いいえ、上にありません。下にあります。", [("いいえ、上にいません。", "Inanimate."), ("はい、下にあります。", "Polarity clash."), ("いいえ、下にありません。", "Denies true spot.")], "Deny 上, affirm 下."),
            ("Correct '猫は部屋の中にいますか。' (it's outside):", "いいえ、中にいません。外にいます。", "Iie, naka ni imasen. Soto ni imasu.", "No, it is not inside. It is outside.", "いいえ、中にいません。外にいます。", [("いいえ、中にありません。", "Animate."), ("はい、外にいます。", "Polarity clash."), ("いいえ、外にいません。", "Denies outside.")], "Deny 中, affirm 外."),
            ("Say 'There is no one in front of the school':", "学校の前に誰もいません。", "Gakkou no mae ni dare mo imasen.", "There is no one in front of the school.", "学校の前に誰もいません。", [("学校の前に何もいません。", "Use 誰 for people."), ("学校の前に誰もいます。", "Must be negative."), ("学校の前に誰もありません。", "People take いません.")], "誰 + も + いません."),
            ("Say 'There is nothing between the desk and the chair':", "机と椅子の間に何もありません。", "Tsukue to isu no aida ni nani mo arimasen.", "There is nothing between the desk and the chair.", "机と椅子の間に何もありません。", [("机と椅子の間に誰もありません。", "Wrong word & verb."), ("机の椅子の間に何もありません。", "Use と."), ("机と椅子の間に何もあります。", "Must be negative.")], "間に + 何もありません."),
            ("Say 'There is no university near here':", "この近くに大学はありません。", "Kono chikaku ni daigaku wa arimasen.", "There is no university near here.", "この近くに大学はありません。", [("この近くに大学はいます。", "Inanimate."), ("この近くに大学はあります。", "Affirmative."), ("この外に大学はありません。", "Outside.")], "この近くに + ありません."),
            ("Say 'Mr. Tanaka is not next to Mr. Smith':", "田中さんはスミスさんの隣にいません。", "Tanaka-san wa Sumisu-san no tonari ni imasen.", "Tanaka is not next to Smith.", "田中さんはスミスさんの隣にいません。", [("田中さんはスミスさんの隣にありません。", "People take いません."), ("田中さんはスミスさんの隣にいます。", "Affirmative."), ("田中さんはスミスさんの後ろにいません。", "Behind.")], "隣に + いません."),
            ("Say 'The library is not on the left; it is on the right':", "図書館は左にありません。右にあります。", "Toshokan wa hidari ni arimasen. Migi ni arimasu.", "The library is not on the left. It is on the right.", "図書館は左にありません。右にあります。", [("図書館は右にありません。左にあります。", "Swapped."), ("図書館は左にいません。", "Inanimate."), ("はい、右にあります。", "Polarity clash.")], "Deny 左, affirm 右."),
            ("Say 'No dog is behind the car':", "車の後ろに犬はいません。", "Kuruma no ushiro ni inu wa imasen.", "There is no dog behind the car.", "車の後ろに犬はいません。", [("車の後ろに犬はありません。", "Animate."), ("車の前に犬はいません。", "In front."), ("車の後ろに犬はいます。", "Affirmative.")], "後ろに + いません."),
            ("Say 'There is no chair in my room either':", "私の部屋にも椅子はありません。", "Watashi no heya ni mo isu wa arimasen.", "There is no chair in my room either.", "私の部屋にも椅子はありません。", [("私の部屋もに椅子はありません。", "Wrong order."), ("私の部屋にも椅子はあります。", "Affirmative."), ("私の部屋にも椅子はいません。", "Inanimate.")], "部屋 + に + も."),
            ("Ask 'Isn't there a dictionary inside the classroom?'", "教室の中に辞書はありませんか。", "Kyoushitsu no naka ni jisho wa arimasen ka.", "Isn't there a dictionary inside the classroom?", "教室の中に辞書はありませんか。", [("教室の中に辞書はありますか。", "Affirmative."), ("教室の中に辞書はありません。", "Statement."), ("教室の中に辞書はいませんか。", "Inanimate.")], "ありません + か."),
            ("Say 'There is no umbrella under the chair':", "椅子の下に傘はありません。", "Isu no shita ni kasa wa arimasen.", "There is no umbrella under the chair.", "椅子の下に傘はありません。", [("椅子の上に傘はありません。", "On top."), ("椅子の下に傘はあります。", "Affirmative."), ("椅子の下に傘はいません。", "Inanimate.")], "下に + ありません."),
            ("Pick the valid contrast between people and objects:", "子供はいません。でも、机はあります。", "Kodomo wa imasen. Demo, tsukue wa arimasu.", "There are no children, but there is a desk.", "子供はいません。机はあります。", [("子供はありません。机はいます。", "Swapped."), ("子供はいません。机はいません。", "Desk takes あります."), ("子供はありません。机はあります。", "Child takes います.")], "Child -> いません; desk -> あります."),
            ("Pick the sentence with NO errors:", "部屋の後ろに誰もいません。", "Heya no ushiro ni dare mo imasen.", "There is no one behind the room.", "部屋の後ろに誰もいません。", [("部屋の後ろに何もいません。", "Wrong word."), ("部屋の後ろに誰もいます。", "Must be negative."), ("部屋の後ろで誰もいません。", "Use に.")], "誰 + も + いません."),
        ],
        l3_syntax=(
            "Assemble Full Spatial Descriptions",
            "Construct clean Batch 03 room, pet, and landmark sentences from atomic tokens.",
            "部屋の中に机と椅子があります。外に犬がいます。",
            "Heya no naka ni tsukue to isu ga arimasu. Soto ni inu ga imasu.",
            "There is a desk and a chair inside the room. Outside, there is a dog.",
        ),
        l3_wbs=[
            ("Build: 'There is a desk and a chair in the room.'", "部屋の中に机と椅子があります。", "Heya no naka ni tsukue to isu ga arimasu.", "There is a desk and a chair in the room.", ["部屋", "の", "中", "に", "机", "と", "椅子", "が", "あります"], ["います"], "中 + に + 机 + と + 椅子 + が + あります."),
            ("Build: 'There is a key on the desk.'", "机の上に鍵があります。", "Tsukue no ue ni kagi ga arimasu.", "There is a key on the desk.", ["机", "の", "上", "に", "鍵", "が", "あります"], ["下"], "机 + の + 上 + に."),
            ("Build: 'There is a cat under the chair.'", "椅子の下に猫がいます。", "Isu no shita ni neko ga imasu.", "There is a cat under the chair.", ["椅子", "の", "下", "に", "猫", "が", "います"], ["あります"], "椅子 + の + 下 + に."),
            ("Build: 'There is a dog outside the room.'", "部屋の外に犬がいます。", "Heya no soto ni inu ga imasu.", "There is a dog outside the room.", ["部屋", "の", "外", "に", "犬", "が", "います"], ["中"], "部屋 + の + 外 + に."),
            ("Build: 'The library is next to the classroom.'", "図書館は教室の隣にあります。", "Toshokan wa kyoushitsu no tonari ni arimasu.", "The library is next to the classroom.", ["図書館", "は", "教室", "の", "隣", "に", "あります"], ["います"], "教室 + の + 隣 + に."),
            ("Build: 'There is a car between the school and the library.'", "学校と図書館の間に車があります。", "Gakkou to toshokan no aida ni kuruma ga arimasu.", "There is a car between the school and library.", ["学校", "と", "図書館", "の", "間", "に", "車", "が", "あります"], ["隣"], "学校 + と + 図書館 + の + 間 + に."),
            ("Build: 'There is a boy in front of the car.'", "車の前に男の子がいます。", "Kuruma no mae ni otoko no ko ga imasu.", "There is a boy in front of the car.", ["車", "の", "前", "に", "男", "の", "子", "が", "います"], ["後ろ"], "車 + の + 前 + に + 男 + の + 子."),
            ("Build: 'There is a girl behind the chair.'", "椅子の後ろに女の子がいます。", "Isu no ushiro ni onna no ko ga imasu.", "There is a girl behind the chair.", ["椅子", "の", "後ろ", "に", "女", "の", "子", "が", "います"], ["前"], "椅子 + の + 後ろ + に + 女 + の + 子."),
            ("Build: 'There is a pen to the right of the book.'", "本の右にペンがあります。", "Hon no migi ni pen ga arimasu.", "There is a pen to the right of the book.", ["本", "の", "右", "に", "ペン", "が", "あります"], ["左"], "本 + の + 右 + に."),
            ("Build: 'There is a watch to the left of the dictionary.'", "辞書の左に時計があります。", "Jisho no hidari ni tokei ga arimasu.", "There is a watch to the left of the dictionary.", ["辞書", "の", "左", "に", "時計", "が", "あります"], ["右"], "辞書 + の + 左 + に."),
            ("Build: 'There is no one in the classroom.'", "教室に誰もいません。", "Kyoushitsu ni dare mo imasen.", "There is no one in the classroom.", ["教室", "に", "誰", "も", "いません"], ["何"], "誰 + も + いません."),
            ("Build: 'There is nothing under the desk.'", "机の下に何もありません。", "Tsukue no shita ni nani mo arimasen.", "There is nothing under the desk.", ["机", "の", "下", "に", "何", "も", "ありません"], ["誰"], "何 + も + ありません."),
            ("Build: 'Is there a university near here?'", "この近くに大学がありますか。", "Kono chikaku ni daigaku ga arimasu ka.", "Is there a university near here?", ["この", "近く", "に", "大学", "が", "あります", "か"], ["これ"], "この + 近く + に."),
            ("Build: 'Where is Mr. Tanaka?'", "田中さんはどこにいますか。", "Tanaka-san wa doko ni imasu ka.", "Where is Mr. Tanaka?", ["田中", "さん", "は", "どこ", "に", "います", "か"], ["あります"], "田中 + さん + は + どこ + に + います + か."),
        ],
        l4_syntax=(
            "Batch 03 Particle & Verb Cloze Gauntlet",
            "Discriminate accurately between に/が/の/と/も and あります/います.",
            "図書館と教室の間に猫がいます。",
            "Toshokan to kyoushitsu no aida ni neko ga imasu.",
            "There is a cat between the library and the classroom.",
        ),
        l4_clozes=[
            ("Static location:", "部屋[___]椅子があります。", "部屋に椅子があります。", "Heya ni isu ga arimasu.", "There is a chair in the room.", "に", [("で", "Action location."), ("を", "Object."), ("へ", "Direction.")], "Existence takes に."),
            ("Subject of existence:", "机の上に鍵[___]あります。", "机の上に鍵があります。", "Tsukue no ue ni kagi ga arimasu.", "There is a key on the desk.", "が", [("を", "Wrong."), ("に", "Location."), ("で", "Wrong.")], "Use が before あります/います."),
            ("Animate verb:", "外に犬が[___]。", "外に犬がいます。", "Soto ni inu ga imasu.", "There is a dog outside.", "います", [("あります", "Inanimate."), ("です", "Copula."), ("いません", "Negative.")], "Dogs take います."),
            ("Inanimate verb:", "部屋の中に机が[___]。", "部屋の中に机があります。", "Heya no naka ni tsukue ga arimasu.", "There is a desk inside the room.", "あります", [("います", "Animate."), ("です", "Copula."), ("ありません", "Negative.")], "Desks take あります."),
            ("No one:", "図書館に[___]もいません。", "図書館に誰もいません。", "Toshokan ni dare mo imasen.", "There is no one in the library.", "誰", [("何", "Inanimate."), ("どこ", "Where."), ("どれ", "Which.")], "誰もいません = no one."),
            ("Nothing:", "車の中に[___]もありません。", "車の中に何もありません。", "Kuruma no naka ni nani mo arimasen.", "There is nothing inside the car.", "何", [("誰", "Animate."), ("どこ", "Where."), ("どれ", "Which.")], "何もありません = nothing."),
            ("Two-landmark connector:", "机[___]椅子の間に猫がいます。", "机と椅子の間に猫がいます。", "Tsukue to isu no aida ni neko ga imasu.", "There is a cat between the desk and chair.", "と", [("の", "Use と between A and B."), ("に", "Goes after 間."), ("は", "Wrong.")], "[A] と [B] の間."),
            ("Spatial genitive:", "椅子[___]下に傘があります。", "椅子の下に傘があります。", "Isu no shita ni kasa ga arimasu.", "There is an umbrella under the chair.", "の", [("と", "Single landmark."), ("に", "After 下."), ("は", "Wrong.")], "椅子の下."),
            ("Position 'behind':", "車の[___]に男の子がいます。", "車の後ろに男の子がいます。", "Kuruma no ushiro ni otoko no ko ga imasu.", "There is a boy behind the car.", "後ろ", [("前", "Front."), ("上", "Top."), ("中", "Inside.")], "後ろ = behind."),
            ("Position 'next to':", "教室の[___]に図書館があります。", "教室の隣に図書館があります。", "Kyoushitsu no tonari ni toshokan ga arimasu.", "There is a library next to the classroom.", "隣", [("外", "Outside."), ("下", "Under."), ("中", "Inside.")], "隣 = next to."),
            ("Position 'near':", "学校の[___]に車があります。", "学校の近くに車があります。", "Gakkou no chikaku ni kuruma ga arimasu.", "There is a car near the school.", "近く", [("間", "Between."), ("右", "Right."), ("左", "Left.")], "近く = near."),
            ("Position 'left':", "本の[___]に時計があります。", "本の左に時計があります。", "Hon no hidari ni tokei ga arimasu.", "There is a watch to the left of the book.", "左", [("右", "Right."), ("上", "On top."), ("下", "Under.")], "左 = left."),
            ("Negative animate:", "田中さんはここに[___]。", "田中さんはここにいません。", "Tanaka-san wa koko ni imasen.", "Tanaka is not here.", "いません", [("ありません", "Inanimate."), ("います", "Affirmative."), ("じゃありません", "Noun copula.")], "People take いません."),
            ("Topic particle:", "鍵[___]どこにありますか。", "鍵はどこにありますか。", "Kagi wa doko ni arimasu ka.", "Where is the key?", "は", [("を", "Wrong."), ("に", "After どこ."), ("で", "Wrong.")], "Mark known item with は."),
        ],
        l5_syntax=(
            "Milestone Lab 3: 5 Real-World Dialogues",
            "Complete 5 multi-turn dialogues synthesizing Nodes 01–14 before taking Gateway Exam 01.",
            "机の上に鍵があります。隣に本もあります。",
            "Tsukue no ue ni kagi ga arimasu. Tonari ni hon mo arimasu.",
            "There is a key on the desk. There is also a book next to it.",
        ),
        l5_pairs=[
            ("机の上にあります", "tsukue no ue ni arimasu", "on the desk"),
            ("椅子の下にいます", "isu no shita ni imasu", "under the chair"),
            ("学校と図書館の間", "gakkou to toshokan no aida", "between school & library"),
            ("この近くに", "kono chikaku ni", "near here"),
        ],
        l5_items=[
            # Dialogue 1: Apartment layout (2 turns)
            {"kind": "conv", "scenario": "Dialogue 1/5 — Apartment Layout (Turn 1)", "partner": "ユキ", "partner_ja": "ユキさんの部屋に何がありますか。", "partner_en": "What is in your room?", "prompt": "Describe a desk and a chair inside your room:", "ja": "部屋の中に机と椅子があります。", "rom": "Heya no naka ni tsukue to isu ga arimasu.", "en": "There is a desk and a chair inside the room.", "dists": [("部屋の中に机と椅子がいます。", "Inanimate -> あります."), ("部屋の外に机と椅子があります。", "Outside."), ("何もありません。", "Wrong meaning.")], "hint": "部屋の中に + 机と椅子 + があります."},
            {"kind": "conv", "scenario": "Dialogue 1/5 — Apartment Layout (Turn 2)", "partner": "ユキ", "partner_ja": "時計はどこにありますか。", "partner_en": "Where is the clock?", "prompt": "Say it is on top of the desk, to the right of the book:", "ja": "机の上にあります。本の右です。", "rom": "Tsukue no ue ni arimasu. Hon no migi desu.", "en": "It is on the desk. To the right of the book.", "dists": [("机の下にあります。", "Under."), ("机の上にいます。", "Inanimate."), ("本の左です。", "Left.")], "hint": "机の上にあります + 本の右です."},
            # Dialogue 2: Pet search (2 turns)
            {"kind": "conv", "scenario": "Dialogue 2/5 — Pet Search (Turn 1)", "partner": "ケン", "partner_ja": "猫は椅子の上にいますか。", "partner_en": "Is the cat on the chair?", "prompt": "Say no, it is under the desk:", "ja": "いいえ、上にいません。机の下にいます。", "rom": "Iie, ue ni imasen. Tsukue no shita ni imasu.", "en": "No, it is not on top. It is under the desk.", "dists": [("いいえ、机の下にあります。", "Cats take います."), ("はい、机の下にいます。", "Polarity clash."), ("いいえ、机の上にいます。", "On top.")], "hint": "Deny 上, affirm 机の下にいます."},
            {"kind": "conv", "scenario": "Dialogue 2/5 — Pet Search (Turn 2)", "partner": "ケン", "partner_ja": "犬も中にいますか。", "partner_en": "Is the dog inside too?", "prompt": "Say no, the dog is outside:", "ja": "いいえ、犬は中にいません。外にいます。", "rom": "Iie, inu wa naka ni imasen. Soto ni imasu.", "en": "No, the dog is not inside. It is outside.", "dists": [("いいえ、外にありません。", "Dogs take いません/います."), ("はい、外にいます。", "Polarity clash."), ("いいえ、外にいません。", "Denies outside.")], "hint": "中にいません + 外にいます."},
            # Dialogue 3: Lost car key (2 turns)
            {"kind": "conv", "scenario": "Dialogue 3/5 — Lost Key (Turn 1)", "partner": "田中", "partner_ja": "すみません。車の鍵はどこにありますか。", "partner_en": "Excuse me. Where is the car key?", "prompt": "Tell him it is between the dictionary and the pen:", "ja": "辞書とペンの間にあります。", "rom": "Jisho to pen no aida ni arimasu.", "en": "It is between the dictionary and the pen.", "dists": [("辞書のペンの間にあります。", "Use と between A and B."), ("辞書とペンの隣にあります。", "Wrong spatial noun."), ("辞書とペンの間にいます。", "Inanimate.")], "hint": "辞書 + と + ペン + の間にあります."},
            {"kind": "conv", "scenario": "Dialogue 3/5 — Lost Key (Turn 2)", "partner": "田中", "partner_ja": "ああ、あります！ありがとうございます。", "partner_en": "Oh, it's here! Thank you very much.", "prompt": "Reply politely that it is no problem:", "ja": "いいえ、大丈夫です。", "rom": "Iie, daijoubu desu.", "en": "No problem / You're welcome.", "dists": [("はい、間違いです。", "Rude & wrong."), ("鍵はありません。", "Contradicts Tanaka."), ("誰の鍵ですか。", "Off topic.")], "hint": "Polite reassurance."},
            # Dialogue 4: Campus tour (2 turns)
            {"kind": "conv", "scenario": "Dialogue 4/5 — Campus Directions (Turn 1)", "partner": "スミス", "partner_ja": "すみません。この近くに図書館はありますか。", "partner_en": "Excuse me. Is there a library near here?", "prompt": "Say yes, it is next to the classroom:", "ja": "はい、あります。教室の隣にあります。", "rom": "Hai, arimasu. Kyoushitsu no tonari ni arimasu.", "en": "Yes, there is. It is next to the classroom.", "dists": [("はい、います。", "Inanimate."), ("いいえ、隣にあります。", "Polarity clash."), ("はい、教室の外にいます。", "Wrong verb & nuance.")], "hint": "はい、あります + 教室の隣にあります."},
            {"kind": "conv", "scenario": "Dialogue 4/5 — Campus Directions (Turn 2)", "partner": "スミス", "partner_ja": "先生は今、図書館にいますか。", "partner_en": "Is the teacher in the library?", "prompt": "Say no, no one is in the library — the teacher is in front of the school:", "ja": "いいえ、誰もいません。先生は学校の前にいます。", "rom": "Iie, dare mo imasen. Sensei wa gakkou no mae ni imasu.", "en": "No, no one is there. The teacher is in front of the school.", "dists": [("いいえ、何もありません。", "Nothing, not nobody."), ("はい、学校の前にいます。", "Polarity clash."), ("いいえ、学校の前にありません。", "Wrong verb.")], "hint": "誰もいません + 学校の前にいます."},
            # Dialogue 5: Landmark directions (2 turns)
            {"kind": "conv", "scenario": "Dialogue 5/5 — Landmark Directions (Turn 1)", "partner": "マリア", "partner_ja": "すみません。友達の車はどこにありますか。", "partner_en": "Excuse me. Where is my friend's car?", "prompt": "Say it is behind the university, on the left:", "ja": "大学の後ろにあります。左です。", "rom": "Daigaku no ushiro ni arimasu. Hidari desu.", "en": "It is behind the university. On the left.", "dists": [("大学の前です。", "In front."), ("大学の後ろにいます。", "Inanimate."), ("右です。", "Right.")], "hint": "大学の後ろにあります + 左です."},
            {"kind": "conv", "scenario": "Dialogue 5/5 — Landmark Directions (Turn 2)", "partner": "マリア", "partner_ja": "あそこに男の子と女の子もいますね。", "partner_en": "There is also a boy and a girl over there, right?", "prompt": "Agree warmly with Maria:", "ja": "はい、いますね。ありがとうございます。", "rom": "Hai, imasu ne. Arigatou gozaimasu.", "en": "Yes, there are. Thank you very much.", "dists": [("はい、ありますね。", "People take います."), ("いいえ、いません。", "Contradicts prompt."), ("誰もいません。", "Contradicts prompt.")], "hint": "はい、いますね + polite thanks."},
            # 3 Synthesis MC checks (Gateway Exam 01 prep)
            {"kind": "mc", "prompt": "Gateway Check: Choose the sentence with ALL particles and verbs correct:", "ja": "机と椅子の間に猫がいます。", "rom": "Tsukue to isu no aida ni neko ga imasu.", "en": "There is a cat between the desk and the chair.", "correct": "机と椅子の間に猫がいます。", "dists": [("机の椅子の間に猫があります。", "Missing と & wrong verb."), ("机と椅子の間で猫をいます。", "Wrong particles で/を."), ("机と椅子の間が猫にいます。", "Swapped が/に.")], "hint": "[A] と [B] の間に [Animate] がいます."},
            {"kind": "mc", "prompt": "Gateway Check: Contrast 'no one' vs 'nothing':", "ja": "部屋に誰もいません。何もありません。", "rom": "Heya ni dare mo imasen. Nani mo arimasen.", "en": "There is no one in the room. There is nothing.", "correct": "誰もいません / 何もありません", "dists": [("何もいません / 誰もありません", "Swapped."), ("誰もいます / 何もあります", "Missing negative."), ("誰もありません / 何もいません", "Wrong verbs.")], "hint": "誰+いません; 何+ありません."},
            {"kind": "mc", "prompt": "Gateway Check: Choose the right spatial pair for 'behind / next to / outside':", "ja": "後ろ / 隣 / 外", "rom": "ushiro / tonari / soto", "en": "behind / next to / outside", "correct": "後ろ / 隣 / 外", "dists": [("前 / 近く / 中", "front / near / inside."), ("上 / 下 / 右", "top / bottom / right."), ("左 / 間 / 上", "left / between / top.")], "hint": "後ろ=behind, 隣=next to, 外=outside."},
        ],
    )


def build_batch_03() -> Dict[str, Dict[str, Any]]:
    from generate_batch_01_v3 import build_batch_01
    from generate_batch_02_v3 import build_batch_02

    prior_vocab: List[Dict[str, Any]] = []
    prior_kanji: List[Dict[str, Any]] = []
    for doc in list(build_batch_01().values()) + list(build_batch_02().values()):
        prior_vocab.extend(doc.get("core_vocabulary", []))
        prior_kanji.extend(doc.get("unlocked_kanji_variants", []))

    builders = [_node_11, _node_12, _node_13, _node_14, _node_15]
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
    batch = build_batch_03()
    for fname, doc in batch.items():
        screens = sum(len(l["screens"]) for l in doc["lessons"])
        print(
            f"[OK] {fname} | {doc['node_id']} | lab={doc['is_conversation_milestone_lab']} "
            f"| vocab={len(doc['core_vocabulary'])} | kanji={len(doc['unlocked_kanji_variants'])} "
            f"| screens={screens}"
        )
    print(f"Batch 03 validated successfully ({len(batch)} nodes).")
