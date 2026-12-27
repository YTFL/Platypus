#!/usr/bin/env python3
"""
Enriches courses/japanese/writing_hiragana.json, writing_katakana.json,
and writing_kanji.json with English `pronunciation_hint` and `example_words`
(without touching any SVG stroke path data!).
"""

import glob
import json
import os
from typing import Dict, List, Tuple

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
JP_DIR = os.path.join(REPO_ROOT, "courses", "japanese")

# Consonant + vowel English pronunciation guides for Japanese mora (Hepburn ASCII)
VOWEL_HINTS: Dict[str, str] = {
    "a": 'Like "a" in "father"',
    "i": 'Like "ee" in "see"',
    "u": 'Like "oo" in "food" (unrounded lips)',
    "e": 'Like "e" in "bed"',
    "o": 'Like "o" in "more" (short, crisp)',
}

EXACT_ROMAJI_HINTS: Dict[str, str] = {
    "a": 'Like "a" in "father"',
    "i": 'Like "ee" in "see"',
    "u": 'Like "oo" in "food" (relaxed lips)',
    "e": 'Like "e" in "bed"',
    "o": 'Like "o" in "more" (short)',
    "n": 'Syllabic "n" as in "ten" (or "m" before b/p/m)',
    "shi": 'Like "she" (soft "sh")',
    "chi": 'Like "chee" in "cheese"',
    "tsu": 'Like "ts" in "cats" + short "oo"',
    "fu": 'Soft "f" blown with both lips + "oo"',
    "ra": 'Light tapped "r/l" (like "dd" in "ladder") + "ah"',
    "ri": 'Light tapped "r/l" + "ee" in "see"',
    "ru": 'Light tapped "r/l" + "oo"',
    "re": 'Light tapped "r/l" + "e" in "bed"',
    "ro": 'Light tapped "r/l" + "o" in "more"',
    "ji": 'Like "jee" in "jeep"',
    "zu": 'Like "zoo"',
    "wo": 'Pronounced "o" (object marker を)',
    "sha": 'Like "sha" in "sharp"',
    "shu": 'Like "shoe"',
    "sho": 'Like "sho" in "short"',
    "cha": 'Like "cha" in "charm"',
    "chu": 'Like "chew"',
    "cho": 'Like "cho" in "chore"',
    "ja": 'Like "ja" in "jar"',
    "ju": 'Like "ju" in "June"',
    "jo": 'Like "Jo" in "Joe"',
    "kya": 'Blend "k" + "ya" in "yard" (one beat)',
    "kyu": 'Like "cue"',
    "kyo": 'Blend "k" + "yo" in "yoga"',
    "gya": 'Blend "g" + "ya" in "yard"',
    "gyu": 'Blend "g" + "you"',
    "gyo": 'Blend "g" + "yo" in "yoga"',
    "nya": 'Like "nya" in "canyon"',
    "nyu": 'Like "new" (soft "ny")',
    "nyo": 'Blend "ny" + "o" in "more"',
    "hya": 'Blend "h" + "ya" in "yard"',
    "hyu": 'Like "hue"',
    "hyo": 'Blend "h" + "yo" in "yoga"',
    "bya": 'Blend "b" + "ya" in "yard"',
    "byu": 'Like "view" with "b"',
    "byo": 'Blend "b" + "yo" in "yoga"',
    "pya": 'Blend "p" + "ya" in "yard"',
    "pyu": 'Like "pew"',
    "pyo": 'Blend "p" + "yo" in "yoga"',
    "mya": 'Blend "m" + "ya" in "yard"',
    "myu": 'Like "mew"',
    "myo": 'Blend "m" + "yo" in "yoga"',
    "rya": 'Light tapped "r" + "ya"',
    "ryu": 'Light tapped "r" + "you"',
    "ryo": 'Light tapped "r" + "yo"',
}

CONSONANT_EXAMPLES: Dict[str, str] = {
    "k": 'Like "k" in "kite"',
    "s": 'Like "s" in "sun"',
    "t": 'Like "t" in "top"',
    "n": 'Like "n" in "nap"',
    "h": 'Like "h" in "hat"',
    "m": 'Like "m" in "map"',
    "y": 'Like "y" in "yes"',
    "w": 'Like "w" in "water"',
    "g": 'Hard "g" in "go"',
    "z": 'Like "z" in "zoo"',
    "d": 'Like "d" in "dog"',
    "b": 'Like "b" in "boy"',
    "p": 'Like "p" in "pen"',
}


def kana_pronunciation_hint(romaji: str) -> str:
    r = romaji.lower().strip()
    if r in EXACT_ROMAJI_HINTS:
        return EXACT_ROMAJI_HINTS[r]
    if len(r) == 2 and r[0] in CONSONANT_EXAMPLES and r[1] in VOWEL_HINTS:
        return f'{CONSONANT_EXAMPLES[r[0]]} + {r[1]} ({VOWEL_HINTS[r[1]]})'
    return f'Pronounced "{r}" as one short syllable'


# Real everyday Japanese example words per Hiragana mora (kept concise & accurate)
HIRA_EXAMPLES: Dict[str, List[Tuple[str, str, str]]] = {
    "あ": [("あさ", "asa", "morning"), ("あめ", "ame", "rain")],
    "い": [("いぬ", "inu", "dog"), ("いえ", "ie", "house")],
    "う": [("うみ", "umi", "sea"), ("うた", "uta", "song")],
    "え": [("えき", "eki", "station"), ("えん", "en", "yen")],
    "お": [("おちゃ", "ocha", "tea"), ("おと", "oto", "sound")],
    "か": [("かさ", "kasa", "umbrella"), ("かみ", "kami", "paper")],
    "き": [("きって", "kitte", "stamp"), ("きた", "kita", "north")],
    "く": [("くつ", "kutsu", "shoes"), ("くに", "kuni", "country")],
    "け": [("けさ", "kesa", "this morning"), ("いけ", "ike", "pond")],
    "こ": [("ここ", "koko", "here"), ("こども", "kodomo", "child")],
    "さ": [("さかな", "sakana", "fish"), ("あさ", "asa", "morning")],
    "し": [("した", "shita", "under"), ("しろ", "shiro", "white")],
    "す": [("すき", "suki", "like"), ("すし", "sushi", "sushi")],
    "せ": [("せんせい", "sensei", "teacher"), ("せまい", "semai", "narrow")],
    "そ": [("そと", "soto", "outside"), ("そら", "sora", "sky")],
    "た": [("たかい", "takai", "tall / expensive"), ("たべる", "taberu", "to eat")],
    "ち": [("ちち", "chichi", "father"), ("ちかい", "chikai", "near")],
    "つ": [("つくえ", "tsukue", "desk"), ("つき", "tsuki", "moon")],
    "て": [("てがみ", "tegami", "letter"), ("てんき", "tenki", "weather")],
    "と": [("とけい", "tokei", "clock"), ("とり", "tori", "bird")],
    "な": [("なまえ", "namae", "name"), ("なつ", "natsu", "summer")],
    "に": [("にほん", "nihon", "Japan"), ("にく", "niku", "meat")],
    "ぬ": [("いぬ", "inu", "dog"), ("ぬぐ", "nugu", "to take off")],
    "ね": [("ねこ", "neko", "cat"), ("ねる", "neru", "to sleep")],
    "の": [("のむ", "nomu", "to drink"), ("きのう", "kinou", "yesterday")],
    "は": [("はな", "hana", "flower"), ("はる", "haru", "spring")],
    "ひ": [("ひと", "hito", "person"), ("ひる", "hiru", "noon")],
    "ふ": [("ふゆ", "fuyu", "winter"), ("ふるい", "furui", "old")],
    "へ": [("へや", "heya", "room"), ("へた", "heta", "unskilled")],
    "ほ": [("ほん", "hon", "book"), ("ほし", "hoshi", "star")],
    "ま": [("まど", "mado", "window"), ("まち", "machi", "town")],
    "み": [("みず", "mizu", "water"), ("みぎ", "migi", "right")],
    "む": [("むずかしい", "muzukashii", "difficult"), ("むし", "mushi", "insect")],
    "め": [("あめ", "ame", "rain"), ("めがね", "megane", "glasses")],
    "も": [("もの", "mono", "thing"), ("もり", "mori", "forest")],
    "や": [("やま", "yama", "mountain"), ("やすい", "yasui", "cheap")],
    "ゆ": [("ゆき", "yuki", "snow"), ("ゆっくり", "yukkuri", "slowly")],
    "よ": [("よる", "yoru", "night"), ("よむ", "yomu", "to read")],
    "ら": [("からい", "karai", "spicy"), ("そら", "sora", "sky")],
    "り": [("りんご", "ringo", "apple"), ("みどり", "midori", "green")],
    "る": [("くるま", "kuruma", "car"), ("よる", "yoru", "night")],
    "れ": [("れんしゅう", "renshuu", "practice"), ("これ", "kore", "this")],
    "ろ": [("しろ", "shiro", "white"), ("くろ", "kuro", "black")],
    "わ": [("わたし", "watashi", "I / me"), ("わかる", "wakaru", "to understand")],
    "を": [("パンをたべる", "pan o taberu", "eat bread")],
    "ん": [("ほん", "hon", "book"), ("でんしゃ", "densha", "train")],
    "が": [("がくせい", "gakusei", "student"), ("えいが", "eiga", "movie")],
    "ぎ": [("ぎんこう", "ginkou", "bank"), ("かぎ", "kagi", "key")],
    "ぐ": [("ぐあい", "guai", "condition"), ("かぐ", "kagu", "furniture")],
    "げ": [("げんき", "genki", "healthy"), ("あげます", "agemasu", "to give")],
    "ご": [("ごはん", "gohan", "rice / meal"), ("ごご", "gogo", "afternoon")],
    "ざ": [("ざっし", "zasshi", "magazine"), ("いざ", "iza", "now")],
    "じ": [("じしょ", "jisho", "dictionary"), ("じかん", "jikan", "time")],
    "ず": [("みず", "mizu", "water"), ("ちず", "chizu", "map")],
    "ぜ": [("かぜ", "kaze", "wind"), ("ぜんぶ", "zenbu", "all")],
    "ぞ": [("かぞく", "kazoku", "family"), ("ぞう", "zou", "elephant")],
    "だ": [("だいがく", "daigaku", "university"), ("だれ", "dare", "who")],
    "ぢ": [("はなぢ", "hanaji", "nosebleed"), ("ちぢむ", "chijimu", "to shrink")],
    "づ": [("つづく", "tsuzuku", "to continue"), ("みかづき", "mikazuki", "crescent moon")],
    "で": [("でんわ", "denwa", "telephone"), ("でんしゃ", "densha", "train")],
    "ど": [("どこ", "doko", "where"), ("まど", "mado", "window")],
    "ば": [("ばしょ", "basho", "place"), ("ばん", "ban", "evening")],
    "び": [("えび", "ebi", "shrimp"), ("びょうき", "byouki", "illness")],
    "ぶ": [("ぶん", "bun", "sentence"), ("ぶた", "buta", "pig")],
    "べ": [("べんり", "benri", "convenient"), ("たべる", "taberu", "to eat")],
    "ぼ": [("ぼうし", "boushi", "hat"), ("のぼる", "noboru", "to climb")],
    "ぱ": [("ぱんと", "panto", "bread (casual)"), ("さんぽ", "sanpo", "walk / stroll")],
    "ぴ": [("えんぴつ", "enpitsu", "pencil"), ("きっぷ", "kippu", "ticket")],
    "ぷ": [("てんぷら", "tenpura", "tempura"), ("さんぷん", "sanpun", "3 minutes")],
    "ぺ": [("ぺらぺら", "perapera", "fluent"), ("ほっぺ", "hoppe", "cheek")],
    "ぽ": [("さんぽ", "sanpo", "stroll"), ("ぽかぽか", "pokapoka", "warm")],
    "きゃ": [("きゃく", "kyaku", "guest"), ("おきゃくさん", "okyakusan", "customer")],
    "きゅ": [("きゅう", "kyuu", "nine"), ("きゅうり", "kyuuri", "cucumber")],
    "きょ": [("きょう", "kyou", "today"), ("きょうしつ", "kyoushitsu", "classroom")],
    "しゃ": [("しゃしん", "shashin", "photo"), ("でんしゃ", "densha", "train")],
    "しゅ": [("しゅみ", "shumi", "hobby"), ("しゅくだい", "shukudai", "homework")],
    "しょ": [("じしょ", "jisho", "dictionary"), ("いっしょ", "issho", "together")],
    "ちゃ": [("おちゃ", "ocha", "tea"), ("ちゃわん", "chawan", "rice bowl")],
    "ちゅ": [("ちゅうしゃ", "chuusha", "parking"), ("ちゅうごく", "chuugoku", "China")],
    "ちょ": [("ちょっと", "chotto", "a little"), ("ちょうし", "choushi", "condition")],
    "にゃ": [("にゃん", "nyan", "meow"), ("こんにゃく", "konnyaku", "konjac")],
    "にゅ": [("ぎゅうにゅう", "gyuunyuu", "milk"), ("にゅうがく", "nyuugaku", "enrollment")],
    "にょ": [("にょう", "nyou", "urine"), ("かにょ", "kanyo", "involvement")],
    "ひゃ": [("ひゃく", "hyaku", "hundred"), ("ひゃくえん", "hyakuen", "100 yen")],
    "ひゅ": [("ひゅう", "hyuu", "whoosh"), ("ひゅっと", "hyutto", "swiftly")],
    "ひょ": [("ひょう", "hyou", "chart / leopard"), ("ひょうげん", "hyougen", "expression")],
    "みゃ": [("みゃく", "myaku", "pulse"), ("さんみゃく", "sanmyaku", "mountain range")],
    "みゅ": [("みゅーじっく", "myuujikku", "music"), ("みゅう", "myuu", "mew")],
    "みょ": [("みょうにち", "myounichi", "tomorrow (formal)"), ("みょうじ", "myouji", "surname")],
    "りゃ": [("りゃく", "ryaku", "abbreviation"), ("りゃくご", "ryakugo", "short form")],
    "りゅ": [("りゅうがく", "ryuugaku", "study abroad"), ("りゅう", "ryuu", "dragon")],
    "りょ": [("りょうり", "ryouri", "cooking"), ("りょこう", "ryokou", "travel")],
    "ぎゃ": [("ぎゃく", "gyaku", "reverse"), ("ぎゃくに", "gyakuni", "on the contrary")],
    "ぎゅ": [("ぎゅうにく", "gyuuniku", "beef"), ("ぎゅうにゅう", "gyuunyuu", "milk")],
    "ぎょ": [("ぎょうざ", "gyouza", "dumpling"), ("きんぎょ", "kingyo", "goldfish")],
    "じゃ": [("じゃあ", "jaa", "well then"), ("じゃがいも", "jagaimo", "potato")],
    "じゅ": [("じゅう", "juu", "ten"), ("じゅうしょ", "juusho", "address")],
    "じょ": [("じょうず", "jouzu", "skillful"), ("じょせい", "josei", "woman")],
    "びゃ": [("さんびゃく", "sanbyaku", "300"), ("びゃくや", "byakuya", "midnight sun")],
    "びゅ": [("びゅー", "byuu", "whoosh"), ("いんたびゅー", "intabyuu", "interview")],
    "びょ": [("びょういん", "byouin", "hospital"), ("びょうき", "byouki", "illness")],
    "ぴゃ": [("ろっぴゃく", "roppyaku", "600"), ("はっぴゃく", "happyaku", "800")],
    "ぴゅ": [("ぴゅあ", "pyua", "pure"), ("ぴゅっと", "pyutto", "zip")],
    "ぴょ": [("ぴょん", "pyon", "hop"), ("はっぴょう", "happyou", "presentation")],
}


def hira_to_kata(text: str) -> str:
    return "".join(
        chr(ord(ch) + 0x60) if 0x3041 <= ord(ch) <= 0x3096 else ch
        for ch in text
    )


KATA_EXAMPLES: Dict[str, List[Tuple[str, str, str]]] = {
    "ア": [("アメリカ", "amerika", "America"), ("アパート", "apaato", "apartment")],
    "イ": [("イギリス", "igirisu", "UK"), ("アイス", "aisu", "ice cream")],
    "ウ": [("ウイスキー", "uisukii", "whisky"), ("ウール", "uuru", "wool")],
    "エ": [("エアコン", "eakon", "AC"), ("エレベーター", "erebeetaa", "elevator")],
    "オ": [("オレンジ", "orenji", "orange"), ("オフィス", "ofisu", "office")],
    "カ": [("カメラ", "kamera", "camera"), ("カフェ", "kafe", "cafe")],
    "キ": [("キロ", "kiro", "kilo"), ("キッチン", "kitchin", "kitchen")],
    "ク": [("クラス", "kurasu", "class"), ("クイズ", "kuizu", "quiz")],
    "ケ": [("ケーキ", "keeki", "cake"), ("ケチャップ", "kechappu", "ketchup")],
    "コ": [("コーヒー", "koohii", "coffee"), ("コート", "kooto", "coat")],
    "サ": [("サラダ", "sarada", "salad"), ("サッカー", "sakkaa", "soccer")],
    "シ": [("シャツ", "shatsu", "shirt"), ("シャワー", "shawaa", "shower")],
    "ス": [("スポーツ", "supootsu", "sports"), ("スーパー", "suupaa", "supermarket")],
    "セ": [("セーター", "seetaa", "sweater"), ("センター", "sentaa", "center")],
    "ソ": [("ソファ", "sofa", "sofa"), ("ソース", "soosu", "sauce")],
    "タ": [("タクシー", "takushii", "taxi"), ("タオル", "taoru", "towel")],
    "チ": [("チケット", "chiketto", "ticket"), ("チーズ", "chiizu", "cheese")],
    "ツ": [("ツアー", "tsuaa", "tour"), ("スーツ", "suutsu", "suit")],
    "テ": [("テレビ", "terebi", "TV"), ("テニス", "tenisu", "tennis")],
    "ト": [("トイレ", "toire", "restroom"), ("トマト", "tomato", "tomato")],
    "ナ": [("ナイフ", "naifu", "knife"), ("バナナ", "banana", "banana")],
    "ニ": [("ニュース", "nyuusu", "news"), ("テニス", "tenisu", "tennis")],
    "ヌ": [("ヌードル", "nuudoru", "noodle"), ("カヌー", "kanuu", "canoe")],
    "ネ": [("ネクタイ", "nekutai", "necktie"), ("ネット", "netto", "internet")],
    "ノ": [("ノート", "nooto", "notebook"), ("ピアノ", "piano", "piano")],
    "ハ": [("ハンカチ", "hankachi", "handkerchief"), ("ハム", "hamu", "ham")],
    "ヒ": [("ヒーター", "hiitaa", "heater"), ("コーヒー", "koohii", "coffee")],
    "フ": [("フォーク", "fooku", "fork"), ("フランス", "furansu", "France")],
    "ヘ": [("ヘルメット", "herumetto", "helmet"), ("ヘリコプター", "herikoputaa", "helicopter")],
    "ホ": [("ホテル", "hoteru", "hotel"), ("ホーム", "hoomu", "platform")],
    "マ": [("マップ", "mappu", "map"), ("スマホ", "sumaho", "smartphone")],
    "ミ": [("ミルク", "miruku", "milk"), ("ミュージック", "myuujikku", "music")],
    "ム": [("ゲーム", "geemu", "game"), ("チーム", "chiimu", "team")],
    "メ": [("メール", "meeru", "email"), ("メニュー", "menyuu", "menu")],
    "モ": [("メモ", "memo", "memo"), ("モデル", "moderu", "model")],
    "ヤ": [("タイヤ", "taiya", "tire"), ("ヤング", "yangu", "young")],
    "ユ": [("ユニット", "yunitto", "unit"), ("ユーザー", "yuuzaa", "user")],
    "ヨ": [("ヨーグルト", "yooguruto", "yogurt"), ("ヨット", "yotto", "yacht")],
    "ラ": [("ラジオ", "rajio", "radio"), ("ラーメン", "raamen", "ramen")],
    "リ": [("リンゴ", "ringo", "apple"), ("リズム", "rizumu", "rhythm")],
    "ル": [("ルール", "ruuru", "rule"), ("ビール", "biiru", "beer")],
    "レ": [("レストラン", "resutoran", "restaurant"), ("レモン", "remon", "lemon")],
    "ロ": [("ロビー", "robii", "lobby"), ("ロボット", "robotto", "robot")],
    "ワ": [("ワイン", "wain", "wine"), ("ワイシャツ", "waishatsu", "dress shirt")],
    "ヲ": [("ヲタク", "wotaku", "enthusiast (rare)")],
    "ン": [("パン", "pan", "bread"), ("ペン", "pen", "pen")],
    "ガ": [("ガス", "gasu", "gas"), ("ガラス", "garasu", "glass")],
    "ギ": [("ギター", "gitaa", "guitar"), ("ギフト", "gifuto", "gift")],
    "グ": [("グループ", "guruupu", "group"), ("グラム", "guramu", "gram")],
    "ゲ": [("ゲーム", "geemu", "game"), ("ゲスト", "gesuto", "guest")],
    "ゴ": [("ゴルフ", "gorufu", "golf"), ("ゴール", "gooru", "goal")],
    "ザ": [("ピザ", "piza", "pizza"), ("デザイン", "dezain", "design")],
    "ジ": [("ジュース", "juusu", "juice"), ("ジム", "jimu", "gym")],
    "ズ": [("サイズ", "saizu", "size"), ("チーズ", "chiizu", "cheese")],
    "ゼ": [("ゼロ", "zero", "zero"), ("プレゼント", "purezento", "present")],
    "ゾ": [("リゾート", "rizooto", "resort"), ("ゾーン", "zoon", "zone")],
    "ダ": [("ダンス", "dansu", "dance"), ("サラダ", "sarada", "salad")],
    "ヂ": [("ヂャン", "jan", "sound cue (rare)")],
    "ヅ": [("カヅラ", "kazura", "rare kana usage")],
    "デ": [("デパート", "depaato", "dept. store"), ("データ", "deeta", "data")],
    "ド": [("ドア", "doa", "door"), ("ベッド", "beddo", "bed")],
    "バ": [("バス", "basu", "bus"), ("バッグ", "baggu", "bag")],
    "ビ": [("ビル", "biru", "building"), ("ビール", "biiru", "beer")],
    "ブ": [("ブーツ", "buutsu", "boots"), ("テーブル", "teeburu", "table")],
    "ベ": [("ベッド", "beddo", "bed"), ("ベル", "beru", "bell")],
    "ボ": [("ボタン", "botan", "button"), ("ボールペン", "boorupen", "ballpoint pen")],
    "パ": [("パン", "pan", "bread"), ("パソコン", "pasokon", "PC")],
    "ピ": [("ピアノ", "piano", "piano"), ("ピンク", "pinku", "pink")],
    "プ": [("プール", "puuru", "pool"), ("カップ", "kappu", "cup")],
    "ペ": [("ペン", "pen", "pen"), ("ページ", "peeji", "page")],
    "ポ": [("ポスト", "posuto", "postbox"), ("ポケット", "poketto", "pocket")],
}


def build_kanji_examples() -> Dict[str, List[Tuple[str, str, str]]]:
    """Pull real compound examples for each kanji directly from the 75 N5 node JSONs."""
    by_char: Dict[str, List[Tuple[str, str, str]]] = {}
    for p in sorted(glob.glob(os.path.join(JP_DIR, "n5", "node_N5_*.json"))):
        doc = json.load(open(p, encoding="utf-8"))
        for v in doc.get("core_vocabulary", []):
            kj = v.get("kanji")
            if not kj:
                continue
            for ch in kj:
                if "\u4e00" <= ch <= "\u9fff":
                    lst = by_char.setdefault(ch, [])
                    entry = (kj, v["romaji"], v["english"])
                    if entry not in lst and len(lst) < 3:
                        lst.append(entry)
    return by_char


def enrich_pack(filename: str, kind: str, kanji_examples: Dict[str, List[Tuple[str, str, str]]]) -> None:
    path = os.path.join(JP_DIR, filename)
    doc = json.load(open(path, encoding="utf-8"))
    for ch, item in doc["characters"].items():
        romaji = item.get("romaji", "")
        if kind == "hiragana":
            item["pronunciation_hint"] = kana_pronunciation_hint(romaji)
            raw_ex = HIRA_EXAMPLES.get(ch, [])
        elif kind == "katakana":
            item["pronunciation_hint"] = kana_pronunciation_hint(romaji)
            raw_ex = KATA_EXAMPLES.get(ch)
            if not raw_ex:
                h_ch = "".join(chr(ord(c) - 0x60) if 0x30A1 <= ord(c) <= 0x30F6 else c for c in ch)
                raw_ex = [(hira_to_kata(w), r, e) for (w, r, e) in HIRA_EXAMPLES.get(h_ch, [])]
        else:
            meaning = item.get("meaning", "")
            hint = kana_pronunciation_hint(romaji) if len(romaji) <= 3 else f'Read "{romaji}" ({item.get("kana", "")})'
            item["pronunciation_hint"] = f'{hint} — means "{meaning}"' if meaning else hint
            raw_ex = kanji_examples.get(ch, [])
            if not raw_ex:
                raw_ex = [(ch, romaji, meaning or ch)]
        item["example_words"] = [
            {"word": w, "romaji": r, "english": e} for (w, r, e) in raw_ex
        ]

    with open(path, "w", encoding="utf-8") as f:
        json.dump(doc, f, ensure_ascii=False, separators=(",", ":"))
    print(f"[OK] Enriched {filename}: {len(doc['characters'])} characters")


def main() -> None:
    kex = build_kanji_examples()
    enrich_pack("writing_hiragana.json", "hiragana", kex)
    enrich_pack("writing_katakana.json", "katakana", kex)
    enrich_pack("writing_kanji.json", "kanji", kex)


if __name__ == "__main__":
    main()
