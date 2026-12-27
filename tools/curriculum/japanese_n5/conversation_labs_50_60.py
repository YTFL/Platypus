#!/usr/bin/env python3
"""
Branching text-message Conversation Labs 50, 55, 60 (N5-NODE-50, 55, 60).
Strictly scoped to knowledge unlocked in preceding grammar nodes:
  - Lab 50: Nodes 01-49 (な-adj, が好き/嫌い/大好き, が欲しい & 〜たい, 上手/下手/分かる)
  - Lab 55: Nodes 01-54 (+ full て-form, 〜てください, action sequencing 〜て、〜)
  - Lab 60: Nodes 01-59 (+ 〜てもいい, 〜てはいけない, progressive & resultant 〜ている)

Each lab has 5 distinct, single-topic branching chats (10-12 interactive user
decision turns on every valid path, >=3 multi-correct branching turns, >=2 endings,
and diagnostic feedback on every wrong reply).
"""

from typing import Any, Dict, Optional

from common import (
    _kana_to_basic_romaji,
    build_conversation_lab_node,
    chat_turn,
    ja_to_kana,
    validate_romaji,
)

# Fallback map strictly for ALLOWED_KANJI words absent from common.py's table.
_EXTRA_KANA_MAP: Dict[str, str] = {
    "美術館": "びじゅつかん",
    "美術": "びじゅつ",
    "沖縄": "おきなわ",
    "お寺": "おてら",
    "寺": "てら",
    "昔": "むかし",
    "球": "たま",
    "磨いています": "みがいています",
    "磨いて": "みがいて",
    "磨きます": "みがきます",
    "磨きました": "みがきました",
    "曲": "きょく",
    "庭": "にわ",
    "疲れています": "つかれています",
    "疲れて": "つかれて",
    "疲れました": "つかれました",
    "履いています": "はいています",
    "履いて": "はいて",
    "履きます": "はきます",
    "履きました": "はきました",
    "席": "せき",
    "禁煙": "きんえん",
    "煙": "けむり",
    "品物": "しなもの",
    "失礼します": "しつれいします",
    "失礼しました": "しつれいしました",
    "失礼": "しつれい",
    "熱": "ねつ",
    "自分": "じぶん",
    "今週末": "こんしゅうまつ",
    "強い": "つよい",
    "一階": "いっかい",
    "止めました": "とめました",
    "止めて": "とめて",
    "借して": "かして",
    "乗りましょう": "のりましょう",
    "乗りて": "のりて",
    "歩いで": "あるいで",
    "消いて": "けいて",
    "消しましょう": "けしましょう",
    "貸しましょう": "かしましょう",
    "温かい": "あたたかい",
    "触りて": "さわりて",
    "座りて": "すわりて",
    "立ちて": "たちて",
    "走りて": "はしりて",
    "飲みて": "のみて",
    "読みて": "よみて",
    "聞き": "きき",
    "行きて": "いきて",
    "買いって": "かいって",
    "買いて": "かいて",
    "帰りて": "かえりて",
    "急ぎて": "いそぎて",
    "急いて": "いそいて",
    "泳ぎて": "およぎて",
    "遊びて": "あそびて",
    "待ちて": "まちて",
    "持ちて": "もちて",
    "持て": "もて",
    "書きて": "かきて",
    "書いで": "かいで",
    "働き": "はたらき",
    "入りて": "はいりて",
    "起きりて": "おきりて",
    "寝りて": "ねりて",
    "着りて": "きりて",
    "開けりて": "あけりて",
    "閉みて": "しみて",
    "教えりて": "おしえりて",
    "食べって": "たべって",
    "来りて": "こりて",
    "コピーりて": "こぴーりて",
    "話しください": "はなしください",
    "見る": "みる",
    "行く": "いく",
    "来る": "くる",
    "する": "する",
    "飲む": "のむ",
    "読む": "よむ",
    "書く": "かく",
    "聞く": "きく",
    "買う": "かう",
    "待つ": "まつ",
    "持つ": "もつ",
    "急ぐ": "いそぐ",
    "泳ぐ": "およぐ",
    "遊ぶ": "あそぶ",
    "帰る": "かえる",
    "乗る": "のる",
    "貸す": "かす",
    "消す": "けす",
    "話す": "はなす",
    "開ける": "あける",
    "閉める": "しめる",
    "教える": "おしえる",
    "食べる": "たべる",
    "起きる": "おきる",
    "寝る": "ねる",
    "着る": "きる",
    "立つ": "たつ",
    "座る": "すわる",
    "触る": "さわる",
    "走る": "はしる",
    "入る": "はいる",
    "撮る": "とる",
    "使う": "つかう",
    "吸う": "すう",
    "作る": "つくる",
    "洗う": "あらう",
    "歌う": "うたう",
    "住む": "すむ",
    "知る": "しる",
}
_EXTRA_KEYS_SORTED = sorted(_EXTRA_KANA_MAP.keys(), key=len, reverse=True)


def _to_kana(text: str) -> str:
    tmp = text
    for k in _EXTRA_KEYS_SORTED:
        if k in tmp:
            tmp = tmp.replace(k, _EXTRA_KANA_MAP[k])
    return ja_to_kana(tmp)


def _msg(
    text: str,
    translation: str,
    *,
    romaji: Optional[str] = None,
    sender: str = "partner",
) -> Dict[str, Any]:
    kana = _to_kana(text)
    rom = romaji if romaji is not None else _kana_to_basic_romaji(kana)
    validate_romaji(rom, context=f"chat_msg({text})")
    return {
        "sender": sender,
        "text": text,
        "kana": kana,
        "romaji": rom,
        "translation": translation,
    }


def _opt(
    opt_id: str,
    text: str,
    translation: str,
    quality: str,
    next_turn_id: Optional[str] = None,
    *,
    feedback: Optional[str] = None,
    branch_label: Optional[str] = None,
    romaji: Optional[str] = None,
) -> Dict[str, Any]:
    kana = _to_kana(text)
    rom = romaji if romaji is not None else _kana_to_basic_romaji(kana)
    validate_romaji(rom, context=f"chat_opt({text})")
    obj: Dict[str, Any] = {
        "id": opt_id,
        "text": text,
        "kana": kana,
        "romaji": rom,
        "translation": translation,
        "quality": quality,
        "next_turn_id": next_turn_id,
    }
    if feedback:
        obj["feedback"] = feedback
    if branch_label:
        obj["branch_label"] = branch_label
    return obj


def _chat(
    chat_id: str,
    topic: str,
    scenario: str,
    partner_name: str,
    partner_avatar: str,
    partner_role: str,
    turns: Dict[str, Dict[str, Any]],
    start_turn_id: str = "t1",
) -> Dict[str, Any]:
    return {
        "chat_id": chat_id,
        "topic": topic,
        "scenario": scenario,
        "partner_name": partner_name,
        "partner_avatar": partner_avatar,
        "partner_role": partner_role,
        "start_turn_id": start_turn_id,
        "turns": turns,
    }


# ===========================================================================
# LAB 50: Hobbies, Wishes & City Life (strictly Nodes 01-49)
# Grammar: な-adjectives, が好き/嫌い/大好き, が欲しい & 〜たい, 上手/下手/分かる
# NO て-form requests/sequencing, NO 〜てもいい/てはいけない/ている, NO ない-form!
# ===========================================================================


def _lab50_chat01_hometown() -> Dict[str, Any]:
    return _chat(
        "CHAT-N5-50-01",
        "Describing Your Hometown",
        "You and your classmate Yuki text in detail about your hometowns — atmosphere, convenience, famous food, nature, and visits.",
        "Yuki",
        "Y",
        "Classmate",
        {
            "t1": chat_turn(
                [
                    _msg("こんにちは！今、少しひまですか。", "Hi! Do you have a little free time right now?"),
                    _msg("スミスさんの町について聞きたいです。", "I want to ask about your hometown."),
                ],
                prompt="Greet Yuki and say you have time to chat about your town:",
                options=[
                    _opt("o1", "こんにちは！はい、ひまです。いいですよ。", "Hi! Yes, I'm free. Sure!", "correct", "t2", branch_label="Ready", feedback="Natural, polite opening using familiar expressions."),
                    _opt("o2", "こんにちは。はい、だいじょうぶです。何でも聞いてください。", "Hi. Yes, it's fine. Ask me anything.", "wrong", feedback="Avoid 〜てください here — polite request て-form comes later!"),
                    _opt("o3", "こんにちは。町について聞きますたいです。", "Wrong stem before たい.", "wrong", feedback="Drop ます before adding たい: 聞きます → 聞きたいです."),
                ],
            ),
            "t2": chat_turn(
                [_msg("ありがとうございます。スミスさんの町は静かですか、賑やかですか。", "Thank you. Is your town quiet or lively?")],
                prompt="Describe your town using a な-adjective before 町:",
                options=[
                    _opt("o1", "とても静かな町です。", "It is a very quiet town.", "correct", "t3_quiet", branch_label="Quiet town", feedback="Clean な-adjective modifying a noun: 静か + な + 町."),
                    _opt("o2", "とても賑やかな町です。", "It is a very lively town.", "correct", "t3_lively", branch_label="Lively town", feedback="Clean な-adjective modifying a noun: 賑やか + な + 町."),
                    _opt("o3", "とても静か町です。", "Missing な before the noun.", "wrong", feedback="な-adjectives MUST take な when directly modifying a noun: 静かな町です."),
                ],
            ),
            "t3_quiet": chat_turn(
                [_msg("静かな町、いいですね。小さい町ですか。", "A quiet town sounds nice. Is it a small town?")],
                prompt="Answer whether your town is big or small and mention if it is pretty/clean:",
                options=[
                    _opt("o1", "はい、小さいです。でも、とてもきれいです。", "Yes, it's small. But it's very pretty/clean.", "correct", "t4", branch_label="Small & pretty", feedback="Notice きれい ends in い but is a な-adjective (きれいです)."),
                    _opt("o2", "いいえ、小さいではありません。広いです。", "Uses では on an い-adjective.", "wrong", feedback="小さい is an い-adjective: negate it as 小さくないです."),
                    _opt("o3", "はい、とてもきれいではありませんです。", "Attaches です after ません.", "wrong", feedback="Never attach です to ではありません! Say きれいではありません."),
                ],
            ),
            "t3_lively": chat_turn(
                [_msg("賑やかな町ですか！人もたくさんいますか。", "A lively town! Are there lots of people too?")],
                prompt="Confirm there are lots of people and mention the atmosphere:",
                options=[
                    _opt("o1", "はい、人がたくさんいます。いつも賑やかです。", "Yes, there are lots of people. It's always lively.", "correct", "t4", branch_label="Many people", feedback="Natural existence verb います for people + 賑やかです."),
                    _opt("o2", "はい、人がたくさんあります。とても賑やかです。", "Uses あります for people.", "wrong", feedback="Use います for animate beings (people/animals), not あります."),
                    _opt("o3", "はい、町は賑やかじゃありません。人が多いです。", "Contradicts the answer.", "wrong", feedback="Since you said it's lively, stay affirmative: 賑やかです."),
                ],
            ),
            "t4": chat_turn(
                [_msg("そうですか！町は便利ですか。駅やバスはどうですか。", "I see! Is the town convenient? How are the station and buses?")],
                prompt="Describe the town's convenience (駅, バス, 店):",
                options=[
                    _opt("o1", "はい、とても便利です。駅が近いです。", "Yes, it's very convenient. The station is close.", "correct", "t5_conv", branch_label="Convenient", feedback="Clean な-adjective 便利です with い-adjective 近いです."),
                    _opt("o2", "あまり便利ではありません。駅が遠いです。", "It's not very convenient. The station is far.", "correct", "t5_inconv", branch_label="Not convenient", feedback="Exact negative of a な-adjective: 便利ではありません."),
                    _opt("o3", "あまり便利くないです。駅が遠いです。", "Conjugates な-adj like い-adj.", "wrong", feedback="便利 is a な-adjective! Negate it as 便利ではありません (or じゃありません)."),
                ],
            ),
            "t5_conv": chat_turn(
                [_msg("駅が近いのはいいですね。便利な町が大好きです。", "Having a close station is nice. I love convenient towns.")],
                prompt="Agree and mention nearby shops or cafes:",
                options=[
                    _opt("o1", "私もです。駅の近くにスーパーやカフェがたくさんあります。", "Me too. There are many supermarkets and cafes near the station.", "correct", "t6", branch_label="Shops nearby", feedback="Great use of や for non-exhaustive examples + あります."),
                    _opt("o2", "私もです。駅の近くでスーパーやカフェがたくさんあります。", "Uses で for existence.", "wrong", feedback="Existence (あります/います) takes に, not で: 駅の近くに〜あります."),
                    _opt("o3", "私も便利な町を大好きです。", "Uses を with 大好き.", "wrong", feedback="大好き takes が, never を: 便利な町が大好きです."),
                ],
            ),
            "t5_inconv": chat_turn(
                [_msg("駅が遠いですか。バスや自転車で行きますか。", "The station is far? Do you go by bus or bicycle?")],
                prompt="Explain how you get around in town:",
                options=[
                    _opt("o1", "はい、よく自転車やバスで駅へ行きます。", "Yes, I often go to the station by bicycle or bus.", "correct", "t6", branch_label="Bike/bus", feedback="Clean transport particle で + destination へ."),
                    _opt("o2", "はい、自転車に行きます。とても遠いです。", "Uses に for vehicle.", "wrong", feedback="Transport means take で (自転車で), not に."),
                    _opt("o3", "いいえ、車で行きたいではないです。", "Wrong negation of 〜たい.", "wrong", feedback="〜たい conjugates like an い-adjective: 行きたくないです."),
                ],
            ),
            "t6": chat_turn(
                [_msg("町の近くにきれいな山や海がありますか。", "Are there pretty mountains or a sea near your town?")],
                prompt="Use きれいな to describe a river, sea, mountain, or park:",
                options=[
                    _opt("o1", "はい、きれいな川と大きい公園があります。", "Yes, there is a pretty river and a big park.", "correct", "t7", branch_label="River & park", feedback="Perfect! きれい takes な before a noun (きれいな川)."),
                    _opt("o2", "はい、きれい川があります。とても有名です。", "Missing な after きれい.", "wrong", feedback="Watch out for the exception! きれい is a な-adjective: say きれいな川."),
                    _opt("o3", "はい、きれいな海がいます。", "Uses います for sea.", "wrong", feedback="Sea is inanimate, so use あります: 海があります."),
                ],
            ),
            "t7": chat_turn(
                [_msg("いいですね！その町で有名な食べ物は何ですか。", "That sounds nice! What is a famous food in that town?")],
                prompt="Tell Yuki about a famous local food (use 有名な or 有名です):",
                options=[
                    _opt("o1", "有名な食べ物はラーメンです。とても美味しいです。", "The famous food is ramen. It is very delicious.", "correct", "t8_ramen", branch_label="Famous ramen", feedback="Clean な-adjective 有名な + natural two-sentence follow-up."),
                    _opt("o2", "有名な魚料理があります。夏によく食べます。", "There is a famous fish dish. People often eat it in summer.", "correct", "t8_fish", branch_label="Famous fish", feedback="Natural use of 有名な + seasonal detail."),
                    _opt("o3", "有名食べ物はラーメンです。とても安いです。", "Missing な after 有名.", "wrong", feedback="有名 is a な-adjective: say 有名な食べ物."),
                ],
            ),
            "t8_ramen": chat_turn(
                [_msg("ラーメンですか！私、ラーメンが大好きです。食べたいです。", "Ramen! I love ramen. I want to eat it.")],
                prompt="React warmly about the ramen shop in your town:",
                options=[
                    _opt("o1", "駅の前に有名な店があります。いつも賑やかです。", "There is a famous shop in front of the station. It's always lively.", "correct", "t9", branch_label="Station shop", feedback="Spatial position 前 に + あります + な-adjective 賑やかです."),
                    _opt("o2", "私もラーメンを大好きです。店の前は静かです。", "Uses を with 大好き.", "wrong", feedback="好き / 大好き always take が: ラーメンが大好きです."),
                    _opt("o3", "その店は有名ではありませんでした。昨日行きました。", "Contradicts that it's famous.", "wrong", feedback="Stick to the story — it's a famous ramen shop: 有名です."),
                ],
            ),
            "t8_fish": chat_turn(
                [_msg("魚料理ですか！いいですね。私は魚が好きです。", "A fish dish! Sounds great. I like fish.")],
                prompt="Mention where to eat it and how good it is:",
                options=[
                    _opt("o1", "海の近くのレストランが有名です。冬も美味しいです。", "A restaurant near the sea is famous. It's delicious in winter too.", "correct", "t9", branch_label="Sea restaurant", feedback="Natural spatial phrase + 有名です + seasonal note."),
                    _opt("o2", "魚料理は美味しいくないです。でも好きです。", "Wrong い-adj negative.", "wrong", feedback="Negate い-adjectives as 美味しくないです."),
                    _opt("o3", "私も魚を好きです。海が近いです。", "Uses を with 好き.", "wrong", feedback="好き takes が, never を: 魚が好きです."),
                ],
            ),
            "t9": chat_turn(
                [_msg("スミスさんの町は昔も賑やかでしたか。", "Was your town lively in the past too?")],
                prompt="Use the past tense of a な-adjective (〜でした / 〜ではありませんでした):",
                options=[
                    _opt("o1", "いいえ、昔は静かでした。あまり賑やかではありませんでした。", "No, it was quiet in the past. It wasn't very lively.", "correct", "t10", branch_label="Used to be quiet", feedback="Exact past affirmative (静かでした) and past negative (ではありませんでした)!"),
                    _opt("o2", "いいえ、昔は静かかったです。", "Conjugates な-adj with かった.", "wrong", feedback="静か is a な-adjective! Past tense is 静かでした, NOT 静かかったです."),
                    _opt("o3", "はい、昔はとても有名くなかったです。", "Wrong past negative form.", "wrong", feedback="有名 is a な-adjective: past negative is 有名ではありませんでした."),
                ],
            ),
            "t10": chat_turn(
                [_msg("そうですか！こんど、スミスさんの町へ行きたいです。", "I see! I want to go to your town sometime.")],
                prompt="Respond warmly about Yuki visiting your town:",
                options=[
                    _opt("o1", "ぜひ！きれいな所がたくさんあります。いっしょにラーメンを食べたいです。", "Yes! There are many pretty places. I want to eat ramen together.", "correct", "end_a", branch_label="Visit & food", feedback="Natural wrap-up using きれいな and 〜たいです!"),
                    _opt("o2", "はい、いいですよ。冬は寒いですが、静かです。私は町が好きです。", "Sure! Winter is cold, but it's quiet. I like my town.", "correct", "end_b", branch_label="Winter charm", feedback="Natural wrap-up tying season, な-adj, and 好き together."),
                    _opt("o3", "ぜひ！町でラーメンを食べますたいです。", "Leaves ます before たい.", "wrong", feedback="Drop ます before adding たい: 食べます → 食べたいです."),
                ],
            ),
            "end_a": chat_turn(
                [
                    _msg("うれしいです！きれいな所もラーメンも楽しみです。", "I'm happy! I'm looking forward to the pretty places and the ramen."),
                    _msg("今日はありがとうございました！", "Thank you for today!"),
                ],
                is_end=True,
                end_summary="You described a hometown smoothly using な-adjectives, past forms, 好き/大好き, and 〜たい!",
            ),
            "end_b": chat_turn(
                [
                    _msg("静かな冬の町もいいですね！また話しましょう。", "A quiet winter town sounds nice too! Let's talk again."),
                    _msg("ありがとうございました！", "Thank you!"),
                ],
                is_end=True,
                end_summary="Natural full-arc hometown conversation using な-adjectives cleanly!",
            ),
        },
    )


def _lab50_chat02_favorites() -> Dict[str, Any]:
    return _chat(
        "CHAT-N5-50-02",
        "Food & Sports Favorites",
        "Ken texts you to swap favorite and disliked foods, drinks, and sports, leading to a weekend plan.",
        "Ken",
        "K",
        "Friend",
        {
            "t1": chat_turn(
                [
                    _msg("おはよう！スミスさんは元気ですか。", "Good morning! Are you doing well, Smith?"),
                    _msg("今日は休みですね。", "Today is a day off, right?"),
                ],
                prompt="Reply that you are doing well (元気です) and ask Ken back:",
                options=[
                    _opt("o1", "はい、元気です。ケンさんも元気ですか。", "Yes, I'm well. Are you well too, Ken?", "correct", "t2", branch_label="Polite check", feedback="Natural greeting using 元気です and も."),
                    _opt("o2", "はい、元気なです。ケンさんは？", "Adds な before です.", "wrong", feedback="Never put な right before です! Say 元気です."),
                    _opt("o3", "いいえ、私は元気が好きです。", "Nonsense pairing.", "wrong", feedback="Answer about your health with 元気です / あまり元気ではありません."),
                ],
            ),
            "t2": chat_turn(
                [_msg("はい、元気です！どんな食べ物が好きですか。", "Yes, I'm well! What kind of food do you like?")],
                prompt="Answer what food you like or love (use が好き / が大好き):",
                options=[
                    _opt("o1", "カレーとラーメンが大好きです。", "I love curry and ramen.", "correct", "t3_noodle", branch_label="Curry & ramen", feedback="Clean が大好きです with と."),
                    _opt("o2", "野菜と魚料理が好きです。", "I like vegetables and fish dishes.", "correct", "t3_fish", branch_label="Fish & veg", feedback="Natural use of が好きです."),
                    _opt("o3", "カレーとラーメンを大好きです。", "Uses を with 大好き.", "wrong", feedback="好き/大好き take が, never を!"),
                ],
            ),
            "t3_noodle": chat_turn(
                [_msg("カレーもラーメンも美味しいですね！自分で料理しますか。", "Both curry and ramen are delicious! Do you cook yourself?")],
                prompt="Tell Ken whether you like cooking and how good you are at it:",
                options=[
                    _opt("o1", "はい、料理が好きです。でも、あまり上手ではありません。", "Yes, I like cooking. But I'm not very good at it.", "correct", "t4", branch_label="Like, not skilled", feedback="Nice contrast: 好きです + あまり上手ではありません!"),
                    _opt("o2", "はい、料理を好きです。とても上手です。", "Uses を with 好き.", "wrong", feedback="Use が with 好き: 料理が好きです."),
                    _opt("o3", "いいえ、料理が上手くないです。", "Conjugates 上手 like い-adj.", "wrong", feedback="上手 is a な-adjective! Negate it as 上手ではありません."),
                ],
            ),
            "t3_fish": chat_turn(
                [_msg("へえ、いいですね！魚料理は上手ですか。", "Oh, nice! Are you good at fish dishes?")],
                prompt="Answer about your cooking skill honestly:",
                options=[
                    _opt("o1", "いいえ、料理が下手です。でも、食べ物が大好きです。", "No, I'm bad at cooking. But I love food.", "correct", "t4", branch_label="Honest & humble", feedback="Clean が下手です + 食べ物が大好きです!"),
                    _opt("o2", "いいえ、料理はあまり上手くないです。", "Wrong negation for 上手.", "wrong", feedback="上手 is a な-adjective: say 上手ではありません."),
                    _opt("o3", "いいえ、料理が下手なです。", "Adds な before です.", "wrong", feedback="Never place な directly before です! Say 下手です."),
                ],
            ),
            "t4": chat_turn(
                [_msg("そうですか。嫌いな食べ物はありますか。", "I see. Is there any food you dislike?")],
                prompt="Say a food you dislike using が嫌いです (or say you have none):",
                options=[
                    _opt("o1", "はい、野菜が少し嫌いです。肉が好きです。", "Yes, I dislike vegetables a little. I like meat.", "correct", "t5_dislike", branch_label="Dislike veg", feedback="Clean が嫌いです contrasted with が好きです."),
                    _opt("o2", "いいえ、嫌いな食べ物はありません。何でも好きです。", "No, there's no food I dislike. I like anything.", "correct", "t5_all", branch_label="Like everything", feedback="Exact noun modifier: 嫌いな食べ物!"),
                    _opt("o3", "はい、あまり野菜が嫌いです。", "Pairs あまり with affirmative.", "wrong", feedback="Always pair あまり with a NEGATIVE verb or adjective: あまり好きではありません."),
                ],
            ),
            "t5_dislike": chat_turn(
                [_msg("分かります！私はあまり野菜が好きではありません。飲み物はどうですか。", "I understand! I don't like veggies much either. What about drinks?")],
                prompt="Share your favorite drink (coffee, tea, juice, milk):",
                options=[
                    _opt("o1", "コーヒーが大好きです。毎朝飲みます。", "I love coffee. I drink it every morning.", "correct", "t6", branch_label="Coffee fan", feedback="Natural pairing of が大好きです + daily habit 毎朝飲みます."),
                    _opt("o2", "ジュースを好きです。毎日飲みます。", "Uses を with 好き.", "wrong", feedback="好き takes が: ジュースが好きです."),
                    _opt("o3", "お茶は嫌いではありませんが、嫌いです。", "Contradictory logic.", "wrong", feedback="Keep your preference consistent!"),
                ],
            ),
            "t5_all": chat_turn(
                [_msg("すごいですね！どんな飲み物が好きですか。", "Awesome! What kind of drinks do you like?")],
                prompt="Share a favorite drink and one you drink less:",
                options=[
                    _opt("o1", "お茶とジュースが好きです。ミルクはあまり好きではありません。", "I like tea and juice. I don't like milk very much.", "correct", "t6", branch_label="Tea & juice", feedback="Spot-on あまり + negative な-adjective 好きではありません!"),
                    _opt("o2", "お茶とジュースが好きです。ミルクは好きくないです。", "Wrong negation of 好き.", "wrong", feedback="好き is a な-adjective: say 好きではありません."),
                    _opt("o3", "ミルクは飲みますたくないです。", "Leaves ます before たくない.", "wrong", feedback="Drop ます before adding たくない: 飲みたくないです."),
                ],
            ),
            "t6": chat_turn(
                [_msg("私もお茶が好きです！スポーツはどうですか。好きですか。", "I like tea too! What about sports? Do you like them?")],
                prompt="Say you like sports and name one (サッカー / テニス):",
                options=[
                    _opt("o1", "はい、スポーツが大好きです。サッカーが好きです。", "Yes, I love sports. I like soccer.", "correct", "t7_soccer", branch_label="Soccer", feedback="Clear が大好きです + specific sport."),
                    _opt("o2", "はい、スポーツが好きです。よくテニスをします。", "Yes, I like sports. I often play tennis.", "correct", "t7_tennis", branch_label="Tennis", feedback="Clean が好きです + habit."),
                    _opt("o3", "はい、スポーツは嫌い。サッカーを好きです。", "Contradicts & uses を with 好き.", "wrong", feedback="Keep polite です and use が with 好き: サッカーが好きです."),
                ],
            ),
            "t7_soccer": chat_turn(
                [_msg("サッカー、いいですね！スミスさんはサッカーが上手ですか。", "Soccer, nice! Are you good at soccer, Smith?")],
                prompt="Answer honestly about your soccer skill (上手 / 下手 / 好き):",
                options=[
                    _opt("o1", "いいえ、下手です。でも、サッカーが大好きです。", "No, I'm not good at it. But I love soccer.", "correct", "t8", branch_label="Love to watch", feedback="Natural contrast using 下手です and が大好きです."),
                    _opt("o2", "はい、少し上手です。毎週日曜日にします。", "Yes, I'm a little good at it. I play every Sunday.", "correct", "t8", branch_label="Play Sundays", feedback="Clean 上手です + weekly schedule."),
                    _opt("o3", "いいえ、上手くないです。", "Wrong negation for 上手.", "wrong", feedback="上手 is a な-adjective: say 上手ではありません."),
                ],
            ),
            "t7_tennis": chat_turn(
                [_msg("テニスですか！私も好きです。スミスさんは上手ですか。", "Tennis! I like it too. Are you good at it, Smith?")],
                prompt="Respond about your tennis level:",
                options=[
                    _opt("o1", "はい、少し上手です。ケンさんはもっと上手ですか。", "Yes, I'm a bit good. Are you even better, Ken?", "correct", "t8", branch_label="Ask Ken", feedback="Polite 上手です and friendly question back."),
                    _opt("o2", "いいえ、下手です。でも、楽しいです。", "No, I'm not good. But it's fun.", "correct", "t8", branch_label="Fun anyway", feedback="Great pair: 下手です (な-adj) and 楽しいです (い-adj)."),
                    _opt("o3", "いいえ、上手くないです。楽しいです。", "Wrong negation of 上手.", "wrong", feedback="Negate 上手 as 上手ではありません (or say 下手です)."),
                ],
            ),
            "t8": chat_turn(
                [_msg("私は今、新しいスポーツをしたいです。スミスさんは？", "I want to try a new sport right now. How about you, Smith?")],
                prompt="Say what sport or activity you want to do (〜たいです):",
                options=[
                    _opt("o1", "私もテニスをしたいです。日曜日にやりたいです。", "I want to play tennis too. I want to do it on Sunday.", "correct", "t9", branch_label="Sunday tennis", feedback="Clean V-stem + たいです!"),
                    _opt("o2", "私は今、泳ぐたいです。", "Wrong stem for 〜たい.", "wrong", feedback="Attach 〜たい to the ます-stem (泳ぎます → 泳ぎたい), NOT dictionary form!"),
                    _opt("o3", "私は公園でサッカーをしたいではありません。", "Wrong negation of 〜たい.", "wrong", feedback="Negate 〜たい like an い-adjective: したくないです."),
                ],
            ),
            "t9": chat_turn(
                [_msg("いいですね！あと、今、スポーツの靴が欲しいですか。", "Nice! Also, do you want sports shoes right now?")],
                prompt="Answer with 〜が欲しいです or 〜は欲しくないです:",
                options=[
                    _opt("o1", "はい、新しい靴が欲しいです。", "Yes, I want new shoes.", "correct", "t10", branch_label="Want shoes", feedback="Exact object desire pattern: [N] が欲しいです!"),
                    _opt("o2", "いいえ、靴は欲しくありません。でも、新しいバッグが欲しいです。", "No, I don't want shoes. But I want a new bag.", "correct", "t10", branch_label="Want a bag", feedback="Great negative + positive 欲しい contrast!"),
                    _opt("o3", "はい、新しい靴を欲しいです。", "Uses を with 欲しい.", "wrong", feedback="欲しい takes が, never を: 新しい靴が欲しいです."),
                ],
            ),
            "t10": chat_turn(
                [_msg("こんどの日曜日にいっしょに買い物に行きたいですか。", "Do you want to go shopping together this Sunday?")],
                prompt="Accept warmly and wrap up the food/sports chat:",
                options=[
                    _opt("o1", "はい、ぜひ行きたいです！お昼にラーメンも食べたいです。", "Yes, I definitely want to go! I want to eat ramen for lunch too.", "correct", "end_a", branch_label="Shop + ramen", feedback="Smooth callback to the start of the chat using 〜たいです!"),
                    _opt("o2", "はい、行きたいです！そのあとカフェでコーヒーを飲みたいです。", "Yes, I want to go! After that I want to drink coffee at a cafe.", "correct", "end_b", branch_label="Shop + coffee", feedback="Natural wrap-up chaining two desires cleanly."),
                    _opt("o3", "はい、行くたいです！", "Wrong stem for 〜たい.", "wrong", feedback="Use the ます-stem: 行きます → 行きたいです."),
                ],
            ),
            "end_a": chat_turn(
                [
                    _msg("わあ、楽しみですね！日曜日に会いましょう。", "Wow, I'm excited! See you Sunday."),
                    _msg("またね！", "See you!"),
                ],
                is_end=True,
                end_summary="You swapped food and sports tastes, skills, and wishes using が好き・嫌い・上手・欲しい・たい!",
            ),
            "end_b": chat_turn(
                [
                    _msg("カフェ、いいですね！美味しいコーヒーが飲みたいです。", "A cafe sounds great! I want to drink good coffee."),
                    _msg("日曜日に！", "See you Sunday!"),
                ],
                is_end=True,
                end_summary="Great continuous conversation from greetings to weekend plans!",
            ),
        },
    )


def _lab50_chat03_dream_trip() -> Dict[str, Any]:
    return _chat(
        "CHAT-N5-50-03",
        "Planning a Dream Trip",
        "You and Maria dream up a trip inside Japan — choosing between Kyoto and Okinawa, what to see, eat, photograph, and buy.",
        "Maria",
        "M",
        "Travel buddy",
        {
            "t1": chat_turn(
                [
                    _msg("こんにちは！来年の休みに旅行をしたいです。", "Hi! I want to take a trip on next year's holiday."),
                    _msg("スミスさんはどこへ行きたいですか。", "Where do you want to go, Smith?"),
                ],
                prompt="Pick Kyoto (京都) or Okinawa (沖縄) using 〜たいです:",
                options=[
                    _opt("o1", "京都へ行きたいです。", "I want to go to Kyoto.", "correct", "t2_kyoto", branch_label="Kyoto", feedback="Clean destination へ + 行きたいです!"),
                    _opt("o2", "沖縄へ行きたいです。", "I want to go to Okinawa.", "correct", "t2_okinawa", branch_label="Okinawa", feedback="Clean destination へ + 行きたいです!"),
                    _opt("o3", "京都へ行くたいです。", "Wrong stem before たい.", "wrong", feedback="Drop ます from 行きます → 行きたいです."),
                ],
            ),
            "t2_kyoto": chat_turn(
                [_msg("京都、いいですね！有名なお寺がたくさんありますね。", "Kyoto is nice! There are many famous temples.")],
                prompt="Say what you want to see in Kyoto:",
                options=[
                    _opt("o1", "はい、有名なお寺ときれいな花を見たいです。", "Yes, I want to see famous temples and pretty flowers.", "correct", "t3_kyoto", branch_label="Temples & flowers", feedback="Two な-adjectives (有名な, きれいな) + 見たいです!"),
                    _opt("o2", "はい、有名お寺を見たいです。", "Missing な after 有名.", "wrong", feedback="有名 is a な-adjective: say 有名なお寺."),
                    _opt("o3", "はい、お寺を見たかったです。", "Past tense instead of current wish.", "wrong", feedback="For a future dream trip, use non-past 見たいです."),
                ],
            ),
            "t2_okinawa": chat_turn(
                [_msg("沖縄、いいですね！海がとてもきれいですね。", "Okinawa is nice! The sea is very pretty.")],
                prompt="Say what you want to do at the sea in Okinawa:",
                options=[
                    _opt("o1", "はい、きれいな海で泳ぎたいです。", "Yes, I want to swim in the pretty sea.", "correct", "t3_okinawa", branch_label="Swim", feedback="Clean きれいな海 + 泳ぎます → 泳ぎたいです!"),
                    _opt("o2", "はい、きれい海で泳ぐたいです。", "Missing な + wrong たい stem.", "wrong", feedback="Say きれいな海 and use ます-stem: 泳ぎたいです."),
                    _opt("o3", "いいえ、海で泳ぎたいではないです。", "Wrong negation of たい.", "wrong", feedback="Negate たい like an い-adjective: 泳ぎたくないです."),
                ],
            ),
            "t3_kyoto": chat_turn(
                [_msg("きれいですね！昔からの静かな町も好きですか。", "How pretty! Do you also like old quiet towns?")],
                prompt="Confirm using 静かな and 好きです:",
                options=[
                    _opt("o1", "はい、静かな町が大好きです。たくさん写真を撮りたいです。", "Yes, I love quiet towns. I want to take lots of photos.", "correct", "t4", branch_label="Love quiet towns", feedback="Clean 静かな町が大好きです + 撮りたいです!"),
                    _opt("o2", "はい、静かな町を大好きです。", "Uses を with 大好き.", "wrong", feedback="好き/大好き take が, never を."),
                    _opt("o3", "はい、写真を撮りたくなかったです。", "Past negative contradicts context.", "wrong", feedback="Use non-past 撮りたいです for what you want to do."),
                ],
            ),
            "t3_okinawa": chat_turn(
                [_msg("私も泳ぎたいです！沖縄の天気はどうですか。", "I want to swim too! How is Okinawa's weather?")],
                prompt="Talk about the weather and skies:",
                options=[
                    _opt("o1", "夏は暑いですが、空がきれいです。私は夏が大好きです。", "Summer is hot, but the sky is pretty. I love summer.", "correct", "t4", branch_label="Summer sky", feedback="Natural contrast of い-adj (暑い) and な-adj (きれい)."),
                    _opt("o2", "冬は寒いではありません。とてもいいです。", "Wrong negation of 寒い.", "wrong", feedback="Negate い-adjectives with 〜くないです: 寒くないです."),
                    _opt("o3", "空はきれいではありませんが、嫌いです。", "Logic mismatch.", "wrong", feedback="Keep the description positive and consistent."),
                ],
            ),
            "t4": chat_turn(
                [_msg("旅行の食べ物も大事ですね！どんな食べ物を食べたいですか。", "Trip food is important too! What kind of food do you want to eat?")],
                prompt="Name foods you want to eat during the trip:",
                options=[
                    _opt("o1", "有名な料理や美味しい魚を食べたいです。", "I want to eat famous dishes and delicious fish.", "correct", "t5", branch_label="Local dishes", feedback="Clean や list + 〜たいです."),
                    _opt("o2", "美味しい食べ物と飲み物も大好きです。", "I love delicious food and drinks too.", "correct", "t5", branch_label="Love local food", feedback="Natural preference using が大好きです!"),
                    _opt("o3", "美味しい魚を食べますたいです。", "Leaves ます in front of たい.", "wrong", feedback="Drop ます before adding たい: 食べます → 食べたいです."),
                ],
            ),
            "t5": chat_turn(
                [_msg("ケーキや果物も好きですか。", "Do you like cake and fruit too?")],
                prompt="Answer with 好き / あまり好きではありません / 食べたい:",
                options=[
                    _opt("o1", "はい、ケーキと果物が大好きです。カフェでも食べたいです。", "Yes, I love cake and fruit. I want to eat them at a cafe too.", "correct", "t6", branch_label="Love sweets", feedback="Natural preference + place で + 〜たいです."),
                    _opt("o2", "あまり好きではありません。でも、美味しいお茶が飲みたいです。", "I don't like them very much. But I want to drink good tea.", "correct", "t6", branch_label="Prefer tea", feedback="Clean あまり + negative な-adj!"),
                    _opt("o3", "あまり好きくないです。", "Wrong negation of 好き.", "wrong", feedback="好き is a な-adjective: say 好きではありません."),
                ],
            ),
            "t6": chat_turn(
                [_msg("旅行でカメラが欲しいですか。", "Do you want a camera for the trip?")],
                prompt="Use 〜が欲しいです or 〜は欲しくないです:",
                options=[
                    _opt("o1", "はい、新しいカメラが欲しいです。きれいな写真を撮りたいです。", "Yes, I want a new camera. I want to take pretty photos.", "correct", "t7", branch_label="Want camera", feedback="Great pair of 欲しい (noun) and 〜たい (verb)!"),
                    _opt("o2", "いいえ、カメラは欲しくないです。スマホで撮りたいです。", "No, I don't want a camera. I want to take photos with my phone.", "correct", "t7", branch_label="Use phone", feedback="Instrumental で with スマホ + 〜たいです!"),
                    _opt("o3", "はい、新しいカメラを欲しいです。", "Uses を with 欲しい.", "wrong", feedback="欲しい takes が: カメラが欲しいです."),
                ],
            ),
            "t7": chat_turn(
                [_msg("買い物は好きですか。何を買いたいですか。", "Do you like shopping? What do you want to buy?")],
                prompt="Tell Maria what you want to buy (use 〜たいです):",
                options=[
                    _opt("o1", "買い物が好きです。家族に食べ物やシャツを買いたいです。", "I like shopping. I want to buy food and shirts for my family.", "correct", "t8_shop", branch_label="Gifts for family", feedback="Clear が好き + や list + 買いたいです."),
                    _opt("o2", "あまり買い物は好きではありません。少しだけ絵を買いたいです。", "I don't like shopping much. I just want to buy a picture.", "correct", "t8_art", branch_label="Buy a picture", feedback="Clean あまり + negative + 買いたいです!"),
                    _opt("o3", "家族にシャツを買いませんたいです。", "Cannot attach たい to negative.", "wrong", feedback="Use the affirmative ます-stem: 買います → 買いたいです."),
                ],
            ),
            "t8_shop": chat_turn(
                [_msg("優しいですね！家族は何が好きですか。", "That's kind! What does your family like?")],
                prompt="Share what your family likes (use が好き / が大好き):",
                options=[
                    _opt("o1", "母はきれいな花とお茶が好きです。父は魚が好きです。", "My mom likes pretty flowers and tea. My dad likes fish.", "correct", "t9", branch_label="Mom & dad", feedback="Clean family nouns + が好きです!"),
                    _opt("o2", "母はきれいな花を好きです。", "Uses を with 好き.", "wrong", feedback="Use が with 好き: 花が好きです."),
                    _opt("o3", "父は美味しい魚が欲しいでした。", "Unnatural past tense.", "wrong", feedback="Say 好きです for general tastes."),
                ],
            ),
            "t8_art": chat_turn(
                [_msg("絵ですか！いいですね。有名な絵が欲しいですか。", "A picture! Nice. Do you want a famous picture?")],
                prompt="Describe the kind of picture you want:",
                options=[
                    _opt("o1", "はい、静かな山や海の絵が欲しいです。", "Yes, I want a picture of a quiet mountain or sea.", "correct", "t9", branch_label="Scenic art", feedback="Clean 静かな + や + が欲しいです!"),
                    _opt("o2", "はい、小さいな絵が欲しいです。", "Adds な to い-adjective.", "wrong", feedback="小さい is an い-adjective: say 小さい絵 (no な)."),
                    _opt("o3", "いいえ、高い絵は欲しくないではありません。", "Double negation error.", "wrong", feedback="Just say 欲しくないです."),
                ],
            ),
            "t9": chat_turn(
                [_msg("ホテルはどこがいいですか。駅の近くがいいですか。", "Where is good for the hotel? Is near the station good?")],
                prompt="State your hotel preference (convenient / quiet / cheap):",
                options=[
                    _opt("o1", "駅の近くは便利です。でも、静かなホテルがいいです。", "Near the station is convenient. But a quiet hotel is good.", "correct", "t10", branch_label="Quiet hotel", feedback="Great contrast with 便利です and 静かなホテル!"),
                    _opt("o2", "はい、便利なホテルが欲しいです。", "Yes, I want a convenient hotel.", "wrong", feedback="欲しい is for owning items — for staying at a hotel, say 便利なホテルがいいです."),
                    _opt("o3", "いいえ、高いホテルはいいではないです。", "Wrong negation of いい.", "wrong", feedback="いい negates irregularly as よくないです."),
                ],
            ),
            "t10": chat_turn(
                [_msg("電車と飛行機、何で行きたいですか。", "How do you want to travel — train or plane?")],
                prompt="Say how you want to go (電車で / 飛行機で + 行きたいです):",
                options=[
                    _opt("o1", "電車で行きたいです。山や町を見たいです。", "I want to go by train. I want to see the mountains and towns.", "correct", "t11", branch_label="By train", feedback="Clean vehicle で + 行きたいです!"),
                    _opt("o2", "飛行機で行きたいです。とても便利です。", "I want to go by plane. It is very convenient.", "correct", "t11", branch_label="By plane", feedback="Clean vehicle で + 便利です!"),
                    _opt("o3", "電車に行きたいです。", "Uses に for vehicle.", "wrong", feedback="Transport means take で: 電車で行きたいです."),
                ],
            ),
            "t11": chat_turn(
                [_msg("計画が楽しいですね！いつ行きたいですか。", "Planning is fun! When do you want to go?")],
                prompt="Pick a month and wrap up:",
                options=[
                    _opt("o1", "八月に行きたいです。とても楽しみです！", "I want to go in August. I'm really looking forward to it!", "correct", "end_a", branch_label="August", feedback="Clean month に + 行きたいです!"),
                    _opt("o2", "四月に行きたいです。きれいな花を見たいです！", "I want to go in April. I want to see pretty flowers!", "correct", "end_b", branch_label="April", feedback="Natural wrap-up tying season, きれいな, and 〜たいです together!"),
                    _opt("o3", "十一月に行きますたいです。", "Leaves ます before たい.", "wrong", feedback="Drop ます: 行きます → 行きたいです."),
                ],
            ),
            "end_a": chat_turn(
                [
                    _msg("いいですね！いい旅行ですね。", "Sounds great! It will be a great trip."),
                    _msg("また話しましょう！", "Let's talk again!"),
                ],
                is_end=True,
                end_summary="You planned a whole dream trip using たい, 欲しい, な-adjectives, and preferences!",
            ),
            "end_b": chat_turn(
                [
                    _msg("四月の花は本当にきれいですね！楽しみです。", "April flowers are really pretty! I can't wait."),
                    _msg("ありがとうございます！", "Thank you!"),
                ],
                is_end=True,
                end_summary="Great Kyoto/Okinawa planning chat strictly within Nodes 01-49!",
            ),
        },
    )


def _lab50_chat04_skills() -> Dict[str, Any]:
    return _chat(
        "CHAT-N5-50-04",
        "Skills & Study Goals",
        "You text Tanaka-sensei about your Japanese, kanji, singing, and study goals — staying focused on ability and comprehension.",
        "Tanaka-sensei",
        "田",
        "Teacher",
        {
            "t1": chat_turn(
                [
                    _msg("スミスさん、こんにちは。毎日元気ですか。", "Hello, Smith. Are you doing well every day?"),
                    _msg("日本語の勉強はどうですか。", "How are your Japanese studies going?"),
                ],
                prompt="Answer Tanaka-sensei about how Japanese study is going:",
                options=[
                    _opt("o1", "こんにちは、先生。とても楽しいです。でも、少し難しいです。", "Hello, sensei. It's very fun. But a little difficult.", "correct", "t2", branch_label="Fun & hard", feedback="Nice contrast of い-adjectives: 楽しいです and 難しいです."),
                    _opt("o2", "こんにちは、先生。日本語が上手ではありませんが、好きです。", "Hello, sensei. I'm not good at Japanese, but I like it.", "correct", "t2", branch_label="Humble & keen", feedback="Clean 上手ではありません + が好きです!"),
                    _opt("o3", "こんにちは。日本語は難しいではありません。", "Wrong negation of 難しい.", "wrong", feedback="難しい is an い-adjective: say 難しくないです."),
                ],
            ),
            "t2": chat_turn(
                [_msg("そうですね。日本語が分かりますか。", "I see. Do you understand Japanese?")],
                prompt="Answer with 分かります / 少し分かります / あまり分かりません:",
                options=[
                    _opt("o1", "はい、少し分かります。でも、まだ難しいです。", "Yes, I understand a little. But it's still difficult.", "correct", "t3_little", branch_label="A little", feedback="Exact particle が with 分かります!"),
                    _opt("o2", "いいえ、あまり分かりません。", "No, I don't understand very well.", "correct", "t3_hard", branch_label="Not much", feedback="Clean あまり + negative 分かりません!"),
                    _opt("o3", "はい、日本語を少し分かります。", "Uses を with 分かります.", "wrong", feedback="分かります takes が, NEVER を: 日本語が分かります."),
                ],
            ),
            "t3_little": chat_turn(
                [_msg("いいですよ！話すことと聞くことと、どちらが上手ですか。", "Good! Are you better at speaking or listening?")],
                prompt="Respond about your speaking vs listening:",
                options=[
                    _opt("o1", "聞くことが好きです。でも、話すことはまだ下手です。", "I like listening. But my speaking is still poor.", "correct", "t4", branch_label="Better listener", feedback="Clear contrast using 下手です!"),
                    _opt("o2", "英語は分かりますが、日本語は上手くないです。", "Wrong negation for 上手.", "wrong", feedback="上手 is a な-adjective: say 上手ではありません."),
                    _opt("o3", "私は話すことが上手です。でも、分かりませんでした。", "Past tense doesn't fit.", "wrong", feedback="Keep it in non-past for general skills: 上手です / 分かりません."),
                ],
            ),
            "t3_hard": chat_turn(
                [_msg("いいですよ！毎日少し勉強したいですか。", "That's okay! Do you want to study a little every day?")],
                prompt="Tell sensei you want to study more:",
                options=[
                    _opt("o1", "はい、毎日日本語を勉強したいです。", "Yes, I want to study Japanese every day.", "correct", "t4", branch_label="Study daily", feedback="Clean V-stem + たいです!"),
                    _opt("o2", "はい、毎日日本語を勉強するたいです。", "Uses dictionary form before たい.", "wrong", feedback="Use ます-stem: 勉強します → 勉強したいです."),
                    _opt("o3", "いいえ、勉強したいではありません。", "Wrong negation of たい.", "wrong", feedback="Negate たい like an い-adjective: 勉強したくないです."),
                ],
            ),
            "t4": chat_turn(
                [_msg("漢字はどうですか。分かりますか。", "How about kanji? Do you understand them?")],
                prompt="Answer honestly about kanji (漢字が分かります / 分かりません):",
                options=[
                    _opt("o1", "いいえ、漢字はあまり分かりません。とても難しいです。", "No, I don't understand kanji very well. They're very difficult.", "correct", "t5_hard", branch_label="Hard kanji", feedback="Clean あまり分かりません with 難しいです."),
                    _opt("o2", "少し分かります。でも、書くことは下手です。", "I understand a little. But I'm bad at writing them.", "correct", "t5_write", branch_label="Bad at writing", feedback="Natural comprehension + 下手です."),
                    _opt("o3", "はい、漢字をたくさん分かります。", "Uses を with 分かります.", "wrong", feedback="分かる ALWAYS takes が: 漢字が分かります."),
                ],
            ),
            "t5_hard": chat_turn(
                [_msg("漢字は難しいですね。毎日、五つずつ読むのはどうですか。", "Kanji are hard. How about reading a few every day?")],
                prompt="Say you want to read and write kanji:",
                options=[
                    _opt("o1", "はい、新しい漢字をたくさん読みたいです。", "Yes, I want to read many new kanji.", "correct", "t6", branch_label="Read kanji", feedback="Clean 読みたい with を."),
                    _opt("o2", "はい、毎日漢字を五つ書きたいです。", "Yes, I want to write five kanji every day.", "correct", "t6", branch_label="Write 5/day", feedback="Specific goal using counter 五つ + 書きたいです!"),
                    _opt("o3", "はい、漢字を書きませんたいです。", "Cannot attach たい to negative.", "wrong", feedback="Use the affirmative ます-stem: 書きます → 書きたいです."),
                ],
            ),
            "t5_write": chat_turn(
                [_msg("分かります。私も昔、書くことは下手でしたよ！", "I understand. I was bad at writing in the past too!")],
                prompt="React with surprise and share your study goal:",
                options=[
                    _opt("o1", "本当ですか！私も毎日ノートに書きたいです。", "Really! I want to write in my notebook every day too.", "correct", "t6", branch_label="Notebook goal", feedback="Natural reaction + clear goal using 書きたいです!"),
                    _opt("o2", "はい、先生は昔、下手くなかったです。", "Wrong past negative for 下手.", "wrong", feedback="下手 is a な-adjective: say 下手ではありませんでした."),
                    _opt("o3", "本当ですか！私も毎日漢字を勉強するたいです。", "Uses dictionary form before たい.", "wrong", feedback="Drop ます: 勉強します → 勉強したいです."),
                ],
            ),
            "t6": chat_turn(
                [_msg("いいですね！日本の歌は好きですか。", "Nice! Do you like Japanese songs?")],
                prompt="Answer about Japanese songs and singing skill:",
                options=[
                    _opt("o1", "はい、日本の歌が大好きです。でも、歌は下手です。", "Yes, I love Japanese songs. But I'm bad at singing.", "correct", "t7", branch_label="Love songs", feedback="Clean が大好きです + 下手です!"),
                    _opt("o2", "はい、歌が好きです。いつも電車で聞きます。", "Yes, I like songs. I always listen to them on the train.", "correct", "t7", branch_label="Listen on train", feedback="Natural habit pairing with が好きです."),
                    _opt("o3", "はい、日本の歌を大好きです。", "Uses を with 大好き.", "wrong", feedback="大好き takes が: 歌が大好きです."),
                ],
            ),
            "t7": chat_turn(
                [_msg("歌はいい勉強ですね！スミスさんは歌を歌いたいですか。", "Songs are great study! Do you want to sing songs, Smith?")],
                prompt="Reply whether you want to sing Japanese songs:",
                options=[
                    _opt("o1", "はい、有名な日本の歌を歌いたいです。", "Yes, I want to sing a famous Japanese song.", "correct", "t8", branch_label="Famous song", feedback="Clean 有名な + 歌いたい!"),
                    _opt("o2", "いいえ、あまり歌いたくないです。聞くことが好きです。", "No, I don't really want to sing. I like listening.", "correct", "t8", branch_label="Just listen", feedback="Exact negative of 〜たい: あまり歌いたくないです!"),
                    _opt("o3", "はい、歌を歌うたいです。", "Uses dictionary form before たい.", "wrong", feedback="Drop ます: 歌います → 歌いたいです."),
                ],
            ),
            "t8": chat_turn(
                [_msg("先生は英語も勉強したいです。スミスさんは英語が上手ですね。", "I want to study English too. You're good at English, Smith.")],
                prompt="Compliment Tanaka-sensei back politely:",
                options=[
                    _opt("o1", "ありがとうございます。先生の英語もとても上手ですよ。", "Thank you. Your English is very good too, sensei.", "correct", "t9", branch_label="Compliment back", feedback="Polite 上手です compliment!"),
                    _opt("o2", "ありがとうございます。いっしょに英語で話したいです。", "Thank you. I want to talk in English together.", "correct", "t9", branch_label="Talk together", feedback="Warm reply using 〜たいです!"),
                    _opt("o3", "先生の英語は上手くないです。", "Wrong negation for 上手.", "wrong", feedback="Negate 上手 as 上手ではありません."),
                ],
            ),
            "t9": chat_turn(
                [_msg("つぎのクラスで漢字の本が欲しいですか。", "Do you want a kanji book for the next class?")],
                prompt="Answer with 〜が欲しいです / 〜は欲しくないです:",
                options=[
                    _opt("o1", "はい、優しい漢字の本が欲しいです。", "Yes, I want an easy kanji book.", "correct", "t10", branch_label="Want book", feedback="Clean 欲しい pattern using 優しい (easy)!"),
                    _opt("o2", "いいえ、新しい辞書が欲しいです。本はあります。", "No, I want a new dictionary. I have a book.", "correct", "t10", branch_label="Want dictionary", feedback="Natural redirect with が欲しいです!"),
                    _opt("o3", "はい、漢字の本を欲しいです。", "Uses を with 欲しい.", "wrong", feedback="欲しい takes が: 漢字の本が欲しいです."),
                ],
            ),
            "t10": chat_turn(
                [_msg("分かりました。明日のクラスも楽しみですね。", "Understood. Tomorrow's class will be fun too.")],
                prompt="Thank sensei and close politely:",
                options=[
                    _opt("o1", "はい、ありがとうございます！明日も勉強したいです。", "Yes, thank you! I want to study tomorrow too.", "correct", "end_a", branch_label="Eager close", feedback="Warm, motivated closing!"),
                    _opt("o2", "ありがとうございました。また明日、クラスで会います。", "Thank you very much. I'll see you in class tomorrow.", "correct", "end_b", branch_label="Polite close", feedback="Clean polite wrap-up."),
                    _opt("o3", "はい、先生も日本語が上手ですね。", "Awkward to compliment a Japanese teacher like that.", "wrong", feedback="Just thank sensei for the chat and tomorrow's class."),
                ],
            ),
            "end_a": chat_turn(
                [
                    _msg("とてもいい気持ちですね！明日会いましょう。", "That's a great attitude! See you tomorrow."),
                    _msg("さようなら。", "Goodbye."),
                ],
                is_end=True,
                end_summary="You discussed language skills, kanji, singing, and study goals with Tanaka-sensei!",
            ),
            "end_b": chat_turn(
                [
                    _msg("はい、また明日。元気でね。", "Yes, see you tomorrow. Take care."),
                ],
                is_end=True,
                end_summary="Clean polite student-teacher dialogue strictly within Nodes 01-49!",
            ),
        },
    )


def _lab50_chat05_shopping_wishlist() -> Dict[str, Any]:
    return _chat(
        "CHAT-N5-50-05",
        "Weekend Shopping Wish List",
        "Your roommate Emma texts you about what each of you wants to buy and do during a weekend shopping trip.",
        "Emma",
        "E",
        "Roommate",
        {
            "t1": chat_turn(
                [
                    _msg("スミスさん、こんにちは！今週末、何をしたいですか。", "Hi, Smith! What do you want to do this weekend?"),
                    _msg("私は買い物をしたいです。", "I want to go shopping."),
                ],
                prompt="Agree that you want to go shopping too (〜たいです):",
                options=[
                    _opt("o1", "私も買い物をしたいです！どこへ行きたいですか。", "I want to shop too! Where do you want to go?", "correct", "t2", branch_label="Shop too", feedback="Clean も + 買い物をしたいです!"),
                    _opt("o2", "私も買い物をするたいです！", "Wrong stem before たい.", "wrong", feedback="Drop ます from します → したいです."),
                    _opt("o3", "私も買い物をしたかったです。", "Past tense instead of upcoming weekend.", "wrong", feedback="Use non-past したいです for weekend plans."),
                ],
            ),
            "t2": chat_turn(
                [_msg("駅前のデパートはどうですか。とても大きいですね。便利ですね。", "How about the department store in front of the station? It's big and convenient.")],
                prompt="Respond about going to the department store:",
                options=[
                    _opt("o1", "いいですね！とても便利なデパートです。", "Sounds good! It's a very convenient department store.", "correct", "t3_dept", branch_label="Dept store", feedback="Clean 便利な + noun!"),
                    _opt("o2", "土曜日のデパートはとても賑やかです。スーパーもいいですか。", "The dept store is very lively on Saturday. Is the supermarket good too?", "correct", "t3_super", branch_label="Supermarket too", feedback="Natural use of 賑やかです and alternative suggestion."),
                    _opt("o3", "いいえ、デパートは便利くないです。", "Wrong negation of 便利.", "wrong", feedback="便利 is a な-adjective: say 便利ではありません."),
                ],
            ),
            "t3_dept": chat_turn(
                [_msg("はい！今、いちばん何が欲しいですか。", "Yes! What do you want most right now?")],
                prompt="Name an item you want using 〜が欲しいです:",
                options=[
                    _opt("o1", "新しいコートが欲しいです。冬は寒いです。", "I want a new coat. Winter is cold.", "correct", "t4_coat", branch_label="Want coat", feedback="Clean が欲しいです + natural reason!"),
                    _opt("o2", "新しいバッグが欲しいです。大きいバッグがいいです。", "I want a new bag. A big bag is good.", "correct", "t4_coat", branch_label="Want bag", feedback="Clean が欲しいです + い-adjective!"),
                    _opt("o3", "新しいコートを欲しいです。", "Uses を with 欲しい.", "wrong", feedback="欲しい takes が, never を."),
                ],
            ),
            "t3_super": chat_turn(
                [_msg("いいですね！スーパーで何が欲しいですか。", "Sounds good! What do you want at the supermarket?")],
                prompt="Say what food or drink you want to buy:",
                options=[
                    _opt("o1", "美味しい果物と飲み物が欲しいです。", "I want delicious fruit and drinks.", "correct", "t4_food", branch_label="Fruit & drinks", feedback="Clean が欲しいです with と!"),
                    _opt("o2", "野菜と魚が欲しいです。カレーも食べたいです。", "I want vegetables and fish. I want to eat curry too.", "correct", "t4_food", branch_label="Curry plan", feedback="Great pair of 欲しい and 〜たい!"),
                    _opt("o3", "美味しい果物を欲しいです。", "Uses を with 欲しい.", "wrong", feedback="欲しい takes が, never を."),
                ],
            ),
            "t4_coat": chat_turn(
                [_msg("いいですね！どんな物がいいですか。", "Nice! What kind is good?")],
                prompt="Describe what you want (long/pretty/cheap):",
                options=[
                    _opt("o1", "長いきれいなコートが欲しいです。安いコートがいいです。", "I want a long, pretty coat. A cheap coat is good.", "correct", "t5", branch_label="Long & cheap", feedback="Clean adjectives modifying コート + が欲しいです!"),
                    _opt("o2", "長いときれいのコートが欲しいです。", "Wrong noun modifier.", "wrong", feedback="Use きれいな (not きれいの) before a noun."),
                    _opt("o3", "高いコートは欲しいではありません。", "Wrong negation of 欲しい.", "wrong", feedback="欲しい is an い-adjective! Negate as 欲しくないです."),
                ],
            ),
            "t4_food": chat_turn(
                [_msg("私もジュースが欲しいです！肉や魚も買いたいですか。", "I want juice too! Do you also want to buy meat or fish?")],
                prompt="Reply about meat/fish using 〜たいです / 〜たくないです:",
                options=[
                    _opt("o1", "はい、美味しい魚を買いたいです。", "Yes, I want to buy delicious fish.", "correct", "t5", branch_label="Buy fish", feedback="Clean 買いたいです!"),
                    _opt("o2", "いいえ、肉は買いたくないです。野菜だけ買いたいです。", "No, I don't want to buy meat. I only want to buy vegetables.", "correct", "t5", branch_label="Only veg", feedback="Exact negative 買いたくないです + だけ!"),
                    _opt("o3", "いいえ、肉は買うたくないです。", "Wrong stem before たくない.", "wrong", feedback="Drop ます: 買います → 買いたくないです."),
                ],
            ),
            "t5": chat_turn(
                [_msg("私も新しいスマホが欲しいです。", "I want a new phone too.")],
                prompt="React to Emma's wish (price: expensive / cheap):",
                options=[
                    _opt("o1", "スマホは高いですね！でも、とても便利です。", "Phones are expensive! But they're very convenient.", "correct", "t6", branch_label="Expensive & useful", feedback="Great pair: い-adj 高い + な-adj 便利!"),
                    _opt("o2", "スマホは安いではありませんが、便利ですね。", "Wrong negation of 安い.", "wrong", feedback="Negate い-adjectives with 〜くないです: 安くないです."),
                    _opt("o3", "私も新しいスマホを欲しいです。", "Uses を with 欲しい.", "wrong", feedback="Use が with 欲しい: スマホが欲しいです."),
                ],
            ),
            "t6": chat_turn(
                [_msg("靴も欲しいですか。今、デパートで安いですか。", "Do you want shoes too? Are they cheap at the department store?")],
                prompt="Answer about shoes using 欲しい / 欲しくない:",
                options=[
                    _opt("o1", "いいえ、靴は欲しくないです。先月買いました。", "No, I don't want shoes. I bought some last month.", "correct", "t7", branch_label="Already bought", feedback="Clean negative 欲しくないです + past 買いました!"),
                    _opt("o2", "はい、少し欲しいです。小さい靴は嫌いです。", "Yes, I want some a bit. I dislike small shoes.", "correct", "t7", branch_label="Want right size", feedback="Clean 欲しいです + が嫌いです!"),
                    _opt("o3", "いいえ、靴は欲しではありません。", "Wrong negation of 欲しい.", "wrong", feedback="Negate as 欲しくないです."),
                ],
            ),
            "t7": chat_turn(
                [_msg("買い物のあと、何をしたいですか。", "After shopping, what do you want to do?")],
                prompt="Suggest a post-shopping activity (cafe / movie):",
                options=[
                    _opt("o1", "静かなカフェでコーヒーを飲みたいです。", "I want to drink coffee at a quiet cafe.", "correct", "t8_cafe", branch_label="Quiet cafe", feedback="Clean 静かなカフェ + 飲みたいです!"),
                    _opt("o2", "映画を見たいです！私は映画が大好きです。", "I want to watch a movie! I love movies.", "correct", "t8_movie", branch_label="Movie", feedback="Natural pairing of 見たいです + が大好きです!"),
                    _opt("o3", "静かカフェでコーヒーを飲みますたいです。", "Missing な + leaves ます.", "wrong", feedback="Say 静かなカフェで飲みたいです."),
                ],
            ),
            "t8_cafe": chat_turn(
                [_msg("静かなカフェ、いいですね！有名なカフェが駅の近くにありますよ。", "A quiet cafe sounds nice! There's a famous cafe near the station.")],
                prompt="Ask about the cafe:",
                options=[
                    _opt("o1", "本当ですか！そのカフェのケーキは美味しいですか。", "Really? Is that cafe's cake delicious?", "correct", "t9", branch_label="Ask about cake", feedback="Natural question with 本当ですか!"),
                    _opt("o2", "そのカフェは静かではありませんでしたか。", "Past tense doesn't fit current info.", "wrong", feedback="Keep it non-past: 静かですか / 美味しいですか."),
                    _opt("o3", "有名カフェへ行きたいです。", "Missing な after 有名.", "wrong", feedback="有名 is a な-adjective: say 有名なカフェ."),
                ],
            ),
            "t8_movie": chat_turn(
                [_msg("私も映画が好きです！どんな映画を見たいですか。", "I like movies too! What kind of movie do you want to watch?")],
                prompt="Share what kind of movie you want to watch:",
                options=[
                    _opt("o1", "楽しい日本の映画を見たいです。", "I want to watch a fun Japanese movie.", "correct", "t9", branch_label="Fun movie", feedback="Clean い-adj modifier + 見たいです!"),
                    _opt("o2", "日本の映画は分かりませんですが、見たいです。", "Wrong connector ませんです.", "wrong", feedback="Never attach です to 〜ません! Say 分かりませんが."),
                    _opt("o3", "長い映画を見たくないではありません。", "Double negation error.", "wrong", feedback="Just say 見たくないです."),
                ],
            ),
            "t9": chat_turn(
                [_msg("土曜日の何時に行きたいですか。午前十時はどうですか。", "What time Saturday do you want to go? How about 10 AM?")],
                prompt="Confirm Saturday 10 AM or suggest afternoon:",
                options=[
                    _opt("o1", "はい、午前十時がいいです。駅の前が便利です。", "Yes, 10 AM is good. In front of the station is convenient.", "correct", "t10", branch_label="10 AM", feedback="Clean time + 便利です!"),
                    _opt("o2", "午後の二時はどうですか。午前は少し忙しいです。", "How about 2 PM? I'm a little busy in the morning.", "correct", "t10", branch_label="2 PM", feedback="Natural counter-proposal with 忙しいです!"),
                    _opt("o3", "はい、午前十時がいいではないです。", "Wrong negation of いい.", "wrong", feedback="いい negates irregularly as よくないです."),
                ],
            ),
            "t10": chat_turn(
                [_msg("分かりました！土曜日はいい天気ですね。", "Got it! Saturday will have good weather.")],
                prompt="Give a final warm closing to Emma:",
                options=[
                    _opt("o1", "はい、楽しみです！ありがとうございます。", "Yes, I'm excited! Thank you.", "correct", "end_a", branch_label="Warm close", feedback="Natural, friendly close!"),
                    _opt("o2", "はい、また土曜日に会いたいです！", "Yes, I look forward to seeing you Saturday!", "correct", "end_b", branch_label="Saturday close", feedback="Polite friendly wrap-up!"),
                    _opt("o3", "いいえ、土曜日に行きませんでした。", "Past negative contradicts the plan.", "wrong", feedback="You just agreed to go on Saturday!"),
                ],
            ),
            "end_a": chat_turn(
                [
                    _msg("土曜日の駅の前で！またね。", "At the station Saturday! See you."),
                ],
                is_end=True,
                end_summary="You built a weekend shopping wish list using 欲しい, 〜たい, and な-adjectives!",
            ),
            "end_b": chat_turn(
                [
                    _msg("私も楽しみです！また土曜日。", "I'm excited too! See you Saturday."),
                ],
                is_end=True,
                end_summary="Smooth shopping-plan chat strictly within Nodes 01-49!",
            ),
        },
    )


def build_lab_50() -> Dict[str, Any]:
    """N5-NODE-50: Hobbies, Wishes & City Life (strictly Nodes 01-49)."""
    chats = [
        _lab50_chat01_hometown(),
        _lab50_chat02_favorites(),
        _lab50_chat03_dream_trip(),
        _lab50_chat04_skills(),
        _lab50_chat05_shopping_wishlist(),
    ]
    return build_conversation_lab_node(
        node_id="N5-NODE-50",
        batch_number=10,
        slug="conversation-milestone-lab-10",
        title="Conversation Lab: Hobbies, Wishes & City Life",
        display_order=50,
        prerequisites=["N5-NODE-49"],
        pedagogical_focus="5 branching chats synthesizing Nodes 01-49: な-adjectives (including きれい/有名), が好き/嫌い, が欲しい/〜たい, and 上手/下手/分かる.",
        grammar_summary={
            "rule_id": "GR-N5-50",
            "name": "Conversation Lab: Hobbies, Wishes & City Life",
            "syntax_pattern": "[〜な] [N] / [N] が 好き・嫌い・欲しい・上手・分かります / [V-stem] たいです",
            "explanation": "Zero new vocabulary or kanji. 5 branching chats strictly limited to Nodes 01-49.",
            "particle_mechanics": "Enforces が (never を) for likes, desires, and competence, plus な-adjective rules.",
        },
        chats=chats,
    )


# ===========================================================================
# LAB 55: Classroom, Cafe & Street Requests (strictly Nodes 01-54)
# Adds: full て-form (Godan/Ichidan/irregular), 〜てください, action sequencing 〜て、〜
# NO 〜てもいい/てはいけない/ている yet! NO ない-form!
# ===========================================================================


def _lab55_chat01_classroom() -> Dict[str, Any]:
    return _chat(
        "CHAT-N5-55-01",
        "Classroom Help with Tanaka-sensei",
        "During a Japanese class check-in, you make polite requests to Tanaka-sensei — speaking slowly, kanji, window, AC, handouts, and lending a dictionary.",
        "Tanaka-sensei",
        "田",
        "Teacher",
        {
            "t1": chat_turn(
                [
                    _msg("スミスさん、こんにちは。", "Hello, Smith."),
                    _msg("今の話は分かりましたか。", "Did you understand what I just said?"),
                ],
                prompt="Ask Tanaka-sensei politely to speak more slowly (〜てください):",
                options=[
                    _opt("o1", "すみません、少しゆっくり話してください。", "Excuse me, please speak a little more slowly.", "correct", "t2", branch_label="Slowly", feedback="Clean Godan す→して: 話してください!"),
                    _opt("o2", "すみません、もう一度言ってください。", "Excuse me, please say it one more time.", "correct", "t2", branch_label="Repeat", feedback="Clean Godan う→って: 言ってください!"),
                    _opt("o3", "すみません、ゆっくり話しください。", "Missing て in request.", "wrong", feedback="Always use the て-form before ください: 話してください."),
                ],
            ),
            "t2": chat_turn(
                [_msg("分かりました。ゆっくり話しますね。つぎの漢字は分かりますか。", "Understood. I'll speak slowly. Do you know the next kanji?")],
                prompt="Ask the teacher to teach or write that kanji:",
                options=[
                    _opt("o1", "いいえ、分かりません。この漢字を教えてください。", "No, I don't know it. Please teach me this kanji.", "correct", "t3_teach", branch_label="Teach kanji", feedback="Clean Ichidan 教える → 教えてください!"),
                    _opt("o2", "いいえ、この漢字を書いてください。", "No, please write this kanji.", "correct", "t3_write", branch_label="Write kanji", feedback="Clean Godan く→いて: 書いてください!"),
                    _opt("o3", "いいえ、この漢字を教えりてください。", "Wrong て-form of 教える.", "wrong", feedback="教える is Ichidan: drop る + て → 教えてください."),
                ],
            ),
            "t3_teach": chat_turn(
                [_msg("はい、「窓」です。「まど」と読みます。", "Yes, it's 窓. It's read 'mado' (window).")],
                prompt="Thank sensei and ask to write it once more:",
                options=[
                    _opt("o1", "ありがとうございます。もう一度書いてください。", "Thank you. Please write it one more time.", "correct", "t4", branch_label="Write again", feedback="Natural follow-up with もう一度 + 書いてください!"),
                    _opt("o2", "ありがとうございます。もう一度書きてください。", "Wrong て-form of 書く.", "wrong", feedback="Godan く changes to いて: 書いてください (NOT 書きて)."),
                    _opt("o3", "ありがとうございます。もう一度書いでください。", "Voiced いで instead of いて.", "wrong", feedback="書く ends in く (unvoiced), so use いて: 書いてください."),
                ],
            ),
            "t3_write": chat_turn(
                [_msg("はい、大きい字で書きますね。「まど」です。", "Yes, I'll write it in big letters. It's 'mado'."),],
                prompt="Confirm you got it and ask sensei to write it on the paper:",
                options=[
                    _opt("o1", "分かりました。この紙にも書いてください。", "Got it. Please write it on this paper too.", "correct", "t4", branch_label="On paper", feedback="Natural particle に + も + 書いてください!"),
                    _opt("o2", "分かりました。よく分かりました。", "Got it. I understood well.", "correct", "t4", branch_label="Understood", feedback="Clear acknowledgement!"),
                    _opt("o3", "分かりました。紙に書いでください。", "Voiced いで instead of いて.", "wrong", feedback="書く ends in く (unvoiced), so use いて: 書いてください."),
                ],
            ),
            "t4": chat_turn(
                [_msg("少し暑いですね。教室の窓はどうしましょうか。", "It's a bit hot, isn't it? What should we do about the classroom window?")],
                prompt="Ask politely to open the window:",
                options=[
                    _opt("o1", "すみません、窓を開けてください。", "Excuse me, please open the window.", "correct", "t5", branch_label="Open window", feedback="Clean Ichidan 開ける → 開けてください!"),
                    _opt("o2", "すみません、窓を閉めてください。", "Please close the window.", "wrong", feedback="It's hot in the room — ask to OPEN (開けて), not close (閉めて)."),
                    _opt("o3", "すみません、窓を開けりてください。", "Wrong て-form.", "wrong", feedback="開ける is Ichidan: drop る and add て → 開けてください."),
                ],
            ),
            "t5": chat_turn(
                [_msg("はい、開けました。エアコンもつけますか。", "Yes, I opened it. Should I turn on the AC too?")],
                prompt="Ask to turn on the AC or turn off the light:",
                options=[
                    _opt("o1", "はい、エアコンをつけてください。", "Yes, please turn on the AC.", "correct", "t6_ac", branch_label="AC on", feedback="Clean Ichidan つける → つけてください!"),
                    _opt("o2", "いいえ、いいです。でも、電気を消してください。", "No, it's fine. But please turn off the light.", "correct", "t6_light", branch_label="Light off", feedback="Clean Godan す→して: 消してください!"),
                    _opt("o3", "はい、エアコンを消してください。", "Contradicts turning it ON.", "wrong", feedback="消す means 'turn off'. Use つけてください to turn ON the AC."),
                ],
            ),
            "t6_ac": chat_turn(
                [_msg("はい、つけました。これでいいですか。", "Yes, I turned it on. Is this better?")],
                prompt="Confirm it feels good now and mention the door:",
                options=[
                    _opt("o1", "はい、とてもいいです。ドアも閉めてください。", "Yes, very good. Please close the door too.", "correct", "t7", branch_label="Close door", feedback="Clean Ichidan 閉める → 閉めてください!"),
                    _opt("o2", "はい、とてもいいです。ありがとうございます。", "Yes, very good. Thank you.", "correct", "t7", branch_label="Thanks", feedback="Polite acknowledgement!"),
                    _opt("o3", "はい、ドアも閉みててください。", "Wrong て-form of 閉める.", "wrong", feedback="閉める is Ichidan: drop る + て → 閉めてください."),
                ],
            ),
            "t6_light": chat_turn(
                [_msg("電気を消しました。暗いですね。だいじょうぶですか。", "I turned off the light. It's dark. Is it okay?")],
                prompt="Ask to turn it back on or confirm window light is enough:",
                options=[
                    _opt("o1", "すみません、暗いです。電気をつけてください。", "Sorry, it's dark. Please turn on the light.", "correct", "t7", branch_label="Light back on", feedback="Natural use of 暗い + つけてください!"),
                    _opt("o2", "だいじょうぶです。窓の外が明るいです。", "It's fine. It's bright outside the window.", "correct", "t7", branch_label="Window light", feedback="Natural classroom reply!"),
                    _opt("o3", "すみません、電気を消してください。", "Asks to turn off when already off.", "wrong", feedback="Ask to turn it ON with つけてください."),
                ],
            ),
            "t7": chat_turn(
                [_msg("今日のコピーを出しますね。", "I'll hand out today's copies.")],
                prompt="Ask for copies or ask to lend a dictionary:",
                options=[
                    _opt("o1", "すみません、コピーを二枚ください。", "Excuse me, please give me two copies.", "correct", "t8", branch_label="Two copies", feedback="Clean classifier 枚 with ください!"),
                    _opt("o2", "すみません、辞書を少し貸してください。", "Excuse me, please lend me a dictionary for a moment.", "correct", "t8", branch_label="Lend dictionary", feedback="Clean Godan す→して: 貸してください!"),
                    _opt("o3", "すみません、辞書を借してください。", "Wrong verb/form.", "wrong", feedback="Use 貸す (lend) → 貸してください!"),
                ],
            ),
            "t8": chat_turn(
                [_msg("はい、どうぞ。つぎの所を見ましょう。", "Here you go. Let's look at the next part.")],
                prompt="Ask what to do first using action sequencing (〜て、〜):",
                options=[
                    _opt("o1", "先生、名前を書いて、レポートを出しますか。", "Sensei, do I write my name and submit the report?", "correct", "t9", branch_label="Sequence check", feedback="Great て-chaining: 書いて、出します!"),
                    _opt("o2", "先生、名前を書きます、レポートを出します。", "Missing て connector.", "wrong", feedback="Link sequential actions with て-form: 名前を書いて、出しますか."),
                    _opt("o3", "先生、名前を貸して、レポートを消しますか。", "Wrong verbs.", "wrong", feedback="Use 書く (write) and 出す (submit)!"),
                ],
            ),
            "t9": chat_turn(
                [_msg("はい。名前と住所を書いて、私に出してください。", "Yes. Write your name and address, and hand it to me.")],
                prompt="Confirm politely using action sequencing:",
                options=[
                    _opt("o1", "はい、分かりました。名前と住所を書いて、先生に出します。", "Yes, got it. I'll write my name and address and hand it to you.", "correct", "t10", branch_label="Confirm sequence", feedback="Clean て-chain echoing the teacher!"),
                    _opt("o2", "はい、分かりました。ゆっくり見て、書きます。", "Yes, got it. I'll look carefully and write it.", "correct", "t10", branch_label="Careful check", feedback="Natural て-chain with ゆっくり!"),
                    _opt("o3", "はい、名前を書いて、レポートを閉めます。", "Wrong verb for submitting.", "wrong", feedback="Use 出します (submit), not 閉めます (close)."),
                ],
            ),
            "t10": chat_turn(
                [_msg("いいですね！今日はこれでおわりましょう。", "Great! Let's finish here for today.")],
                prompt="Thank Tanaka-sensei and close cleanly:",
                options=[
                    _opt("o1", "先生、ありがとうございました。また来週のクラスで会います。", "Thank you very much, sensei. See you in next week's class.", "correct", "end_a", branch_label="Polite close", feedback="Warm, natural classroom closing!"),
                    _opt("o2", "ありがとうございました。辞書もありがとうございました。", "Thank you. Thank you for the dictionary too.", "correct", "end_b", branch_label="Thanks + dict", feedback="Great callback to borrowing the dictionary!"),
                    _opt("o3", "すみません、もう一度クラスを消してください。", "Nonsense verb.", "wrong", feedback="Just thank sensei and say goodbye."),
                ],
            ),
            "end_a": chat_turn(
                [_msg("はい、また来週！", "Yes, see you next week!")],
                is_end=True,
                end_summary="You handled every classroom request with accurate て-forms and 〜てください!",
            ),
            "end_b": chat_turn(
                [_msg("いいえ、どういたしまして！また来週。", "You're welcome! See you next week.")],
                is_end=True,
                end_summary="Smooth classroom dialogue using て-chaining and polite requests!",
            ),
        },
    )


def _lab55_chat02_station() -> Dict[str, Any]:
    return _chat(
        "CHAT-N5-55-02",
        "Meeting a Late Friend at the Station",
        "Tom is running late to meet you at the station. You text back and forth coordinating waiting, buying drinks, hurrying, and carrying bags.",
        "Tom",
        "T",
        "Friend",
        {
            "t1": chat_turn(
                [
                    _msg("スミスさん、ごめんなさい！今、電車を降りました。", "Smith, sorry! I just got off the train."),
                    _msg("少し急ぎます。", "I'll hurry a bit."),
                ],
                prompt="Tell Tom politely to hurry (急ぐ → 急いでください):",
                options=[
                    _opt("o1", "だいじょうぶですよ。少し急いでください！", "It's okay. Please hurry a little!", "correct", "t2", branch_label="Please hurry", feedback="Clean Godan ぐ→いで: 急いでください!"),
                    _opt("o2", "だいじょうぶですよ。少し急ぎてください！", "Wrong て-form of 急ぐ.", "wrong", feedback="Godan ぐ changes to いで: 急いでください."),
                    _opt("o3", "だいじょうぶですよ。少し急いてください！", "Missing dakuten on で.", "wrong", feedback="Keep it voiced: ぐ → いで (急いでください)."),
                ],
            ),
            "t2": chat_turn(
                [_msg("分かりました！急いで行きます。どこで待ちますか。", "Got it! I'll hurry over. Where will you wait?")],
                prompt="Tell Tom how to walk out and meet you (行く → 行って):",
                options=[
                    _opt("o1", "私は駅の前で待ちます。駅を出て、右へ行ってください。", "I'll wait in front of the station. Exit the station and go right.", "correct", "t3_right", branch_label="Go right", feedback="Clean て-chain + irregular 行く→行ってください!"),
                    _opt("o2", "カフェの前で待ちます。駅を出て、左へ行ってください。", "I'll wait in front of the cafe. Exit the station and go left.", "correct", "t3_left", branch_label="Go left", feedback="Clean て-chain + 行く→行ってください!"),
                    _opt("o3", "駅を出て、右へ行きてください。", "Wrong て-form of 行く.", "wrong", feedback="行く is the irregular Godan exception: 行って (NOT 行きて)!"),
                ],
            ),
            "t3_right": chat_turn(
                [_msg("右ですね！外は雨が降りますか。", "Right! Is it going to rain outside?")],
                prompt="Tell Tom it's starting to rain and to bring an umbrella:",
                options=[
                    _opt("o1", "はい、少し雨が降ります。傘を持って、来てください。", "Yes, it's going to rain a bit. Bring an umbrella and come.", "correct", "t4", branch_label="Bring umbrella", feedback="Clean Godan つ→って (持って) + irregular 来る→来て!"),
                    _opt("o2", "はい、傘を持ちて、来りてください。", "Wrong て-forms.", "wrong", feedback="持つ → 持って; 来る (irregular) → 来てください."),
                    _opt("o3", "はい、傘を消して、来てください。", "Wrong verb.", "wrong", feedback="Use 持って (hold/bring), not 消して (turn off)."),
                ],
            ),
            "t3_left": chat_turn(
                [_msg("カフェの前ですね！駅のコンビニへ行きますか。", "In front of the cafe! Should I go to the station convenience store?")],
                prompt="Ask Tom to buy coffee or bread and come:",
                options=[
                    _opt("o1", "はい、コンビニでコーヒーを買って、来てください。", "Yes, buy coffee at the convenience store and come.", "correct", "t4", branch_label="Buy coffee", feedback="Clean Godan う→って (買って) + irregular 来る→来て!"),
                    _opt("o2", "はい、パンを二つ買って、来てください。", "Yes, buy two loaves of bread and come.", "correct", "t4", branch_label="Buy bread", feedback="Clean counter 二つ + て-chain!"),
                    _opt("o3", "はい、コーヒーを買いて、来てください。", "Wrong て-form of 買う.", "wrong", feedback="Godan う changes to って: 買って (NOT 買いて)."),
                ],
            ),
            "t4": chat_turn(
                [_msg("分かりました！駅にコンビニがありますね。お茶も買いますか。", "Got it! There's a convenience store at the station. Should I buy tea too?")],
                prompt="Reply politely about the tea or ask for one cold drink:",
                options=[
                    _opt("o1", "はい、冷たいお茶を一本買ってください。", "Yes, please buy one bottle of cold tea.", "correct", "t5", branch_label="1 bottle tea", feedback="Clean counter 一本 + 買ってください!"),
                    _opt("o2", "いいえ、お茶はいいです。水を買ってください。", "No, tea is fine. Please buy water.", "correct", "t5", branch_label="Water instead", feedback="Polite refusal + clear request!"),
                    _opt("o3", "はい、お茶を一枚買ってください。", "Wrong counter for bottles.", "wrong", feedback="Use 本 (long/cylindrical items like bottles), not 枚 (flat items)."),
                ],
            ),
            "t5": chat_turn(
                [_msg("はい、買いました！荷物がとても重いです。", "Yes, bought it! My bag is really heavy.")],
                prompt="Offer to help carry it or ask Tom to wait:",
                options=[
                    _opt("o1", "たいへんですね！すぐそこへ行きます。私が持ちますよ。", "Tough! I'll go right there. I'll carry it.", "correct", "t6", branch_label="Offer to carry", feedback="Natural helpful reply using 持ちます!"),
                    _opt("o2", "少し待ってください。今、駅へ行きます。", "Please wait a little. I'm heading to the station now.", "correct", "t6", branch_label="Wait for me", feedback="Clean 待つ → 待ってください!"),
                    _opt("o3", "重い荷物を待ってください。", "Unnatural object for 待つ.", "wrong", feedback="Say 少し待ってください or 私が持ちますよ."),
                ],
            ),
            "t6": chat_turn(
                [_msg("ありがとうございます！今、雨が少し強いです。タクシーで来ますか。", "Thanks! The rain is a bit heavy now. Should we go by taxi?")],
                prompt="Tell Tom to take a taxi and wait or come:",
                options=[
                    _opt("o1", "はい、タクシーに乗りましょう。ここで待ってください。", "Yes, let's get in a taxi. Please wait here.", "correct", "t7_taxi", branch_label="Take taxi", feedback="Natural ride verb 乗る + 待ってください!"),
                    _opt("o2", "はい、タクシーで行きましょう。駅の前で待ってください。", "Yes, let's go by taxi. Please wait in front of the station.", "correct", "t7_taxi", branch_label="Go by taxi", feedback="Clean vehicle で + 待ってください!"),
                    _opt("o3", "はい、タクシーに乗りて、待ってください。", "Wrong て-form of 乗る.", "wrong", feedback="Godan る changes to って: 乗って."),
                ],
            ),
            "t7_taxi": chat_turn(
                [_msg("分かりました！タクシーが来ました。", "Got it! A taxi arrived.")],
                prompt="Ask Tom to get in and come (乗る → 乗って):",
                options=[
                    _opt("o1", "そのタクシーに乗って、ここへ来てください。", "Get in that taxi and come here.", "correct", "t8", branch_label="Get in", feedback="Clean Godan る→って (乗って) + 来てください!"),
                    _opt("o2", "タクシーに乗りて、ここへ来てください。", "Wrong て-form of 乗る.", "wrong", feedback="Godan る changes to って: 乗ってください."),
                    _opt("o3", "タクシーを降りて、家へ帰ってください。", "Contradicts meeting up!", "wrong", feedback="You're meeting up right now!"),
                ],
            ),
            "t8": chat_turn(
                [_msg("スミスさん、見えました！ドアを開けて、降りますね。", "Smith, I see you! I'll open the door and get out.")],
                prompt="Remind Tom to take his umbrella/bag when exiting:",
                options=[
                    _opt("o1", "傘と荷物を持って、降りてください！", "Hold your umbrella and bag and get out!", "correct", "t9", branch_label="Watch bags", feedback="Clean て-chain: 持って、降りてください!"),
                    _opt("o2", "ゆっくり降りてくださいね！", "Please get out slowly!", "correct", "t9", branch_label="Carefully", feedback="Clean request using ゆっくり!"),
                    _opt("o3", "ドアを消して、降りてください。", "Wrong verb for door.", "wrong", feedback="Use 開けて (open) or 閉めて (close), not 消して (turn off)."),
                ],
            ),
            "t9": chat_turn(
                [_msg("ありがとうございます！お茶とパンも買いました。", "Thanks! I bought the tea and bread too.")],
                prompt="Suggest going to the cafe and resting:",
                options=[
                    _opt("o1", "あのカフェへ行って、少し休みましょう。", "Let's go to that cafe and rest a bit.", "correct", "t10", branch_label="Cafe rest", feedback="Clean irregular 行って + 休む!"),
                    _opt("o2", "私が荷物を持って、カフェへ行きます。", "I'll carry the bag and go to the cafe.", "correct", "t10", branch_label="Help carry", feedback="Clean て-chain with 持って!"),
                    _opt("o3", "荷物を私に貸してください。", "Odd verb choice.", "wrong", feedback="Say 荷物を持って (carry), not 貸して (lend)."),
                ],
            ),
            "t10": chat_turn(
                [_msg("はい！今日は本当にありがとう！", "Yes! Thank you so much today!")],
                prompt="Give a warm final reply:",
                options=[
                    _opt("o1", "いいえ、どういたしまして。カフェでゆっくり話しましょう。", "Not at all. Let's talk comfortably at the cafe.", "correct", "end_a", branch_label="Warm close", feedback="Natural friendship close!"),
                    _opt("o2", "いいえ、こちらこそありがとうございます！", "No, thank you too!", "correct", "end_b", branch_label="Short close", feedback="Polite friendly wrap-up!"),
                    _opt("o3", "さようなら、帰ってください。", "Tells Tom to leave immediately!", "wrong", feedback="You just met up — head to the cafe!"),
                ],
            ),
            "end_a": chat_turn(
                [_msg("はい、楽しみです！", "Yes, looking forward to it!")],
                is_end=True,
                end_summary="You coordinated a late station meetup using 急いで, 待って, 持って, 行って, and 来て!",
            ),
            "end_b": chat_turn(
                [_msg("カフェへ行きましょう！", "Let's head to the cafe!")],
                is_end=True,
                end_summary="Awesome real-life て-form sequencing under pressure!",
            ),
        },
    )


def _lab55_chat03_daily_routine() -> Dict[str, Any]:
    return _chat(
        "CHAT-N5-55-03",
        "Morning-to-Night Routine",
        "Lisa asks you to walk her through a full weekday from waking up to going to sleep, chaining actions naturally with 〜て、〜.",
        "Lisa",
        "L",
        "Study partner",
        {
            "t1": chat_turn(
                [
                    _msg("スミスさん、こんにちは！毎日忙しいですか。", "Hi, Smith! Are you busy every day?"),
                    _msg("朝は何時に起きますか。", "What time do you wake up in the morning?"),
                ],
                prompt="Chain waking up with showering and eating (〜て、〜):",
                options=[
                    _opt("o1", "七時に起きて、シャワーを浴びて、朝ご飯を食べます。", "I wake up at 7, take a shower, and eat breakfast.", "correct", "t2", branch_label="Shower & eat", feedback="Classic morning て-chain: 起きて、浴びて、食べます!"),
                    _opt("o2", "七時に起きます、シャワーを浴びます、朝ご飯を食べます。", "Missing て connectors.", "wrong", feedback="Connect sequential verbs with て-form: 起きて、浴びて、〜ます."),
                    _opt("o3", "七時に起きりて、朝ご飯を食べます。", "Wrong て-form of 起きる.", "wrong", feedback="起きる is Ichidan: drop る + て → 起きて."),
                ],
            ),
            "t2": chat_turn(
                [_msg("早いですね！朝ご飯のあと、何をしますか。", "That's early! What do you do after breakfast?")],
                prompt="Chain brushing teeth, drinking coffee, and leaving home:",
                options=[
                    _opt("o1", "歯を磨いて、コーヒーを飲んで、家を出ます。", "I brush my teeth, drink coffee, and leave home.", "correct", "t3", branch_label="Teeth & coffee", feedback="Clean て-chain with 磨く→磨いて and 飲む→飲んで!"),
                    _opt("o2", "歯を磨いて、コーヒーを飲めて、家を出ます。", "Wrong て-form of 飲む.", "wrong", feedback="飲む is Godan む→んで: 飲んで (NOT 飲めて)!"),
                    _opt("o3", "コーヒーを飲みて、家を出ます。", "Wrong て-form of 飲む.", "wrong", feedback="Godan み/び/に changes to んで: 飲んで."),
                ],
            ),
            "t3": chat_turn(
                [_msg("毎日同じですね！学校や会社へは何で行きますか。", "Same every day! How do you go to school or work?")],
                prompt="Chain walking to the station and taking transit:",
                options=[
                    _opt("o1", "駅まで歩いて、電車に乗って、学校へ行きます。", "I walk to the station, ride the train, and go to school.", "correct", "t4_train", branch_label="Walk & train", feedback="Clean 歩いて + 乗って + 行きます!"),
                    _opt("o2", "バスに乗って、図書館の前で降りて、歩きます。", "I take the bus, get off in front of the library, and walk.", "correct", "t4_bus", branch_label="Bus & walk", feedback="Smooth transit sequence!"),
                    _opt("o3", "駅まで歩いで、電車に乗りて、行きます。", "Wrong て-forms.", "wrong", feedback="歩く → 歩いて (unvoiced!); 乗る → 乗って."),
                ],
            ),
            "t4_train": chat_turn(
                [_msg("電車の中で何をしますか。", "What do you do on the train?")],
                prompt="Chain listening to music and reading a book:",
                options=[
                    _opt("o1", "音楽を聞いて、本を読みます。", "I listen to music and read a book.", "correct", "t5", branch_label="Music & book", feedback="Clean Godan く→いて (聞いて) + 読みます!"),
                    _opt("o2", "音楽を聞いで、本を読みます。", "Voiced いで instead of いて.", "wrong", feedback="聞く ends in く (unvoiced), so use 聞いて."),
                    _opt("o3", "本を読みて、音楽を聞きます。", "Wrong て-form of 読む.", "wrong", feedback="Godan む changes to んで: 読んで."),
                ],
            ),
            "t4_bus": chat_turn(
                [_msg("バスは便利ですね！何時ごろ学校へ行きますか。", "The bus is convenient! Around what time do you go to school?")],
                prompt="Answer with time and what you do first:",
                options=[
                    _opt("o1", "九時ごろ学校へ行って、窓を開けて、勉強します。", "I go to school around 9, open the window, and study.", "correct", "t5", branch_label="Open & study", feedback="Clean irregular 行って + Ichidan 開けて!"),
                    _opt("o2", "九時ごろ行って、コーヒーを飲んで、勉強します。", "I go around 9, drink coffee, and study.", "correct", "t5", branch_label="Coffee & study", feedback="Clean irregular 行って + Godan 飲んで!"),
                    _opt("o3", "九時ごろ行きて、勉強します。", "Wrong て-form of 行く.", "wrong", feedback="行く is irregular: 行って (NOT 行きて)!"),
                ],
            ),
            "t5": chat_turn(
                [_msg("お昼休みは何をしますか。", "What do you do during lunch break?")],
                prompt="Chain buying lunch and eating with friends:",
                options=[
                    _opt("o1", "コンビニでパンを買って、友達と話して、食べます。", "I buy bread at the convenience store, chat with friends, and eat.", "correct", "t6", branch_label="Conbini lunch", feedback="Nice 3-action て-chain: 買って、話して、食べます!"),
                    _opt("o2", "レストランへ行って、カレーを食べて、少し休みます。", "I go to a restaurant, eat curry, and rest a bit.", "correct", "t6", branch_label="Restaurant lunch", feedback="Natural lunchtime sequence!"),
                    _opt("o3", "レストランへ行って、カレーを食べって、休みます。", "Wrong て-form of 食べる.", "wrong", feedback="食べる is Ichidan: drop る + て → 食べて (no small っ!)."),
                ],
            ),
            "t6": chat_turn(
                [_msg("午後は忙しいですか。何をしますか。", "Are you busy in the afternoon? What do you do?")],
                prompt="Chain going to the library or pool:",
                options=[
                    _opt("o1", "図書館へ行って、本を借りて、レポートを書きます。", "I go to the library, borrow a book, and write my report.", "correct", "t7", branch_label="Library report", feedback="Clean irregular 行って + Ichidan 借りて + 書きます!"),
                    _opt("o2", "プールで泳いで、帰って、シャワーを浴びます。", "I swim at the pool, go home, and take a shower.", "correct", "t7", branch_label="Pool & home", feedback="Clean Godan ぐ→いで (泳いで) + る→って (帰って)!"),
                    _opt("o3", "プールで泳ぎて、帰りて、浴びます。", "Wrong て-forms.", "wrong", feedback="泳ぐ → 泳いで; 帰る → 帰って!"),
                ],
            ),
            "t7": chat_turn(
                [_msg("ゆうがた、家に帰ってから何をしますか。", "After returning home in the evening, what do you do?")],
                prompt="Chain returning home with shopping or dinner:",
                options=[
                    _opt("o1", "家に帰って、電気をつけて、少し掃除します。", "I return home, turn on the light, and clean a bit.", "correct", "t8", branch_label="Light & clean", feedback="Clean 帰って + つけて + 掃除します!"),
                    _opt("o2", "スーパーへ行って、野菜を買って、晩ご飯を食べます。", "I go to the supermarket, buy vegetables, and eat dinner.", "correct", "t8", branch_label="Cook dinner", feedback="Natural evening chain!"),
                    _opt("o3", "家に帰りて、電気をつけって、掃除します。", "Wrong て-forms.", "wrong", feedback="帰る is Godan る→って (帰って); つける is Ichidan (つけて)."),
                ],
            ),
            "t8": chat_turn(
                [_msg("いいですね！夜は友達と遊びますか。", "Nice! Do you hang out with friends at night?")],
                prompt="Answer using 遊ぶ → 遊んで or resting at home:",
                options=[
                    _opt("o1", "ときどき友達と遊んで、十時に家へ帰ります。", "Sometimes I hang out with friends and return home at 10.", "correct", "t9", branch_label="Hang out", feedback="Clean Godan ぶ→んで: 遊んで!"),
                    _opt("o2", "いいえ、疲れて、家でテレビを見ます。", "No, I'm tired, so I watch TV at home.", "correct", "t9", branch_label="Rest & TV", feedback="Natural Ichidan 疲れる → 疲れて!"),
                    _opt("o3", "友達と遊びて、帰ります。", "Wrong て-form of 遊ぶ.", "wrong", feedback="Godan む/ぶ/ぬ changes to んで: 遊んで."),
                ],
            ),
            "t9": chat_turn(
                [_msg("何時に寝ますか。寝る前に何をしますか。", "What time do you go to bed? What do you do before bed?")],
                prompt="Chain turning off lights/AC and going to bed:",
                options=[
                    _opt("o1", "電気を消して、十一時ごろ寝ます。", "I turn off the light and go to bed around 11.", "correct", "t10", branch_label="Light off, sleep", feedback="Clean Godan す→して: 消して!"),
                    _opt("o2", "窓を閉めて、エアコンを消して、寝ます。", "I close the window, turn off the AC, and sleep.", "correct", "t10", branch_label="Close & sleep", feedback="Crisp 3-action bedtime chain!"),
                    _opt("o3", "電気を消いて、寝ます。", "Wrong て-form of 消す.", "wrong", feedback="Godan す changes to して: 消して (NOT 消いて)!"),
                ],
            ),
            "t10": chat_turn(
                [_msg("とてもいい毎日ですね！私も明日、早く起きて勉強します。", "What a great routine! I'll wake up early and study tomorrow too.")],
                prompt="Close warmly with Lisa:",
                options=[
                    _opt("o1", "いいですね！明日もいっしょに勉強しましょう。", "Sounds great! Let's study together tomorrow too.", "correct", "end_a", branch_label="Study tomorrow", feedback="Warm encouraging wrap-up!"),
                    _opt("o2", "はい、ゆっくり休んでください。また明日！", "Yes, please rest well. See you tomorrow!", "correct", "end_b", branch_label="Rest well", feedback="Clean polite request 休んでください!"),
                    _opt("o3", "はい、早く起きて、窓を消してください。", "Nonsense verb.", "wrong", feedback="Use 閉めて or 開けて for windows."),
                ],
            ),
            "end_a": chat_turn(
                [_msg("はい！ありがとうございました。", "Yes! Thank you!")],
                is_end=True,
                end_summary="You narrated a complete morning-to-night routine chaining Godan, Ichidan, and irregular て-forms!",
            ),
            "end_b": chat_turn(
                [_msg("ありがとうございます！また明日。", "Thank you! See you tomorrow.")],
                is_end=True,
                end_summary="Clean end-to-end て-form storytelling across the whole day!",
            ),
        },
    )


def _lab55_chat04_borrowing() -> Dict[str, Any]:
    return _chat(
        "CHAT-N5-55-04",
        "Borrowing Items & Filling Out a Form",
        "You and your classmate John borrow study items and fill out a registration form neatly with names, addresses, and mailing steps.",
        "John",
        "J",
        "Classmate",
        {
            "t1": chat_turn(
                [
                    _msg("スミスさん、こんにちは。少し時間がありますか。", "Hi, Smith. Do you have a moment?"),
                    _msg("今、ペンがありません。", "I don't have a pen right now."),
                ],
                prompt="Offer to lend John a pen politely:",
                options=[
                    _opt("o1", "はい、だいじょうぶですよ。このペンをどうぞ。", "Yes, sure. Here is this pen.", "correct", "t2", branch_label="Lend pen", feedback="Clean, natural offer!"),
                    _opt("o2", "はい、ありますよ。これを持ってください。", "Yes, I have one. Please take this.", "correct", "t2", branch_label="Hand it over", feedback="Clean 持つ → 持ってください!"),
                    _opt("o3", "はい、ペンを貸してください。", "Asks John to lend YOU a pen.", "wrong", feedback="John doesn't have a pen — offer yours!"),
                ],
            ),
            "t2": chat_turn(
                [_msg("ありがとうございます！辞書も貸してください。", "Thank you! Please lend me a dictionary too.")],
                prompt="Hand over the dictionary politely and ask if he needs a notebook:",
                options=[
                    _opt("o1", "はい、どうぞ。ノートも貸しましょうか。", "Here you go. Shall I lend you a notebook too?", "correct", "t3", branch_label="Offer notebook", feedback="Friendly, natural offer!"),
                    _opt("o2", "はい、辞書をどうぞ。ゆっくり見ましょう。", "Here's the dictionary. Take your time looking.", "correct", "t3", branch_label="Take time", feedback="Warm, helpful response!"),
                    _opt("o3", "はい、辞書を貸してください。", "Wrong direction (asking back).", "wrong", feedback="John just asked YOU to lend it — say はい、どうぞ!"),
                ],
            ),
            "t3": chat_turn(
                [_msg("ありがとうございます！この紙に何を書きますか。", "Thank you! What do I write on this paper?")],
                prompt="Tell John to write his name and address cleanly:",
                options=[
                    _opt("o1", "ここに名前と住所をきれいに書いてください。", "Please write your name and address neatly here.", "correct", "t4_form", branch_label="Name & address", feedback="Clean な-adv きれいに + 書いてください!"),
                    _opt("o2", "ここに名前を書いて、住所も書いてください。", "Please write your name here, and write your address too.", "correct", "t4_step", branch_label="Step by step", feedback="Clean て-chain linking two writing steps!"),
                    _opt("o3", "ここに名前と書きて、住所を消してください。", "Wrong て-form & verb.", "wrong", feedback="書く → 書いて, and don't tell him to erase his address!"),
                ],
            ),
            "t4_form": chat_turn(
                [_msg("はい！漢字が難しいですが、ゆっくり書きます。", "Okay! Kanji is hard, so I'll write slowly.")],
                prompt="Reassure him and ask for his phone number too:",
                options=[
                    _opt("o1", "ゆっくり書いてください。あと、電話番号も書いてください。", "Please write slowly. Also, please write your phone number.", "correct", "t5", branch_label="Phone too", feedback="Clean double polite request!"),
                    _opt("o2", "ゆっくり書いでください。", "Voiced いで instead of いて.", "wrong", feedback="書く is unvoiced く → いて: 書いてください."),
                    _opt("o3", "早く消してください。", "Contradicts the form task.", "wrong", feedback="Ask him to write slowly and cleanly."),
                ],
            ),
            "t4_step": chat_turn(
                [_msg("分かりました！書きました。ちょっと見てください。", "Got it! I wrote it. Please take a look.")],
                prompt="Look at the form and give helpful feedback:",
                options=[
                    _opt("o1", "とてもきれいですね！ここにも名前を書いてください。", "Very neat! Please write your name here too.", "correct", "t5", branch_label="Neat + 1 more", feedback="Encouraging + clear follow-up request!"),
                    _opt("o2", "よく分かりません。もう一度大きく書いてください。", "I can't read it well. Please write it bigger once more.", "correct", "t5", branch_label="Write bigger", feedback="Natural use of もう一度 + 書いてください!"),
                    _opt("o3", "もう一度大きいで書いてください。", "Wrong adverb form.", "wrong", feedback="For い-adjectives as adverbs, drop い and add く: 大きく."),
                ],
            ),
            "t5": chat_turn(
                [_msg("はい、書きました！間違いはありませんか。", "Yes, I wrote it! Are there any mistakes?")],
                prompt="Confirm no mistakes and ask him to copy the paper:",
                options=[
                    _opt("o1", "いいえ、間違いはありません。これを一枚コピーしてください。", "No, there are no mistakes. Please make one copy of this.", "correct", "t6", branch_label="Copy 1", feedback="Clean classifier 一枚 + コピーしてください!"),
                    _opt("o2", "はい、間違いはありません。一枚コピーしてください。", "Contradicts はい/ありません.", "wrong", feedback="Answer いいえ when confirming there are NO mistakes!"),
                    _opt("o3", "いいえ、これをコピーりてください。", "Wrong verb form.", "wrong", feedback="する → して: コピーしてください."),
                ],
            ),
            "t6": chat_turn(
                [_msg("コピーしました！これを封筒と切手で出しますか。", "Copied! Should I send this with an envelope and stamp?")],
                prompt="Confirm and tell him to take it to the post office:",
                options=[
                    _opt("o1", "はい、封筒を買って、郵便局へ行ってください。", "Yes, please buy an envelope and go to the post office.", "correct", "t7", branch_label="Buy & go", feedback="Clean 買って + irregular 行ってください!"),
                    _opt("o2", "はい、これを持って、郵便局へ行ってください。", "Yes, please take this and go to the post office.", "correct", "t7", branch_label="Bring & go", feedback="Clean 持って + irregular 行ってください!"),
                    _opt("o3", "はい、これを持て、郵便局へ行きてください。", "Wrong て-forms.", "wrong", feedback="持つ → 持って; 行く → 行って!"),
                ],
            ),
            "t7": chat_turn(
                [_msg("分かりました！郵便局へ行って、出しますね。", "Got it! I'll go to the post office and send it.")],
                prompt="Ask John to email you afterwards or buy stamps:",
                options=[
                    _opt("o1", "ありがとうございます。郵便局から帰って、メールをください。", "Thank you. Please email me after you return from the post office.", "correct", "t8", branch_label="Email after", feedback="Clean 帰って + メールをください!"),
                    _opt("o2", "ありがとうございます。切手を三枚買って、来てください。", "Thank you. Please buy three stamps and come.", "correct", "t8", branch_label="Buy 3 stamps", feedback="Clean classifier 三枚 + て-chain!"),
                    _opt("o3", "郵便局から帰りて、メールをください。", "Wrong て-form of 帰る.", "wrong", feedback="帰る is Godan る→って: 帰ってください."),
                ],
            ),
            "t8": chat_turn(
                [_msg("分かりました！このペンと辞書は明日持ってきます。", "Got it! I'll bring this pen and dictionary back tomorrow.")],
                prompt="Reply warmly about returning the borrowed items:",
                options=[
                    _opt("o1", "はい、明日でいいですよ！今日は急いで帰ってくださいね。", "Yes, tomorrow is fine! Please head home quickly today.", "correct", "t9", branch_label="Tomorrow OK", feedback="Clean 急いで + 帰ってください!"),
                    _opt("o2", "はい、来週でもいいですよ。ゆっくりでだいじょうぶです。", "Yes, next week is fine too. No rush.", "correct", "t9", branch_label="No rush", feedback="Natural friendly reply!"),
                    _opt("o3", "はい、今日は急ぎて帰ってください。", "Wrong て-form of 急ぐ.", "wrong", feedback="Godan ぐ changes to いで: 急いでください."),
                ],
            ),
            "t9": chat_turn(
                [_msg("優しいですね！外は暗いですか。", "That's kind! Is it dark outside?")],
                prompt="Warn John about the dark and rain:",
                options=[
                    _opt("o1", "はい、少し暗いです。傘を持って、帰ってください。", "Yes, it's a bit dark. Take an umbrella and go home.", "correct", "t10", branch_label="Bring umbrella", feedback="Natural warm warning using 持って + 帰ってください!"),
                    _opt("o2", "いいえ、まだ明るいです。歩いて帰ってください。", "No, it's still bright. Walk home.", "correct", "t10", branch_label="Walk home", feedback="Clean 歩いて + 帰ってください!"),
                    _opt("o3", "はい、窓を閉めて、傘を消してください。", "Nonsense verb.", "wrong", feedback="Use 持って (bring/carry), not 消して (turn off)."),
                ],
            ),
            "t10": chat_turn(
                [_msg("はい！今日は本当にありがとうございました。", "Yes! Thank you so much for today.")],
                prompt="Wrap up politely with John:",
                options=[
                    _opt("o1", "いいえ、どういたしまして。また明日学校で！", "You're welcome. See you at school tomorrow!", "correct", "end_a", branch_label="See you", feedback="Polite, natural wrap-up!"),
                    _opt("o2", "はい、ありがとうございます。メールをください！", "Yes, thank you. Please send me an email!", "correct", "end_b", branch_label="Email close", feedback="Natural callback to the post-office task!"),
                    _opt("o3", "いいえ、辞書を消してください。", "Nonsense request.", "wrong", feedback="Accept John's thanks politely!"),
                ],
            ),
            "end_a": chat_turn(
                [_msg("はい、また明日！", "Yes, see you tomorrow!")],
                is_end=True,
                end_summary="You handled borrowing items, form instructions, and post-office sequencing cleanly!",
            ),
            "end_b": chat_turn(
                [_msg("分かりました。すぐメールします！", "Got it. I'll email you right away!")],
                is_end=True,
                end_summary="Crisp request-and-errand dialogue strictly within Nodes 01-54!",
            ),
        },
    )


def _lab55_chat05_cafe_errand() -> Dict[str, Any]:
    return _chat(
        "CHAT-N5-55-05",
        "Cafe Errand & Afternoon Plans",
        "You and Anna coordinate a cafe visit and afternoon errands — ordering coffee/food, choosing seats, and sequencing tasks cleanly.",
        "Anna",
        "A",
        "Friend",
        {
            "t1": chat_turn(
                [
                    _msg("こんにちは、スミスさん！今、駅前のカフェにいます。", "Hi, Smith! I'm at the cafe in front of the station right now."),
                    _msg("窓の近くの机がいいですか。", "Is a table near the window good?"),
                ],
                prompt="Confirm the window table and ask Anna to wait or drink first:",
                options=[
                    _opt("o1", "はい、窓の近くがいいです！少し待ってください。", "Yes, near the window is good! Please wait a bit.", "correct", "t2", branch_label="Window seat", feedback="Clean 待つ → 待ってください!"),
                    _opt("o2", "はい、窓の近くがいいです！先にコーヒーを飲んでください。", "Yes, near the window is good! Please drink coffee first.", "correct", "t2", branch_label="Go ahead", feedback="Thoughtful request using 飲む → 飲んでください!"),
                    _opt("o3", "はい、窓の近くで待ちてください。", "Wrong て-form of 待つ.", "wrong", feedback="Godan つ changes to って: 待ってください."),
                ],
            ),
            "t2": chat_turn(
                [_msg("分かりました。スミスさんは何を飲みますか。", "Got it. What will you drink, Smith?")],
                prompt="Ask Anna politely to buy a drink for you:",
                options=[
                    _opt("o1", "冷たいコーヒーを一つ買ってください。", "Please buy one cold coffee.", "correct", "t3_coffee", branch_label="Iced coffee", feedback="Clean counter 一つ + 買ってください!"),
                    _opt("o2", "温かいお茶を一つ買ってください。", "Please buy one hot tea.", "correct", "t3_coffee", branch_label="Hot tea", feedback="Clean counter 一つ + 買ってください!"),
                    _opt("o3", "ジュースを一本買いってください。", "Wrong て-form of 買う.", "wrong", feedback="Godan う → って: 買ってください (no い!)."),
                ],
            ),
            "t3_coffee": chat_turn(
                [_msg("いいですね！食べ物も買いますか。サンドイッチとケーキがあります。", "Nice! Should I buy food too? They have sandwiches and cake.")],
                prompt="Order a sandwich or cake politely (〜をください / 〜を買ってください):",
                options=[
                    _opt("o1", "サンドイッチを一つ買ってください。ケーキもお願いします。", "Please buy one sandwich. Cake too, please.", "correct", "t4", branch_label="Sandwich & cake", feedback="Natural cafe order!"),
                    _opt("o2", "ケーキを一つください。フォークもお願いします。", "Please give me one cake. A fork too, please.", "correct", "t4", branch_label="Cake & fork", feedback="Clean cafe vocabulary + ください!"),
                    _opt("o3", "サンドイッチを一枚貸してください。", "Wrong counter and verb.", "wrong", feedback="Use 一つ (general item) and ください/買ってください, not 貸して."),
                ],
            ),
            "t4": chat_turn(
                [_msg("はい、買いました！エアコンが少し寒いですね。", "Yes, I bought it! The AC is a bit cold, isn't it?")],
                prompt="Suggest closing the window or turning off the AC:",
                options=[
                    _opt("o1", "本当ですね。窓を閉めて、お茶を飲みましょう。", "True. Let's close the window and drink tea.", "correct", "t5", branch_label="Close window", feedback="Clean Ichidan 閉める → 閉めて!"),
                    _opt("o2", "本当ですね。エアコンを消しましょう。", "True. Let's turn off the AC.", "correct", "t5", branch_label="AC off", feedback="Clean Godan す→して: 消しましょう!"),
                    _opt("o3", "本当ですね。窓を消して、お茶を飲みましょう。", "Wrong verb for window.", "wrong", feedback="Use 閉めて (close) or 開けて (open) for windows."),
                ],
            ),
            "t5": chat_turn(
                [_msg("いいですね！カフェのあと、午後はどうしますか。", "Nice! After the cafe, what shall we do this afternoon?")],
                prompt="Sequence two afternoon errands with 〜て、〜:",
                options=[
                    _opt("o1", "郵便局へ行って、荷物を出して、スーパーで買い物をします。", "I'll go to the post office, send a package, and shop at the supermarket.", "correct", "t6_errand", branch_label="Post & shop", feedback="Crisp 3-action て-chain!"),
                    _opt("o2", "デパートへ行って、靴を見て、図書館へ行きます。", "I'll go to the dept store, look at shoes, and go to the library.", "correct", "t6_shop", branch_label="Dept & library", feedback="Clean irregular 行って + Ichidan 見て!"),
                    _opt("o3", "郵便局へ行きて、荷物を出します。", "Wrong て-form of 行く.", "wrong", feedback="行く is irregular: 行って (NOT 行きて)."),
                ],
            ),
            "t6_errand": chat_turn(
                [_msg("私も郵便局へ行きたいです！切手を五枚買います。", "I want to go to the post office too! I'll buy five stamps.")],
                prompt="Suggest preparing the envelope and address before going:",
                options=[
                    _opt("o1", "いいですね。封筒を持って、行きましょう。", "Good! Let's take the envelope and go.", "correct", "t7", branch_label="Take envelope", feedback="Clean 持つ → 持って!"),
                    _opt("o2", "いいですね。住所を書いて、行きましょう。", "Good! Let's write the address and go.", "correct", "t7", branch_label="Write address", feedback="Clean Godan く→いて: 書いて!"),
                    _opt("o3", "いいですね。住所を書いで、行きましょう。", "Voiced いで instead of いて.", "wrong", feedback="書く is unvoiced く → いて: 書いて."),
                ],
            ),
            "t6_shop": chat_turn(
                [_msg("図書館は静かでいいですね！本も借りますか。", "The library is nice and quiet! Are you borrowing a book too?")],
                prompt="Confirm borrowing books using て-chaining:",
                options=[
                    _opt("o1", "はい、本を借りて、レポートを書きます。", "Yes, I'll borrow a book and write my report.", "correct", "t7", branch_label="Borrow & write", feedback="Clean Ichidan 借りて + 書きます!"),
                    _opt("o2", "はい、静かに本を読んで、勉強します。", "Yes, I'll read quietly and study.", "correct", "t7", branch_label="Read quietly", feedback="Clean な-adv 静かに + 読んで!"),
                    _opt("o3", "はい、図書館で大きいこえで歌います。", "Inappropriate in a library!", "wrong", feedback="Keep activities quiet at the library (read, borrow, write)!"),
                ],
            ),
            "t7": chat_turn(
                [_msg("ゆうがた、晩ご飯はどうしますか。いっしょに食べますか。", "What about dinner in the evening? Shall we eat together?")],
                prompt="Sequence evening plans after the errands:",
                options=[
                    _opt("o1", "いいですね！駅前のレストランへ行って、カレーを食べましょう。", "Sounds great! Let's go to the restaurant by the station and eat curry.", "correct", "t8", branch_label="Curry dinner", feedback="Clean 行って + 食べましょう!"),
                    _opt("o2", "はい、スーパーで野菜と肉を買って、うちで食べましょう。", "Yes, let's buy vegetables and meat at the supermarket and eat at home.", "correct", "t8", branch_label="Home dinner", feedback="Natural て-chaining!"),
                    _opt("o3", "はい、スーパーで野菜を買いって、うちで食べます。", "Extra い before って.", "wrong", feedback="Drop い: 買います → 買って."),
                ],
            ),
            "t8": chat_turn(
                [_msg("楽しみですね！今、カフェのドアの近くですか。", "Looking forward to it! Are you near the cafe door now?")],
                prompt="Ask Anna to open the door or wait a second:",
                options=[
                    _opt("o1", "はい、外にいます。ドアを開けてください。", "Yes, I'm outside. Please open the door.", "correct", "t9", branch_label="Open door", feedback="Clean Ichidan 開けてください!"),
                    _opt("o2", "はい、もうカフェの前です。少し待ってください。", "Yes, I'm in front of the cafe now. Please wait a second.", "correct", "t9", branch_label="Wait a sec", feedback="Clean 待つ → 待ってください!"),
                    _opt("o3", "ドアを閉みて、待ってください。", "Wrong て-form & opposite action.", "wrong", feedback="Ask to open with 開けてください."),
                ],
            ),
            "t9": chat_turn(
                [_msg("見えました！ここですよ。荷物、重いですか。", "I see you! Over here. Is your bag heavy?")],
                prompt="Answer and thank her or ask her to hold your bag:",
                options=[
                    _opt("o1", "いいえ、だいじょうぶです！コーヒーをありがとうございます。", "No, it's fine! Thank you for the coffee.", "correct", "t10", branch_label="Thanks for coffee", feedback="Natural friendly reply!"),
                    _opt("o2", "はい、少し重いです。ちょっとこのバッグを持ってください。", "Yes, it's a bit heavy. Please hold this bag for a moment.", "correct", "t10", branch_label="Hold bag", feedback="Clean 持つ → 持ってください!"),
                    _opt("o3", "はい、このバッグを貸してください。", "Wrong verb.", "wrong", feedback="Use 持ってください (hold), not 貸してください (lend)."),
                ],
            ),
            "t10": chat_turn(
                [_msg("いいですよ！ゆっくり話して、出かけましょう。", "Sure! Let's talk comfortably and head out.")],
                prompt="Wrap up warmly with Anna:",
                options=[
                    _opt("o1", "はい！今日は楽しみですね。", "Yes! Today is going to be fun.", "correct", "end_a", branch_label="Excited close", feedback="Warm, natural wrap-up!"),
                    _opt("o2", "はい、ありがとうございます！よろしくお願いします。", "Yes, thank you! Looking forward to today.", "correct", "end_b", branch_label="Polite close", feedback="Natural polite wrap-up!"),
                    _opt("o3", "いいえ、コーヒーを飲んで、すぐ帰ってください。", "Rude & contradicts the plan.", "wrong", feedback="End warmly — you just sat down together!"),
                ],
            ),
            "end_a": chat_turn(
                [_msg("はい！まずはコーヒーを飲みましょう。", "Yes! First let's drink coffee.")],
                is_end=True,
                end_summary="You nailed cafe requests, door/window favors, and afternoon て-chaining!",
            ),
            "end_b": chat_turn(
                [_msg("こちらこそ！美味しいケーキですよ。", "Me too! The cake is delicious.")],
                is_end=True,
                end_summary="Smooth continuous cafe-and-errand dialogue strictly within Nodes 01-54!",
            ),
        },
    )


def build_lab_55() -> Dict[str, Any]:
    """N5-NODE-55: Classroom, Cafe & Street Requests (strictly Nodes 01-54)."""
    chats = [
        _lab55_chat01_classroom(),
        _lab55_chat02_station(),
        _lab55_chat03_daily_routine(),
        _lab55_chat04_borrowing(),
        _lab55_chat05_cafe_errand(),
    ]
    return build_conversation_lab_node(
        node_id="N5-NODE-55",
        batch_number=11,
        slug="conversation-milestone-lab-11",
        title="Conversation Lab: Classroom, Cafe & Street Requests",
        display_order=55,
        prerequisites=["N5-NODE-54"],
        pedagogical_focus="5 branching chats synthesizing Nodes 01-54: Godan/Ichidan/irregular て-form, 〜てください, and action sequencing 〜て、〜.",
        grammar_summary={
            "rule_id": "GR-N5-55",
            "name": "Conversation Lab: Classroom, Cafe & Street Requests",
            "syntax_pattern": "[V-て] ください / [V1-て]、[V2-ます]",
            "explanation": "Zero new vocabulary or kanji. 5 branching chats strictly limited to Nodes 01-54.",
            "particle_mechanics": "Reinforces て-form sound shifts (って/んで/いて/いで/して/行って/来て) across real requests.",
        },
        chats=chats,
    )


# ===========================================================================
# LAB 60: Rules, Museums & Living Updates (strictly Nodes 01-59)
# Adds: 〜てもいいですか, 〜てはいけません, progressive 〜ています, resultant states
# (住んでいます・結婚しています・着ています・履いています・知っています ↔ 知りません)
# NO ない-form yet!
# ===========================================================================


def _lab60_chat01_museum() -> Dict[str, Any]:
    return _chat(
        "CHAT-N5-60-01",
        "Touring the Art Museum",
        "You tour an art museum and check every rule politely with a staff member — entry, photos, touching art, running, sitting, phone use, food, and restrooms.",
        "Staff",
        "館",
        "Museum staff",
        {
            "t1": chat_turn(
                [
                    _msg("こんにちは。美術館へようこそ。", "Hello. Welcome to the art museum."),
                    _msg("何か質問がありますか。", "Do you have any questions?"),
                ],
                prompt="Ask politely if you may enter (〜てもいいですか):",
                options=[
                    _opt("o1", "こんにちは。ここに入ってもいいですか。", "Hello. May I enter here?", "correct", "t2", branch_label="Ask entry", feedback="Clean Godan る→って: 入ってもいいですか!"),
                    _opt("o2", "こんにちは。この部屋を見てもいいですか。", "Hello. May I view this room?", "correct", "t2", branch_label="Ask to view", feedback="Clean Ichidan 見る → 見てもいいですか!"),
                    _opt("o3", "こんにちは。ここに入りてもいいですか。", "Wrong て-form of 入る.", "wrong", feedback="入る is Godan る→って: 入ってもいいですか."),
                ],
            ),
            "t2": chat_turn(
                [_msg("はい、どうぞ。入ってもいいです。でも、この部屋で走ってはいけません。", "Yes, please go ahead. You may enter. But you must not run in this room.")],
                prompt="Acknowledge the no-running rule politely:",
                options=[
                    _opt("o1", "分かりました。走ってはいけませんね。", "Understood. No running, right?", "correct", "t3", branch_label="Confirm rule", feedback="Clean echo of the prohibition 〜てはいけません!"),
                    _opt("o2", "はい、ゆっくり歩きます。", "Yes, I will walk slowly.", "correct", "t3", branch_label="Walk slowly", feedback="Polite, practical acknowledgement!"),
                    _opt("o3", "分かりました。走ってもいいです。", "Contradicts the rule.", "wrong", feedback="The staff said 走ってはいけません (must NOT run)!"),
                ],
            ),
            "t3": chat_turn(
                [_msg("ありがとうございます。ほかに質問がありますか。", "Thank you. Do you have any other questions?")],
                prompt="Ask if you may take photos or use your camera:",
                options=[
                    _opt("o1", "すみません、ここで写真を撮ってもいいですか。", "Excuse me, may I take photos here?", "correct", "t4_photo", branch_label="Ask photo", feedback="Clean Godan る→って: 撮ってもいいですか!"),
                    _opt("o2", "すみません、ここでカメラを使ってもいいですか。", "Excuse me, may I use a camera here?", "correct", "t4_cam", branch_label="Ask camera", feedback="Clean Godan う→って: 使ってもいいですか!"),
                    _opt("o3", "すみません、写真を撮ってはいいですか。", "Mixes は with いい.", "wrong", feedback="Use も for permission (〜てもいいですか), は for prohibition (〜てはいけません)."),
                ],
            ),
            "t4_photo": chat_turn(
                [_msg("いいえ、ここで写真を撮ってはいけません。絵が古いです。", "No, you must not take photos here. The paintings are old.")],
                prompt="Acknowledge and ask about using your phone:",
                options=[
                    _opt("o1", "分かりました。では、スマホを使ってもいいですか。", "Got it. Then may I use my phone?", "correct", "t5", branch_label="Ask phone", feedback="Clean follow-up permission check!"),
                    _opt("o2", "分かりました。写真は撮りません。", "Got it. I won't take photos.", "correct", "t5", branch_label="Won't take", feedback="Clean polite compliance!"),
                    _opt("o3", "はい、撮ってもいいのですね。", "Ignores the prohibition.", "wrong", feedback="They said 撮ってはいけません (must NOT take photos)!"),
                ],
            ),
            "t4_cam": chat_turn(
                [_msg("いいえ、カメラを使ってはいけません。スマホもいけません。", "No, you must not use a camera. Phones are not allowed either.")],
                prompt="Acknowledge politely:",
                options=[
                    _opt("o1", "分かりました。バッグに持っていてもいいですか。", "Got it. May I keep it in my bag?", "correct", "t5", branch_label="Keep in bag", feedback="Clean resultant state + permission 持っていてもいいですか!"),
                    _opt("o2", "分かりました。カメラは使いません。", "Got it. I won't use the camera.", "correct", "t5", branch_label="Won't use", feedback="Clear compliance!"),
                    _opt("o3", "いいえ、カメラを使ってもいいです。", "Contradicts the rule.", "wrong", feedback="Staff prohibited camera use!"),
                ],
            ),
            "t5": chat_turn(
                [_msg("あの有名な絵の近くですよ。気をつけてください。", "You're near that famous painting. Please be careful.")],
                prompt="Ask if you may touch the painting or stand close:",
                options=[
                    _opt("o1", "すみません、この絵に触ってもいいですか。", "Excuse me, may I touch this painting?", "correct", "t6", branch_label="Ask touch", feedback="Clean Godan る→って: 触ってもいいですか!"),
                    _opt("o2", "すみません、ここに立って見てもいいですか。", "Excuse me, may I stand here and look?", "correct", "t6", branch_label="Ask stand", feedback="Clean て-chain permission!"),
                    _opt("o3", "すみません、この絵に触りてもいいですか。", "Wrong て-form of 触る.", "wrong", feedback="触る is Godan る→って: 触ってもいいですか."),
                ],
            ),
            "t6": chat_turn(
                [_msg("絵には触ってはいけません！でも、静かに見てもいいですよ。", "You must not touch the painting! But you may view it quietly.")],
                prompt="Apologize politely and acknowledge the rule:",
                options=[
                    _opt("o1", "失礼しました。触ってはいけませんね。", "Excuse me. I must not touch it.", "correct", "t7", branch_label="Apologize", feedback="Polite apology + prohibition echo!"),
                    _opt("o2", "分かりました。静かに見ます。", "Understood. I will look quietly.", "correct", "t7", branch_label="View quietly", feedback="Clean な-adv 静かに!"),
                    _opt("o3", "はい、触ってもいいのですね。", "Contradicts the staff.", "wrong", feedback="触ってはいけません means DO NOT touch!"),
                ],
            ),
            "t7": chat_turn(
                [_msg("椅子がありますね。少し疲れましたか。", "There are chairs there. Are you a little tired?")],
                prompt="Ask if you may sit on the chair:",
                options=[
                    _opt("o1", "はい、少し疲れました。ここに座ってもいいですか。", "Yes, I'm a bit tired. May I sit here?", "correct", "t8", branch_label="Ask sit", feedback="Clean Godan る→って: 座ってもいいですか!"),
                    _opt("o2", "はい、少し座って休んでもいいですか。", "Yes, may I sit and rest a bit?", "correct", "t8", branch_label="Sit & rest", feedback="Smooth permission request!"),
                    _opt("o3", "はい、ここに座りてもいいですか。", "Wrong て-form of 座る.", "wrong", feedback="座る is Godan る→って: 座ってもいいですか."),
                ],
            ),
            "t8": chat_turn(
                [_msg("はい、座ってもいいですよ。でも、ここで食べてはいけません。", "Yes, you may sit. But you must not eat here.")],
                prompt="Ask if you may drink water here or where to eat:",
                options=[
                    _opt("o1", "分かりました。水も飲んではいけませんか。", "Got it. May I not drink water either?", "correct", "t9", branch_label="Check water", feedback="Clean Godan む→んで: 飲んではいけませんか!"),
                    _opt("o2", "分かりました。食べ物はどこで食べてもいいですか。", "Got it. Where may I eat food?", "correct", "t9", branch_label="Where to eat", feedback="Great practical question using 〜てもいいですか!"),
                    _opt("o3", "分かりました。ここで食べてもいいのですね。", "Contradicts the rule.", "wrong", feedback="They said 食べてはいけません (no eating here)!"),
                ],
            ),
            "t9": chat_turn(
                [_msg("一階のカフェで食べてもいいですよ。トイレも一階にあります。", "You may eat at the first-floor cafe. The restroom is also on the first floor.")],
                prompt="Ask one final museum question (restroom / smoking):",
                options=[
                    _opt("o1", "ありがとうございます。ここは禁煙ですか。", "Thank you. Is it non-smoking here?", "correct", "t10", branch_label="Ask smoking", feedback="Natural use of 禁煙!"),
                    _opt("o2", "分かりました。カフェへ行って、トイレを使ってもいいですか。", "Got it. May I go to the cafe and use the restroom?", "correct", "t10", branch_label="Cafe & restroom", feedback="Clean て-chain + 使ってもいいですか!"),
                    _opt("o3", "はい、ここで吸ってもいいですか。", "Inappropriate inside an art museum room.", "wrong", feedback="Check 禁煙 or ask where the cafe is politely."),
                ],
            ),
            "t10": chat_turn(
                [_msg("はい、美術館の中は禁煙です。吸ってはいけません。ゆっくり見てください。", "Yes, it is non-smoking inside the museum. You must not smoke. Please enjoy your visit.")],
                prompt="Thank the staff and wrap up:",
                options=[
                    _opt("o1", "ありがとうございました！静かに見ます。", "Thank you very much! I will look quietly.", "correct", "end_a", branch_label="Warm close", feedback="Polite, natural museum wrap-up!"),
                    _opt("o2", "たくさん質問して、失礼しました。ありがとうございます！", "Sorry for asking so many questions. Thank you!", "correct", "end_b", branch_label="Polite close", feedback="Very natural Japanese politeness!"),
                    _opt("o3", "はい、吸ってもいいのですね。ありがとう！", "Contradicts 禁煙.", "wrong", feedback="吸ってはいけません means smoking is prohibited."),
                ],
            ),
            "end_a": chat_turn(
                [_msg("いいえ、どういたしまして！", "You're very welcome!")],
                is_end=True,
                end_summary="You navigated museum permissions (〜てもいい) and prohibitions (〜てはいけない) cleanly!",
            ),
            "end_b": chat_turn(
                [_msg("いいえ、いつでも質問してくださいね。", "Not at all, please ask anytime.")],
                is_end=True,
                end_summary="Complete polite museum-tour dialogue strictly within Nodes 01-59!",
            ),
        },
    )


def _lab60_chat02_right_now() -> Dict[str, Any]:
    return _chat(
        "CHAT-N5-60-02",
        "Live Check-In: Right Now",
        "Maria texts you for a live back-and-forth check-in about what each of you is doing at this exact moment using progressive 〜ています.",
        "Maria",
        "M",
        "Friend",
        {
            "t1": chat_turn(
                [
                    _msg("スミスさん、今、何をしていますか。", "Smith, what are you doing right now?"),
                    _msg("私はコーヒーを飲んでいます。", "I'm drinking coffee."),
                ],
                prompt="Say what you are doing right now (〜ています):",
                options=[
                    _opt("o1", "今、料理を作っています。", "I'm making food right now.", "correct", "t2_cook", branch_label="Cooking", feedback="Clean progressive 〜ています for an ongoing action!"),
                    _opt("o2", "今、音楽を聞いています。", "I'm listening to music right now.", "correct", "t2_music", branch_label="Music", feedback="Clean progressive 聞いて + います!"),
                    _opt("o3", "今、料理を作ります。", "Non-past habitual instead of right now.", "wrong", feedback="For an action happening RIGHT NOW, use 〜ています."),
                ],
            ),
            "t2_cook": chat_turn(
                [_msg("いいですね！何を作っていますか。", "Nice! What are you making?")],
                prompt="Tell Maria what dish you are cooking right now:",
                options=[
                    _opt("o1", "カレーとサラダを作っています。", "I'm making curry and salad.", "correct", "t3", branch_label="Curry & salad", feedback="Clean ongoing 〜ています!"),
                    _opt("o2", "魚と野菜を洗っています。これから作ります。", "I'm washing fish and vegetables. I'll cook next.", "correct", "t3", branch_label="Washing", feedback="Clean Godan う→って (洗っています)!"),
                    _opt("o3", "カレーを作てはいけません。", "Wrong grammar (prohibition).", "wrong", feedback="Use 〜ています for an ongoing action."),
                ],
            ),
            "t2_music": chat_turn(
                [_msg("いいですね！どんな音楽を聞いていますか。", "Nice! What kind of music are you listening to?")],
                prompt="Describe the music or singing right now:",
                options=[
                    _opt("o1", "日本の歌を聞いています。少し歌っています。", "I'm listening to Japanese songs. I'm singing a little.", "correct", "t3", branch_label="Songs", feedback="Clean 聞いて + 歌っています!"),
                    _opt("o2", "有名なピアノの曲を聞いています。", "I'm listening to a famous piano piece.", "correct", "t3", branch_label="Piano", feedback="Clean 有名な + 聞いています!"),
                    _opt("o3", "日本の歌を聞きています。", "Wrong て-form of 聞く.", "wrong", feedback="Godan く changes to いて: 聞いています."),
                ],
            ),
            "t3": chat_turn(
                [_msg("私は今、部屋で漢字を練習しています。難しいですね。", "I'm practicing kanji in my room right now. It's hard.")],
                prompt="Comment warmly about her studying right now:",
                options=[
                    _opt("o1", "どの漢字を練習していますか。", "Which kanji are you practicing?", "correct", "t4", branch_label="Which kanji", feedback="Natural progressive question!"),
                    _opt("o2", "レポートも書いていますか。", "Are you writing a report too?", "correct", "t4", branch_label="Report?", feedback="Natural 〜ています question!"),
                    _opt("o3", "漢字を練習してはいけませんね。", "Prohibition doesn't fit!", "wrong", feedback="Encourage her — use 〜ています."),
                ],
            ),
            "t4": chat_turn(
                [_msg("「禁煙」と「駐車」を練習しています。犬が隣で寝ています。", "I'm practicing 'no smoking' and 'parking'. My dog is sleeping next to me.")],
                prompt="React warmly to the dog and mention what someone else is doing:",
                options=[
                    _opt("o1", "かわいいですね！私の猫も椅子の上で寝ています。", "Cute! My cat is sleeping on the chair too.", "correct", "t5", branch_label="Cat sleeping", feedback="Clean Ichidan 寝る → 寝ています!"),
                    _opt("o2", "いいですね！今、家族はテレビを見ています。", "Nice! My family is watching TV right now.", "correct", "t5", branch_label="Family TV", feedback="Clean Ichidan 見る → 見ています!"),
                    _opt("o3", "犬は椅子の上で寝りています。", "Wrong て-form of 寝る.", "wrong", feedback="寝る is Ichidan: drop る + ています → 寝ています."),
                ],
            ),
            "t5": chat_turn(
                [_msg("外は雨が降っていますか。", "Is it raining outside right now?")],
                prompt="Describe the current weather using 降っています:",
                options=[
                    _opt("o1", "はい、少し雨が降っています。", "Yes, it's raining a little right now.", "correct", "t6", branch_label="Raining", feedback="Weather happening right now uses 降っています!"),
                    _opt("o2", "いいえ、今は降っていません。晴れています。", "No, it's not raining now. It's sunny.", "correct", "t6", branch_label="Not raining", feedback="Clean negative ongoing aspect 降っていません!"),
                    _opt("o3", "はい、雨が降ります。", "Sounds like future forecast, not right now.", "wrong", feedback="Use 降っています for rain falling right now."),
                ],
            ),
            "t6": chat_turn(
                [_msg("そうですか。今、家族は何をしていますか。", "I see. What is your family doing right now?")],
                prompt="Describe what your family is doing right now:",
                options=[
                    _opt("o1", "母は皿を洗っています。父は本を読んでいます。", "My mom is washing dishes. My dad is reading a book.", "correct", "t7", branch_label="Mom & dad", feedback="Great pair of progressive verbs: 洗っています + 読んでいます!"),
                    _opt("o2", "兄はギターを練習しています。私は歌を歌っています。", "My brother is practicing guitar. I'm singing a song.", "correct", "t7", branch_label="Brother guitar", feedback="Clean progressive verbs with 練習しています + 歌っています!"),
                    _opt("o3", "父は本を読みています。", "Wrong て-form of 読む.", "wrong", feedback="Godan む changes to んで: 読んでいます."),
                ],
            ),
            "t7": chat_turn(
                [_msg("賑やかな家ですね！私の兄も電話で話しています。", "What a lively house! My brother is talking on the phone too.")],
                prompt="Ask who he's talking to or share what you're writing:",
                options=[
                    _opt("o1", "そうですか。友達と話していますか。", "I see. Is he talking with a friend?", "correct", "t8", branch_label="Talking to friend", feedback="Clean Godan す→しています: 話しています!"),
                    _opt("o2", "今、私も友達にメールを書いています。", "I'm writing an email to a friend right now too.", "correct", "t8", branch_label="Writing email", feedback="Clean Godan く→いています: 書いています!"),
                    _opt("o3", "友達と話していませんか。", "Odd negative question here.", "wrong", feedback="Ask affirmatively: 話していますか."),
                ],
            ),
            "t8": chat_turn(
                [_msg("はい、話しています！スミスさんはもうご飯を食べていますか。", "Yes, he's talking! Are you eating already, Smith?")],
                prompt="Answer with progressive / negative progressive:",
                options=[
                    _opt("o1", "いいえ、まだ作っていません。これから作ります。", "No, I haven't made it yet. I'll make it now.", "correct", "t9", branch_label="Not yet", feedback="Natural まだ + 作っていません!"),
                    _opt("o2", "はい、今、美味しいサラダを食べています。", "Yes, I'm eating a delicious salad right now.", "correct", "t9", branch_label="Eating now", feedback="Clean ongoing progressive 食べています!"),
                    _opt("o3", "いいえ、もう食べてはいけません。", "Prohibition instead of status.", "wrong", feedback="Use 食べていません for 'not eating'."),
                ],
            ),
            "t9": chat_turn(
                [_msg("私も今、晩ご飯を作っています！", "I'm making dinner right now too!")],
                prompt="Ask what Maria is making or mention listening to music:",
                options=[
                    _opt("o1", "いいですね！今、音楽を聞いて、作っています。", "Nice! I'm listening to music and cooking right now.", "correct", "t10", branch_label="Cook & music", feedback="Clean て-chaining with 作っています!"),
                    _opt("o2", "いいですね！何を作っていますか。", "Nice! What are you making?", "correct", "t10", branch_label="Ask meal", feedback="Natural ongoing question!"),
                    _opt("o3", "晩ご飯を作ってはいけません。", "Prohibition doesn't fit!", "wrong", feedback="Keep the check-in friendly!"),
                ],
            ),
            "t10": chat_turn(
                [_msg("ラーメンを作っています！またあとで話しましょう。", "I'm making ramen! Let's talk again later.")],
                prompt="Close the check-in warmly:",
                options=[
                    _opt("o1", "はい！美味しいラーメンを食べてください。またあとで！", "Yes! Enjoy your delicious ramen. Talk later!", "correct", "end_a", branch_label="Enjoy ramen", feedback="Warm natural wrap-up!"),
                    _opt("o2", "いいですね！またあとでメールしますね。", "Nice! I'll email you later!", "correct", "end_b", branch_label="Email later", feedback="Friendly live-chat ending!"),
                    _opt("o3", "ラーメンを食べてはいけません！", "Random prohibition.", "wrong", feedback="Wish Maria a good meal!"),
                ],
            ),
            "end_a": chat_turn(
                [_msg("ありがとうございます！またね。", "Thanks! See you.")],
                is_end=True,
                end_summary="You nailed live progressive actions using 〜ています across everyday verbs!",
            ),
            "end_b": chat_turn(
                [_msg("はい、またあとで！", "Yes, talk later!")],
                is_end=True,
                end_summary="Natural real-time texting check-in strictly within Nodes 01-59!",
            ),
        },
    )


def _lab60_chat03_catchup() -> Dict[str, Any]:
    return _chat(
        "CHAT-N5-60-03",
        "Catching Up with an Old Friend",
        "You catch up with your old friend Ken — talking about where you live, work, marriage, owning pets/cars, and mutual friends (知っています ↔ 知りません).",
        "Ken",
        "K",
        "Old friend",
        {
            "t1": chat_turn(
                [
                    _msg("スミスさん、おひさしぶりです！元気ですか。", "Long time no see, Smith! Are you well?"),
                    _msg("今、どこに住んでいますか。", "Where do you live now?"),
                ],
                prompt="Answer where you currently live (resultant state 住んでいます):",
                options=[
                    _opt("o1", "おひさしぶりです！今、東京に住んでいます。", "Long time no see! I live in Tokyo now.", "correct", "t2", branch_label="Tokyo", feedback="Current residence ALWAYS uses 住んでいます!"),
                    _opt("o2", "元気ですよ！駅の近くに住んでいます。", "I'm well! I live near the station.", "correct", "t2", branch_label="Near station", feedback="Clean location に + 住んでいます!"),
                    _opt("o3", "今、東京に住みます。", "Sounds like future intent, not current state.", "wrong", feedback="Use 住んでいます for where you currently live."),
                ],
            ),
            "t2": chat_turn(
                [_msg("東京ですか！いいですね。私は大阪に住んでいます。", "Tokyo! Nice. I live in Osaka.")],
                prompt="Ask Ken about his work (働いています):",
                options=[
                    _opt("o1", "大阪は賑やかですね。今、どこで働いていますか。", "Osaka is lively. Where are you working now?", "correct", "t3", branch_label="Ask work", feedback="Clean action location で + 働いています!"),
                    _opt("o2", "そうですか！ケンさんはまだ会社で働いていますか。", "I see! Are you still working at the company, Ken?", "correct", "t3", branch_label="Still there?", feedback="Natural resultant state check!"),
                    _opt("o3", "大阪に働いていますか。", "Uses に for work location.", "wrong", feedback="Actions like working take で: 大阪で働いていますか."),
                ],
            ),
            "t3": chat_turn(
                [_msg("はい、銀行で働いています。スミスさんは？", "Yes, I work at a bank. How about you, Smith?")],
                prompt="Tell Ken where you work or study right now:",
                options=[
                    _opt("o1", "私は東京の会社で働いています。", "I work at a company in Tokyo.", "correct", "t4", branch_label="Company", feedback="Clean で + 働いています!"),
                    _opt("o2", "私は大学で日本語を勉強しています。", "I'm studying Japanese at university.", "correct", "t4", branch_label="University", feedback="Clean ongoing status 勉強しています!"),
                    _opt("o3", "私は東京の会社で働きています。", "Wrong て-form of 働く.", "wrong", feedback="Godan く changes to いて: 働いています."),
                ],
            ),
            "t4": chat_turn(
                [_msg("すごいですね！スミスさんは車を持っていますか。", "Awesome! Do you own a car, Smith?")],
                prompt="Answer with 持っています / 持っていません:",
                options=[
                    _opt("o1", "いいえ、車は持っていません。電車が便利です。", "No, I don't own a car. Trains are convenient.", "correct", "t5", branch_label="No car", feedback="Clean negative state 持っていません!"),
                    _opt("o2", "はい、小さい車を持っています。", "Yes, I own a small car.", "correct", "t5", branch_label="Small car", feedback="Possession state uses 持っています!"),
                    _opt("o3", "いいえ、車を待ちません。", "No, I don't wait for a car.", "wrong", feedback="Confuses 待つ (wait) with 持つ (own). Use 持っていません (do not own/have)."),
                ],
            ),
            "t5": chat_turn(
                [_msg("そうですか！犬や猫はいますか。", "I see! Do you have a dog or a cat?")],
                prompt="Answer about pets using います / いません:",
                options=[
                    _opt("o1", "はい、白い猫がいます。とても静かです。", "Yes, I have a white cat. Very quiet.", "correct", "t6", branch_label="White cat", feedback="Clean animate existence います!"),
                    _opt("o2", "はい、小さい犬がいます。とても元気です。", "Yes, I have a small dog. Very energetic.", "correct", "t6", branch_label="Dog", feedback="Animate existence います + 元気です!"),
                    _opt("o3", "いいえ、ありません。", "Uses ありません for animals.", "wrong", feedback="Use いません for animate beings (dogs/cats)!"),
                ],
            ),
            "t6": chat_turn(
                [_msg("ところで、田中さんを知っていますか。", "By the way, do you know Tanaka-san?")],
                prompt="Answer using 知っています or its critical negative exception 知りません!",
                options=[
                    _opt("o1", "いいえ、知りません。どんな方ですか。", "No, I don't know them. What kind of person are they?", "correct", "t7_no", branch_label="Exception 知りません", feedback="Critical N5 rule: negative of 知っています is ALWAYS 知りません!"),
                    _opt("o2", "はい、知っています。大学の友達です。", "Yes, I know them. They're a university friend.", "correct", "t7_yes", branch_label="Know them", feedback="Clean affirmative resultant state 知っています!"),
                    _opt("o3", "いいえ、知っていません。", "Classic textbook error!", "wrong", feedback="NEVER say 知っていません — always use 知りません!"),
                ],
            ),
            "t7_no": chat_turn(
                [_msg("大学の友達です。今、結婚しています。", "A university friend. They're married now.")],
                prompt="React with surprise and ask about children or marriage:",
                options=[
                    _opt("o1", "本当ですか！子供がいますか。", "Really! Do they have children?", "correct", "t8", branch_label="Ask kids", feedback="Natural catch-up question!"),
                    _opt("o2", "本当ですか！もう結婚していますか。", "Really! Are they already married?", "correct", "t8", branch_label="Confirm married", feedback="Clean resultant state 結婚しています!"),
                    _opt("o3", "本当ですか！もう結婚しますか。", "Means 'will get married' instead of 'is married'.", "wrong", feedback="Use 結婚しています for current marital status."),
                ],
            ),
            "t7_yes": chat_turn(
                [_msg("すごい！田中さんは今、結婚していますよ。知っていましたか。", "Awesome! Tanaka-san is married now. Did you know?")],
                prompt="Reply whether you knew (知っていました / 知りませんでした):",
                options=[
                    _opt("o1", "いいえ、知りませんでした！いいですね。", "No, I didn't know! That's nice.", "correct", "t8", branch_label="Didn't know", feedback="Clean past negative exception: 知りませんでした!"),
                    _opt("o2", "はい、知っていました。大阪に住んでいますか。", "Yes, I knew. Do they live in Osaka?", "correct", "t8", branch_label="Knew", feedback="Natural follow-up with 住んでいますか!"),
                    _opt("o3", "いいえ、知っていませんでした。", "Classic textbook error!", "wrong", feedback="Always use 知りませんでした, NEVER 知っていませんでした!"),
                ],
            ),
            "t8": chat_turn(
                [_msg("はい、子供が一人います。スミスさんは結婚していますか。", "Yes, they have one child. Are you married, Smith?")],
                prompt="Answer honestly using 結婚しています / 結婚していません:",
                options=[
                    _opt("o1", "いいえ、まだ結婚していません。", "No, I'm not married yet.", "correct", "t9", branch_label="Not married", feedback="Clean negative resultant state 結婚していません!"),
                    _opt("o2", "はい、結婚しています。去年の夏に結婚しました。", "Yes, I'm married. I got married last summer.", "correct", "t9", branch_label="Married", feedback="Great contrast: state 結婚しています vs event 結婚しました!"),
                    _opt("o3", "いいえ、まだ結婚しません。", "Future negation instead of current state.", "wrong", feedback="Use 結婚していません for current marital status."),
                ],
            ),
            "t9": chat_turn(
                [_msg("そうですか！ジョンさんの住所を知っていますか。", "I see! Do you know John's address?")],
                prompt="Reply using 知っています or 知りません:",
                options=[
                    _opt("o1", "いいえ、知りません。電話番号も知りません。", "No, I don't know it. I don't know his phone number either.", "correct", "t10", branch_label="Don't know", feedback="Spot-on double 知りません!"),
                    _opt("o2", "はい、知っています。あとでメールで教えます。", "Yes, I know it. I'll tell you by email later.", "correct", "t10", branch_label="Know address", feedback="Clean 知っています + follow-up!"),
                    _opt("o3", "いいえ、知っていません。", "Classic textbook error!", "wrong", feedback="NEVER say 知っていません — always say 知りません!"),
                ],
            ),
            "t10": chat_turn(
                [_msg("ありがとうございます！こんど、東京で会いましょう。", "Thanks! Let's meet in Tokyo sometime.")],
                prompt="Accept warmly and wrap up the catch-up:",
                options=[
                    _opt("o1", "はい、ぜひ！田中さんとも会いたいですね。", "Yes, definitely! I'd love to meet Tanaka-san too.", "correct", "end_a", branch_label="Meet all", feedback="Warm natural catch-up ending!"),
                    _opt("o2", "はい、東京で待っています！またメールをください。", "Yes, I'll be waiting in Tokyo! Please email me.", "correct", "end_b", branch_label="Waiting in Tokyo", feedback="Clean resultant state 待っています!"),
                    _opt("o3", "いいえ、東京に住んでいません。", "Contradicts your first message!", "wrong", feedback="Stay consistent — you live in Tokyo!"),
                ],
            ),
            "end_a": chat_turn(
                [_msg("はい！楽しみにしています。", "Yes! I'm looking forward to it.")],
                is_end=True,
                end_summary="You nailed 住んでいます, 結婚しています, 持っています, and 知っています ↔ 知りません!",
            ),
            "end_b": chat_turn(
                [_msg("分かりました！すぐメールします。", "Got it! I'll email you soon.")],
                is_end=True,
                end_summary="Great life-update dialogue strictly within Nodes 01-59!",
            ),
        },
    )


def _lab60_chat04_street_rules() -> Dict[str, Any]:
    return _chat(
        "CHAT-N5-60-04",
        "Parking, Smoking & Street Rules",
        "You and Tom drive to a busy shop area and carefully check parking, smoking, eating, sitting, entering, and waiting rules.",
        "Tom",
        "T",
        "Friend",
        {
            "t1": chat_turn(
                [
                    _msg("スミスさん、ここに着きました！", "Smith, we arrived here!"),
                    _msg("ここに車を止めてもいいですか。", "May I park the car here?"),
                ],
                prompt="Tell Tom no — parking is prohibited here:",
                options=[
                    _opt("o1", "いいえ、止めてはいけません。ここは駐車禁止です。", "No, you must not park here. Parking is prohibited here.", "correct", "t2", branch_label="Cite sign", feedback="Direct prohibition + 駐車禁止!"),
                    _opt("o2", "いいえ、ここに止めてはいけません。", "No, you must not park here.", "correct", "t2", branch_label="Direct refusal", feedback="Matches the 〜てもいいですか question cleanly!"),
                    _opt("o3", "はい、止めてはいけません。", "Contradicts はい.", "wrong", feedback="Use いいえ to refuse permission!"),
                ],
            ),
            "t2": chat_turn(
                [_msg("そうですか！店の後ろに止めてもいいですか。", "Oh! May I park behind the shop?")],
                prompt="Grant permission politely:",
                options=[
                    _opt("o1", "はい、店の後ろは止めてもいいです。", "Yes, you may park behind the shop.", "correct", "t3", branch_label="Grant behind", feedback="Clean permission grant 〜てもいいです!"),
                    _opt("o2", "はい、いいですよ。あそこに止めてもいいです。", "Yes, that's fine. You may park over there.", "correct", "t3", branch_label="Allow there", feedback="Clean permission grant 〜てもいいです!"),
                    _opt("o3", "はい、止めてはいけません。", "Contradicts はい.", "wrong", feedback="Use 〜てもいいです when granting permission!"),
                ],
            ),
            "t3": chat_turn(
                [_msg("はい、止めました！ここは禁煙ですか。", "Yes, parked! Is this area non-smoking?")],
                prompt="Confirm it is non-smoking and smoking is prohibited:",
                options=[
                    _opt("o1", "はい、禁煙です。吸ってはいけません。", "Yes, it's non-smoking. You must not smoke.", "correct", "t4", branch_label="No smoking", feedback="Clean Godan う→って: 吸ってはいけません!"),
                    _opt("o2", "はい、ここで吸ってはいけませんよ。", "Yes, you must not smoke here.", "correct", "t4", branch_label="Prohibition", feedback="Direct, polite rule reminder!"),
                    _opt("o3", "いいえ、吸ってはいけません。", "Contradicts いいえ.", "wrong", feedback="Start with はい since it IS non-smoking."),
                ],
            ),
            "t4": chat_turn(
                [_msg("分かりました。煙はよくないですね。あの店の前に立ってもいいですか。", "Got it. Smoke isn't good. May I stand in front of that shop?")],
                prompt="Grant permission or remind him not to block the door:",
                options=[
                    _opt("o1", "はい、立ってもいいです。でも、ドアの前に立ってはいけません。", "Yes, you may stand. But you must not stand right in front of the door.", "correct", "t5", branch_label="Allow + nuance", feedback="Great contrast of 〜てもいい and 〜てはいけません!"),
                    _opt("o2", "はい、いいですよ。右に立ってもいいです。", "Yes, that's fine. You may stand on the right.", "correct", "t5", branch_label="Stand right", feedback="Polite, practical permission!"),
                    _opt("o3", "はい、立ちてもいいです。", "Wrong て-form of 立つ.", "wrong", feedback="立つ is Godan つ→って: 立ってもいいです."),
                ],
            ),
            "t5": chat_turn(
                [_msg("分かりました。ここで走ってもいいですか。", "Got it. May I run here?")],
                prompt="Tell Tom no running on the crowded street:",
                options=[
                    _opt("o1", "いいえ、人が多いです。走ってはいけません。", "No, there are lots of people. You must not run.", "correct", "t6", branch_label="No running", feedback="Clean 人が多い + 走ってはいけません!"),
                    _opt("o2", "いいえ、危ないです。走ってはいけません。", "No, it's dangerous. You must not run.", "correct", "t6", branch_label="Dangerous", feedback="Clean 危ない + prohibition!"),
                    _opt("o3", "いいえ、走りてはいけません。", "Wrong て-form of 走る.", "wrong", feedback="走る is Godan る→って: 走ってはいけません."),
                ],
            ),
            "t6": chat_turn(
                [_msg("はい、ゆっくり歩きます。店の前の椅子に座ってもいいですか。", "Yes, I'll walk slowly. May I sit on the chair in front of the shop?")],
                prompt="Confirm he may sit on the chair:",
                options=[
                    _opt("o1", "はい、どうぞ。座ってもいいです。", "Yes, please. You may sit.", "correct", "t7_sit", branch_label="May sit", feedback="Clean permission grant with 座ってもいいです!"),
                    _opt("o2", "はい、でも品物に触ってはいけませんよ。", "Yes, but you must not touch the goods.", "correct", "t7_goods", branch_label="Sit, no touch", feedback="Great combo of permission + prohibition!"),
                    _opt("o3", "はい、座ってはいけません。", "Yes, you must not sit.", "wrong", feedback="Contradicts はい — use 座ってもいいです to allow sitting."),
                ],
            ),
            "t7_sit": chat_turn(
                [_msg("ありがとうございます！ここで飲み物を飲んでもいいですか。", "Thanks! May I drink something here?")],
                prompt="Reply about drinking outside vs inside the shop:",
                options=[
                    _opt("o1", "外はいいです。でも、店の中で飲んではいけません。", "Outside is fine. But you must not drink inside the shop.", "correct", "t8", branch_label="Outside OK", feedback="Clean Godan む→んで: 飲んではいけません!"),
                    _opt("o2", "はい、水は飲んでもいいです。", "Yes, you may drink water.", "correct", "t8", branch_label="Water OK", feedback="Clean permission grant!"),
                    _opt("o3", "店の中で飲みてはいけません。", "Wrong て-form of 飲む.", "wrong", feedback="Godan む changes to んで: 飲んではいけません."),
                ],
            ),
            "t7_goods": chat_turn(
                [_msg("分かりました。品物に触ってはいけませんね！飲み物は飲んでもいいですか。", "Got it. No touching the goods! May I drink something?")],
                prompt="Reply about drinking outside vs inside the shop:",
                options=[
                    _opt("o1", "外はいいです。でも、店の中で飲んではいけません。", "Outside is fine. But you must not drink inside the shop.", "correct", "t8", branch_label="Outside OK", feedback="Clean Godan む→んで: 飲んではいけません!"),
                    _opt("o2", "はい、水は飲んでもいいです。", "Yes, you may drink water.", "correct", "t8", branch_label="Water OK", feedback="Clean permission grant!"),
                    _opt("o3", "店の中で飲みてはいけません。", "Wrong て-form of 飲む.", "wrong", feedback="Godan む changes to んで: 飲んではいけません."),
                ],
            ),
            "t8": chat_turn(
                [_msg("分かりました！店で写真を撮ってもいいですか。", "Got it! May I take photos at the shop?")],
                prompt="Say photos are NOT allowed or ask the staff first:",
                options=[
                    _opt("o1", "いいえ、店の中で写真を撮ってはいけません。", "No, you must not take photos inside the shop.", "correct", "t9", branch_label="No photos", feedback="Clean prohibition 撮ってはいけません!"),
                    _opt("o2", "分かりません。店の人に質問してもいいですか。", "I don't know. May I ask the shop staff?", "correct", "t9", branch_label="Ask staff", feedback="Smart, polite use of 質問してもいいですか!"),
                    _opt("o3", "いいえ、撮ってもいいです。", "Contradicts いいえ.", "wrong", feedback="Pair いいえ with 〜てはいけません."),
                ],
            ),
            "t9": chat_turn(
                [_msg("店の人が来ました。「どうぞ入ってください」と言っています！", "The staff came. They say 'Please come in!'")],
                prompt="Acknowledge politely and remind about one rule:",
                options=[
                    _opt("o1", "分かりました！静かに入りましょう。", "Got it! Let's go in quietly.", "correct", "t10", branch_label="Enter quietly", feedback="Natural, polite wrap-up!"),
                    _opt("o2", "よかったですね！スマホをバッグに入れて、入りましょう。", "Great! Let's put our phones in our bags and go in.", "correct", "t10", branch_label="Put away phone", feedback="Clean て-chain following shop etiquette!"),
                    _opt("o3", "いいえ、入ってはいけません！", "Contradicts the staff's invitation!", "wrong", feedback="The staff invited you in!"),
                ],
            ),
            "t10": chat_turn(
                [_msg("今日はたくさん分かりました。ありがとうございます！", "I learned a lot today. Thanks!")],
                prompt="Close warmly with Tom:",
                options=[
                    _opt("o1", "いいえ、どういたしまして。買い物を楽しみましょう！", "You're welcome. Let's enjoy shopping!", "correct", "end_a", branch_label="Shop close", feedback="Warm, friendly close!"),
                    _opt("o2", "はい、気をつけて入りましょう！", "Yes, let's go in carefully!", "correct", "end_b", branch_label="Enter close", feedback="Natural wrap-up!"),
                    _opt("o3", "いいえ、知りませんでした。", "Random reply.", "wrong", feedback="Accept Tom's thanks warmly!"),
                ],
            ),
            "end_a": chat_turn(
                [_msg("はい！入りましょう。", "Yes! Let's go in.")],
                is_end=True,
                end_summary="You kept parking, smoking, standing, running, and photo rules crystal clear!",
            ),
            "end_b": chat_turn(
                [_msg("はい！ありがとうございました。", "Yes! Thank you.")],
                is_end=True,
                end_summary="Clean everyday rules dialogue strictly within Nodes 01-59!",
            ),
        },
    )


def _lab60_chat05_crowd_spotting() -> Dict[str, Any]:
    return _chat(
        "CHAT-N5-60-05",
        "Spotting a Friend in the Crowd",
        "You and Lisa try to find each other in a crowded station plaza by describing what each person is wearing, carrying, and doing right now.",
        "Lisa",
        "L",
        "Friend",
        {
            "t1": chat_turn(
                [
                    _msg("スミスさん、こんにちは！今、駅の前です。", "Hi, Smith! I'm in front of the station right now."),
                    _msg("人がたくさんいますね。今、何を着ていますか。", "There are lots of people. What are you wearing right now?"),
                ],
                prompt="Describe your upper-body clothing using 着ています:",
                options=[
                    _opt("o1", "白いシャツを着ています。", "I'm wearing a white shirt.", "correct", "t2_shirt", branch_label="White shirt", feedback="Upper-body clothes ALWAYS use 着ています for current state!"),
                    _opt("o2", "黒いスーツを着ています。", "I'm wearing a black suit.", "correct", "t2_suit", branch_label="Black suit", feedback="Clean color + clothing + 着ています!"),
                    _opt("o3", "白いシャツを着ます。", "Sounds like future action ('I will put on').", "wrong", feedback="Use 着ています for what you are currently wearing."),
                ],
            ),
            "t2_shirt": chat_turn(
                [_msg("白いシャツの人が三人います！コートも着ていますか。", "There are three people in white shirts! Are you wearing a coat too?")],
                prompt="Answer about wearing a coat (着ています / 着ていません):",
                options=[
                    _opt("o1", "はい、青いコートを着ています。", "Yes, I'm wearing a blue coat.", "correct", "t3", branch_label="Blue coat", feedback="Clean color 青い + 着ています!"),
                    _opt("o2", "いいえ、コートは着ていません。少し暑いです。", "No, I'm not wearing a coat. It's a bit warm.", "correct", "t3", branch_label="No coat", feedback="Clean negative state 着ていません!"),
                    _opt("o3", "はい、青いコートを着りています。", "Wrong て-form of 着る.", "wrong", feedback="着る is Ichidan: drop る + ています → 着ています."),
                ],
            ),
            "t2_suit": chat_turn(
                [_msg("黒いスーツですね！どんなシャツを着ていますか。", "A black suit! What kind of shirt are you wearing?")],
                prompt="Specify the shirt color using 着ています:",
                options=[
                    _opt("o1", "青いシャツを着ています。", "I'm wearing a blue shirt.", "correct", "t3", branch_label="Blue shirt", feedback="Clean color + 着ています!"),
                    _opt("o2", "白いシャツを着ています。ボタンは赤いです。", "I'm wearing a white shirt. The buttons are red.", "correct", "t3", branch_label="White + red buttons", feedback="Super clear identifying detail!"),
                    _opt("o3", "青いシャツを履いています。", "Wrong wearing verb for shirts!", "wrong", feedback="Use 着る (着ています) for upper-body clothes, NOT 履く (shoes/pants)!"),
                ],
            ),
            "t3": chat_turn(
                [_msg("分かりました！靴は何ですか。どんな靴を履いていますか。", "Got it! What shoes are you wearing?")],
                prompt="Describe your shoes using 履いています (NOT 着ています!):",
                options=[
                    _opt("o1", "赤い靴を履いています。", "I'm wearing red shoes.", "correct", "t4", branch_label="Red shoes", feedback="Exact N5 rule: shoes take 履く → 履いています!"),
                    _opt("o2", "黒い靴を履いています。", "I'm wearing black shoes.", "correct", "t4", branch_label="Black shoes", feedback="Clean color + 履いています!"),
                    _opt("o3", "赤い靴を着ています。", "Uses 着る for shoes!", "wrong", feedback="Japanese separates wearing verbs: 着る (upper body) vs 履く (shoes/feet)!"),
                ],
            ),
            "t4": chat_turn(
                [_msg("いいですね！バッグは何を持っていますか。", "Nice! What bag are you carrying?")],
                prompt="Describe the bag you're carrying (持っています):",
                options=[
                    _opt("o1", "大きい白いバッグを持っています。", "I'm carrying a big white bag.", "correct", "t5", branch_label="White bag", feedback="Clean carrying state 持っています!"),
                    _opt("o2", "黒いバッグを持っています。傘も持っています。", "I'm carrying a black bag. I'm carrying an umbrella too.", "correct", "t5", branch_label="Bag & umbrella", feedback="Double 持っています makes you easy to spot!"),
                    _opt("o3", "黒いバッグを着ています。", "Uses 着る for bags!", "wrong", feedback="Use 持っています for carrying bags or umbrellas."),
                ],
            ),
            "t5": chat_turn(
                [_msg("私は今、赤いシャツを着ています。スミスさんは帽子を持っていますか。", "I'm wearing a red shirt right now. Do you have a hat, Smith?")],
                prompt="Answer about your hat or glasses politely:",
                options=[
                    _opt("o1", "いいえ、帽子は持っていません。眼鏡もありません。", "No, I don't have a hat. No glasses either.", "correct", "t6", branch_label="No hat/glasses", feedback="Clear identifying detail!"),
                    _opt("o2", "はい、黒い帽子を持っています。手に持っています。", "Yes, I have a black hat. I'm holding it in my hand.", "correct", "t6", branch_label="Holding hat", feedback="Natural use of 手に持っています!"),
                    _opt("o3", "はい、黒い眼鏡を履いています。", "Uses 履く for glasses!", "wrong", feedback="Use 履く only for shoes/lower-body wear!"),
                ],
            ),
            "t6": chat_turn(
                [_msg("どこにいますか。今、立っていますか、座っていますか。", "Where are you? Are you standing or sitting right now?")],
                prompt="Tell Lisa whether you are standing or sitting (立っています / 座っています):",
                options=[
                    _opt("o1", "時計の下に立っています。", "I'm standing under the clock.", "correct", "t7_stand", branch_label="Standing", feedback="Clean spatial 下に + 立っています!"),
                    _opt("o2", "カフェの前の椅子に座っています。", "I'm sitting on the chair in front of the cafe.", "correct", "t7_sit", branch_label="Sitting", feedback="Clean spatial + 座っています!"),
                    _opt("o3", "時計の下に立ちています。", "Wrong て-form of 立つ.", "wrong", feedback="立つ is Godan つ→って: 立っています."),
                ],
            ),
            "t7_stand": chat_turn(
                [_msg("時計の下ですね！スマホを見ていますか。", "Under the clock! Are you looking at your phone?")],
                prompt="Confirm what you're looking at and waiting:",
                options=[
                    _opt("o1", "はい、スマホを見ています。リサさんを待っています。", "Yes, I'm looking at my phone. I'm waiting for you, Lisa.", "correct", "t8", branch_label="Phone & wait", feedback="Clean progressive 見ています + 待っています!"),
                    _opt("o2", "いいえ、今、いりぐちを見ています。", "No, I'm looking at the entrance right now.", "correct", "t8", branch_label="Looking at entrance", feedback="Clean 見ています!"),
                    _opt("o3", "はい、リサさんを待ちています。", "Wrong て-form of 待つ.", "wrong", feedback="待つ is Godan つ→って: 待っています."),
                ],
            ),
            "t7_sit": chat_turn(
                [_msg("椅子に座っていますね！隣に誰かいますか。", "Sitting on the chair! Is someone next to you?")],
                prompt="Tell Lisa who is next to you (or nobody):",
                options=[
                    _opt("o1", "いいえ、隣に誰もいません。一人で待っています。", "No, nobody is next to me. I'm waiting alone.", "correct", "t8", branch_label="Alone", feedback="Clean 誰もいません + 一人で待っています!"),
                    _opt("o2", "はい、小さい犬が隣に座っています。", "Yes, a small dog is sitting next to me.", "correct", "t8", branch_label="Dog next to me", feedback="Clean 座っています!"),
                    _opt("o3", "はい、一人で座ってはいけません。", "Wrong grammar (prohibition).", "wrong", feedback="Just state who is next to you using います/いません."),
                ],
            ),
            "t8": chat_turn(
                [_msg("見えました！白いシャツで赤い靴の人ですね！", "I see you! White shirt and red shoes, right?")],
                prompt="Confirm warmly and say you see her too:",
                options=[
                    _opt("o1", "はい、そうです！赤いシャツのリサさんも見えました。", "Yes, that's right! I see you in the red shirt too, Lisa.", "correct", "t9", branch_label="See each other", feedback="Natural confirmation!"),
                    _opt("o2", "はい、今ここで待っています！", "Yes, I'm waiting right here!", "correct", "t9", branch_label="Wait here", feedback="Clean resultant/progressive 待っています!"),
                    _opt("o3", "いいえ、赤い靴を着ていません。", "Wrong verb & contradicts!", "wrong", feedback="Stay consistent and use 履いています for shoes!"),
                ],
            ),
            "t9": chat_turn(
                [_msg("今、そっちへ走ってもいいですか。すぐ行きます！", "May I run over there? I'll come right over!")],
                prompt="Respond politely about running in the crowd:",
                options=[
                    _opt("o1", "いいえ、走ってはいけません。ゆっくり来てください！", "No, you must not run. Please come slowly!", "correct", "t10", branch_label="Don't run", feedback="Great combination of 走ってはいけません + 来てください!"),
                    _opt("o2", "いいえ、危ないです。歩いて来てください！", "No, it's dangerous. Please walk over!", "correct", "t10", branch_label="Walk over", feedback="Clean 危ない + 歩いて + 来てください!"),
                    _opt("o3", "はい、もっと早く走ってはいけません。", "Contradicts はい.", "wrong", feedback="Pair いいえ with 〜てはいけません!"),
                ],
            ),
            "t10": chat_turn(
                [_msg("分かりました！歩いて行きます。待っていてね！", "Got it! I'll walk over. Wait for me!")],
                prompt="Close warmly as Lisa walks up:",
                options=[
                    _opt("o1", "はい、ここで待っています！", "Yes, I'll be waiting right here!", "correct", "end_a", branch_label="Waiting", feedback="Clean, natural closing!"),
                    _opt("o2", "はい、ありがとうございます！ゆっくりどうぞ。", "Yes, thank you! Take your time.", "correct", "end_b", branch_label="Take your time", feedback="Warm, friendly wrap-up!"),
                    _opt("o3", "いいえ、もう帰っています。", "Contradicts meeting up!", "wrong", feedback="Wait for Lisa!"),
                ],
            ),
            "end_a": chat_turn(
                [_msg("お待たせしました！会えてうれしいです。", "Sorry to keep you waiting! So glad to see you.")],
                is_end=True,
                end_summary="You nailed wearing/carrying states (着ています・履いています・持っています) and crowd spotting!",
            ),
            "end_b": chat_turn(
                [_msg("こんにちは！じゃあ、行きましょう。", "Hi! Let's go then.")],
                is_end=True,
                end_summary="Batch 12 complete — permission, prohibition, progressive, and resultant states mastered!",
            ),
        },
    )


def build_lab_60() -> Dict[str, Any]:
    """N5-NODE-60: Rules, Museums & Living Updates (strictly Nodes 01-59)."""
    chats = [
        _lab60_chat01_museum(),
        _lab60_chat02_right_now(),
        _lab60_chat03_catchup(),
        _lab60_chat04_street_rules(),
        _lab60_chat05_crowd_spotting(),
    ]
    return build_conversation_lab_node(
        node_id="N5-NODE-60",
        batch_number=12,
        slug="conversation-milestone-lab-12",
        title="Conversation Lab: Rules, Museums & Living Updates",
        display_order=60,
        prerequisites=["N5-NODE-59"],
        pedagogical_focus="5 branching chats synthesizing Nodes 01-59: permission 〜てもいい, prohibition 〜てはいけない, progressive 〜ている, and resultant states (知りません!).",
        grammar_summary={
            "rule_id": "GR-N5-60",
            "name": "Conversation Lab: Rules, Museums & Living Updates",
            "syntax_pattern": "[V-て] もいいですか / はいけません / います (action & state)",
            "explanation": "Zero new vocabulary or kanji. 5 branching chats strictly limited to Nodes 01-59.",
            "particle_mechanics": "Tests も (permission) vs は (prohibition) and the 知っています ↔ 知りません exception.",
        },
        chats=chats,
    )
