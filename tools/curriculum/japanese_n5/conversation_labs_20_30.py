#!/usr/bin/env python3
"""
Branching text-message Conversation Labs 20, 25, 30 (N5-NODE-20, 25, 30).
Strictly scoped to knowledge unlocked in preceding grammar nodes.
Every lab contains 5 distinct, coherent 10-12 turn conversations with
real multi-correct branching, diagnostic wrong-reply feedback, and >=2 endings.
"""

from typing import Any, Dict

from common import (
    build_conversation_lab_node,
    chat_msg,
    chat_opt,
    chat_turn,
)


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


def build_lab_20() -> Dict[str, Any]:
    """N5-NODE-20: Cafes, Work & Everyday Verbs (strictly Nodes 01-19)."""
    chats = [
        # ------------------------------------------------------------------
        # CHAT-N5-20-01: Ordering Lunch at a Cafe
        # ------------------------------------------------------------------
        _chat(
            "CHAT-N5-20-01",
            "Ordering Lunch at a Cafe",
            "You are at the cafe near the station with Yuki, deciding what to order and where to sit for lunch.",
            "Yuki",
            "Y",
            "Friend",
            {
                "t1": chat_turn(
                    [
                        chat_msg("こんにちは！このカフェで昼ご飯を食べますか。", "Hello! Will you eat lunch at this cafe?"),
                        chat_msg("何を食べますか。", "What will you eat?"),
                    ],
                    prompt="Tell Yuki what you will eat for lunch:",
                    options=[
                        chat_opt(
                            "o1",
                            "はい、ここでサンドイッチを食べます。",
                            "Yes, I'll eat a sandwich here.",
                            "correct",
                            "t2_sand",
                            branch_label="Sandwich",
                            feedback="Clean action location で + direct object を + 食べます.",
                        ),
                        chat_opt(
                            "o2",
                            "はい、カレーとサラダを食べます。",
                            "Yes, I'll eat curry and salad.",
                            "correct",
                            "t2_curry",
                            branch_label="Curry & salad",
                            feedback="Great pairing of two food nouns with と before を.",
                        ),
                        chat_opt(
                            "o3",
                            "はい、ここにサンドイッチを食べます。",
                            "Wrong particle for action location.",
                            "wrong",
                            feedback="Use で (not に) to mark the place where an action like 食べます happens.",
                        ),
                    ],
                ),
                "t2_sand": chat_turn(
                    [
                        chat_msg("サンドイッチ、いいですね！私はパンを食べます。", "A sandwich sounds nice! I'll eat bread."),
                        chat_msg("そのサンドイッチは、魚ですか。肉ですか。", "Is that sandwich fish or meat?"),
                    ],
                    prompt="Answer whether it has meat or fish:",
                    options=[
                        chat_opt(
                            "o1",
                            "肉のサンドイッチです。",
                            "It's a meat sandwich.",
                            "correct",
                            "t3",
                            feedback="Great use of の to describe the kind of sandwich.",
                        ),
                        chat_opt(
                            "o2",
                            "いいえ、肉ではありません。魚のサンドイッチです。",
                            "No, it's not meat. It's a fish sandwich.",
                            "correct",
                            "t3",
                            feedback="Clear negative correction followed by the right noun.",
                        ),
                        chat_opt(
                            "o3",
                            "肉のサンドイッチを食べません。",
                            "Denies eating a meat sandwich instead of answering.",
                            "wrong",
                            feedback="Yuki asked which kind it is (魚か肉か). Answer clearly with です or ではありません.",
                        ),
                    ],
                ),
                "t2_curry": chat_turn(
                    [
                        chat_msg("カレーとサラダですか！私はパンも食べます。", "Curry and salad! I'll also eat bread."),
                        chat_msg("カレーは、肉のカレーですか。", "Is the curry meat curry?"),
                    ],
                    prompt="Confirm whether the curry is meat or fish:",
                    options=[
                        chat_opt(
                            "o1",
                            "はい、肉のカレーです。",
                            "Yes, it's meat curry.",
                            "correct",
                            "t3",
                            feedback="Natural affirmative answer with の.",
                        ),
                        chat_opt(
                            "o2",
                            "いいえ、肉じゃありません。魚のカレーです。",
                            "No, it's not meat. It's fish curry.",
                            "correct",
                            "t3",
                            feedback="Natural conversational denial with じゃありません.",
                        ),
                        chat_opt(
                            "o3",
                            "はい、カレーは肉にです。",
                            "Extraneous に before です.",
                            "wrong",
                            feedback="Do not insert に before です. Simply say 肉のカレーです.",
                        ),
                    ],
                ),
                "t3": chat_turn(
                    [
                        chat_msg("なるほど。サラダも買いますか。", "I see. Will you buy a salad too?"),
                    ],
                    prompt="Tell Yuki whether you'll buy a salad:",
                    options=[
                        chat_opt(
                            "o1",
                            "はい、サラダも買います。",
                            "Yes, I'll buy a salad too.",
                            "correct",
                            "t4",
                            feedback="Nice use of additive も with 買います.",
                        ),
                        chat_opt(
                            "o2",
                            "いいえ、サラダは買いません。",
                            "No, I won't buy a salad.",
                            "correct",
                            "t4",
                            feedback="Using は marks contrast cleanly with the negative verb 買いません.",
                        ),
                        chat_opt(
                            "o3",
                            "いいえ、サラダも買います。",
                            "Contradicts いいえ with affirmative 買います.",
                            "wrong",
                            feedback="When declining with いいえ, match it with negative 買いません.",
                        ),
                    ],
                ),
                "t4": chat_turn(
                    [
                        chat_msg("私はケーキも見ます。あそこにありますよ。", "I'll look at the cake too. It's over there."),
                        chat_msg("ケーキは、何のケーキですか。", "What kind of cake is that cake?"),
                    ],
                    prompt="Say it's a banana cake:",
                    options=[
                        chat_opt(
                            "o1",
                            "バナナのケーキです。",
                            "It's a banana cake.",
                            "correct",
                            "t5",
                            feedback="Exact use of の to link modifier and noun.",
                        ),
                        chat_opt(
                            "o2",
                            "バナナのケーキがあります。",
                            "There is a banana cake.",
                            "wrong",
                            feedback="Because the topic is already established as ケーキは, answer simply with バナナのケーキです.",
                        ),
                        chat_opt(
                            "o3",
                            "バナナをケーキです。",
                            "Uses を instead of の.",
                            "wrong",
                            feedback="を marks the object of an action verb. Use の to connect two nouns (バナナのケーキ).",
                        ),
                    ],
                ),
                "t5": chat_turn(
                    [
                        chat_msg("ああ、本当ですか！じゃあ、飲みますか。何を飲みますか。", "Oh, really! Well then, will you drink something? What will you drink?"),
                    ],
                    prompt="Choose your drink:",
                    options=[
                        chat_opt(
                            "o1",
                            "コーヒーを飲みます。",
                            "I'll drink coffee.",
                            "correct",
                            "t6_coffee",
                            branch_label="Coffee",
                            feedback="Direct object を + 飲みます.",
                        ),
                        chat_opt(
                            "o2",
                            "お茶かジュースを飲みます。",
                            "I'll drink tea or juice.",
                            "correct",
                            "t6_tea",
                            branch_label="Tea / juice",
                            feedback="か cleanly connects alternatives before を.",
                        ),
                        chat_opt(
                            "o3",
                            "コーヒーは食べます。",
                            "Wrong verb and particle for drinking coffee.",
                            "wrong",
                            feedback="Use を (not は) and 飲みます (to drink), not 食べます (to eat).",
                        ),
                    ],
                ),
                "t6_coffee": chat_turn(
                    [
                        chat_msg("私はコーヒーを飲みません。ミルクとジュースを飲みます。", "I don't drink coffee. I drink milk and juice."),
                        chat_msg("コーヒーにミルクはありますか。", "Is there milk for the coffee?"),
                    ],
                    prompt="Confirm milk is next to the coffee:",
                    options=[
                        chat_opt(
                            "o1",
                            "はい、あそこの机の上にあります。",
                            "Yes, it's on top of that desk/table over there.",
                            "correct",
                            "t7",
                            feedback="Static existence uses に + あります with spatial noun 上.",
                        ),
                        chat_opt(
                            "o2",
                            "はい、ミルクはコーヒーの隣にあります。",
                            "Yes, the milk is next to the coffee.",
                            "correct",
                            "t7",
                            feedback="Clear position description with の隣に + あります.",
                        ),
                        chat_opt(
                            "o3",
                            "はい、あそこの机の上であります。",
                            "Uses で instead of に with あります.",
                            "wrong",
                            feedback="Existence verbs (あります/います) always take に, not で.",
                        ),
                    ],
                ),
                "t6_tea": chat_turn(
                    [
                        chat_msg("いいですね！私もお茶を飲みます。", "Nice! I'll drink tea too."),
                        chat_msg("水もここにありますか。", "Is there water here too?"),
                    ],
                    prompt="Confirm where the water is:",
                    options=[
                        chat_opt(
                            "o1",
                            "はい、右の机の上にあります。",
                            "Yes, it's on top of the table on the right.",
                            "correct",
                            "t7",
                            feedback="Exact use of 右の机の上に + あります.",
                        ),
                        chat_opt(
                            "o2",
                            "いいえ、ここにはありません。後ろの机の上にあります。",
                            "No, it's not here. It's on the table in the back.",
                            "correct",
                            "t7",
                            feedback="Great contrast with にはありません and spatial location 後ろ.",
                        ),
                        chat_opt(
                            "o3",
                            "はい、ここにいます。",
                            "Uses います for water.",
                            "wrong",
                            feedback="水 (water) is inanimate, so use あります instead of います.",
                        ),
                    ],
                ),
                "t7": chat_turn(
                    [
                        chat_msg("ありがとうございます。どこで食べますか。", "Thank you. Where shall we eat?"),
                    ],
                    prompt="Suggest a table near the window or next to the door:",
                    options=[
                        chat_opt(
                            "o1",
                            "あの椅子の前の机で食べます。",
                            "We'll eat at the table in front of that chair.",
                            "correct",
                            "t8",
                            feedback="Great combination of spatial の前に with action marker で.",
                        ),
                        chat_opt(
                            "o2",
                            "カフェの外の机で食べます。",
                            "We'll eat at the table outside the cafe.",
                            "correct",
                            "t8",
                            feedback="Uses 外の机で accurately to mark where you'll eat.",
                        ),
                        chat_opt(
                            "o3",
                            "カフェの外の机に食べます。",
                            "Uses に instead of で with 食べます.",
                            "wrong",
                            feedback="食べます is an action verb, so its location requires で, not に.",
                        ),
                    ],
                ),
                "t8": chat_turn(
                    [
                        chat_msg("いいですね！あ、猫がいますよ。カフェの外にいます。", "Nice! Oh, there's a cat. It's outside the cafe."),
                        chat_msg("スプーンとフォークは、どこにありますか。", "Where are the spoon and fork?"),
                    ],
                    prompt="Tell Yuki where the utensils are:",
                    options=[
                        chat_opt(
                            "o1",
                            "この机の中にあります。",
                            "They are inside this table/drawer.",
                            "correct",
                            "t9",
                            feedback="Accurate inanimate existence with の中にあります.",
                        ),
                        chat_opt(
                            "o2",
                            "右の机の下であります。",
                            "Uses で instead of に with あります.",
                            "wrong",
                            feedback="Existence verbs (あります/います) take に for location, never で: この机の中にあります.",
                        ),
                        chat_opt(
                            "o3",
                            "この机の中であります。",
                            "Uses で with あります.",
                            "wrong",
                            feedback="Use に (not で) with the existence verb あります.",
                        ),
                    ],
                ),
                "t9": chat_turn(
                    [
                        chat_msg("ああ、あります！", "Oh, they are there!"),
                        chat_msg("ケーキもここで食べますか。ここで買いますか。", "Will you eat cake here too? Or buy it here?"),
                    ],
                    prompt="Decide whether to eat cake at the cafe or buy it for home:",
                    options=[
                        chat_opt(
                            "o1",
                            "このカフェで食べます。",
                            "I'll eat it at this cafe.",
                            "correct",
                            "t10_here",
                            branch_label="Eat at cafe",
                            feedback="Action location で + 食べます.",
                        ),
                        chat_opt(
                            "o2",
                            "ここでケーキを買います。家で食べます。",
                            "I'll buy the cake here and eat it at home.",
                            "correct",
                            "t10_take",
                            branch_label="Take home",
                            feedback="Clean separation of the two action locations with で.",
                        ),
                        chat_opt(
                            "o3",
                            "ここでケーキを飲みます。",
                            "Uses 飲みます for cake.",
                            "wrong",
                            feedback="You eat cake (食べます), not drink it (飲みます).",
                        ),
                    ],
                ),
                "t10_here": chat_turn(
                    [
                        chat_msg("いいですね！フォークでケーキを食べますか。", "Nice! Will you eat the cake with a fork?"),
                    ],
                    prompt="Confirm the utensil you use for cake:",
                    options=[
                        chat_opt(
                            "o1",
                            "はい、フォークで食べます。",
                            "Yes, I'll eat it with a fork.",
                            "correct",
                            "t11",
                            feedback="Instrumental で marks the tool (フォーク).",
                        ),
                        chat_opt(
                            "o2",
                            "いいえ、スプーンで食べます。",
                            "No, I'll eat it with a spoon.",
                            "correct",
                            "t11",
                            feedback="Correct denial + alternative tool with で.",
                        ),
                        chat_opt(
                            "o3",
                            "はい、フォークを食べます。",
                            "Uses を instead of で.",
                            "wrong",
                            feedback="フォークを would mean eating the fork itself! Use で for the tool.",
                        ),
                    ],
                ),
                "t10_take": chat_turn(
                    [
                        chat_msg("そうですね！家の人も食べますか。", "True! Will people at home eat too?"),
                    ],
                    prompt="Say you'll buy bread at the convenience store next door too:",
                    options=[
                        chat_opt(
                            "o1",
                            "はい。隣のコンビニでパンも買います。",
                            "Yes. I'll also buy bread at the convenience store next door.",
                            "correct",
                            "t11",
                            feedback="Natural combination of 隣, location で, and additive も.",
                        ),
                        chat_opt(
                            "o2",
                            "いいえ、ケーキは私のです。コンビニで水を買います。",
                            "No, the cake is mine. I'll buy water at the convenience store.",
                            "correct",
                            "t11",
                            feedback="Clean possessive 私の + location で + object を.",
                        ),
                        chat_opt(
                            "o3",
                            "いいえ、コンビニにパンを買います。",
                            "Uses に instead of で with 買います.",
                            "wrong",
                            feedback="買います is an action verb, so the shop takes で, not に.",
                        ),
                    ],
                ),
                "t11": chat_turn(
                    [
                        chat_msg("じゃあ、その机で昼ご飯を食べます！", "Okay, let's eat lunch at that table!"),
                        chat_msg("ユキのお茶はどこですか。", "Where is Yuki's tea?"),
                    ],
                    prompt="Point out Yuki's tea and wrap up the lunch order:",
                    options=[
                        chat_opt(
                            "o1",
                            "ユキさんのお茶はこれです。どうぞ！",
                            "Yuki's tea is this one. Here you go!",
                            "correct",
                            "end_a",
                            branch_label="Hand tea",
                            feedback="Polite possessive の + これ demonstrative.",
                        ),
                        chat_opt(
                            "o2",
                            "あそこにあります。私のはこれです。ありがとうございます！",
                            "It's over there. Mine is this one. Thank you!",
                            "correct",
                            "end_b",
                            branch_label="Point & thank",
                            feedback="Great contrast between あそこにあります and 私のはこれです.",
                        ),
                        chat_opt(
                            "o3",
                            "ユキさんのお茶はここにいます。",
                            "Uses います for tea.",
                            "wrong",
                            feedback="お茶 (tea) is inanimate — use あります or です, not います.",
                        ),
                    ],
                ),
                "end_a": chat_turn(
                    [
                        chat_msg("ありがとうございます！いただきます！", "Thank you! Let's eat!"),
                    ],
                    is_end=True,
                    end_summary="You completed a full cafe lunch order using を, action location で, existence に, and instrumental で.",
                ),
                "end_b": chat_turn(
                    [
                        chat_msg("わあ、ありがとうございます！昼ご飯、楽しみですね！", "Oh, thank you! Lunch looks great!"),
                    ],
                    is_end=True,
                    end_summary="Natural wrap-up contrasting location で vs に, utensils with で, and possessions with の.",
                ),
            },
        ),
        # ------------------------------------------------------------------
        # CHAT-N5-20-02: Study Habits: Library vs Home
        # ------------------------------------------------------------------
        _chat(
            "CHAT-N5-20-02",
            "Study Habits: Library vs Home",
            "Classmate Ken texts you to compare how and where you each study Japanese.",
            "Ken",
            "K",
            "Classmate",
            {
                "t1": chat_turn(
                    [
                        chat_msg("こんにちは！いつもどこで日本語を勉強しますか。", "Hello! Where do you always study Japanese?"),
                    ],
                    prompt="Tell Ken whether you study at the library or at home:",
                    options=[
                        chat_opt(
                            "o1",
                            "大学の図書館で勉強します。",
                            "I study at the university library.",
                            "correct",
                            "t2_lib",
                            branch_label="Library",
                            feedback="Clear action location で with 勉強します.",
                        ),
                        chat_opt(
                            "o2",
                            "家で勉強します。部屋で本を読みます。",
                            "I study at home. I read books in my room.",
                            "correct",
                            "t2_home",
                            branch_label="Home",
                            feedback="Consistent use of で for both study and reading locations.",
                        ),
                        chat_opt(
                            "o3",
                            "大学の図書館に勉強します。",
                            "Uses に instead of で.",
                            "wrong",
                            feedback="Action verbs like 勉強します require で for the location, not に.",
                        ),
                    ],
                ),
                "t2_lib": chat_turn(
                    [
                        chat_msg("図書館ですか！あそこに辞書がありますか。", "The library! Are there dictionaries there?"),
                    ],
                    prompt="Confirm that there are Japanese dictionaries at the library:",
                    options=[
                        chat_opt(
                            "o1",
                            "はい、日本語の辞書は机にあります。",
                            "Awkward phrasing.",
                            "wrong",
                            feedback="Keep it clear and simple: はい、日本語の辞書があります.",
                        ),
                        chat_opt(
                            "o2",
                            "はい、日本語の辞書があります。",
                            "Yes, there are Japanese dictionaries.",
                            "correct",
                            "t3",
                            feedback="Exact use of が + あります for inanimate objects.",
                        ),
                        chat_opt(
                            "o3",
                            "はい、図書館に学生がいます。辞書も図書館にあります。",
                            "Yes, there are students at the library. There are dictionaries there too.",
                            "correct",
                            "t3",
                            feedback="Great contrast between animate います (学生) and inanimate あります (辞書).",
                        ),
                    ],
                ),
                "t2_home": chat_turn(
                    [
                        chat_msg("家ですか！あなたの部屋に机と椅子がありますか。", "Home! Are there a desk and chair in your room?"),
                    ],
                    prompt="Confirm the furniture in your room:",
                    options=[
                        chat_opt(
                            "o1",
                            "はい、机と椅子があります。辞書もあります。",
                            "Yes, there is a desk and a chair. There is a dictionary too.",
                            "correct",
                            "t3",
                            feedback="Clean list with と and existence with が/も あります.",
                        ),
                        chat_opt(
                            "o2",
                            "はい、机の下に猫がいます。机の上に本があります。",
                            "Yes, there's a cat under the desk. There are books on the desk.",
                            "correct",
                            "t3",
                            feedback="Spot-on contrast of animate います (猫) vs inanimate あります (本).",
                        ),
                        chat_opt(
                            "o3",
                            "はい、部屋で机と椅子があります。",
                            "Uses で with あります.",
                            "wrong",
                            feedback="Static existence (あります) always uses に, never で.",
                        ),
                    ],
                ),
                "t3": chat_turn(
                    [
                        chat_msg("私はカフェで勉強します。カフェでコーヒーを飲みます。", "I study at a cafe. I drink coffee at the cafe."),
                        chat_msg("勉強のとき、何を読みますか。", "When you study, what do you read?"),
                    ],
                    prompt="Tell Ken what you read when studying:",
                    options=[
                        chat_opt(
                            "o1",
                            "日本語の本と辞書を読みます。",
                            "I read Japanese books and a dictionary.",
                            "correct",
                            "t4",
                            feedback="Accurate を object + 読みます.",
                        ),
                        chat_opt(
                            "o2",
                            "雑誌とノートを食べます。",
                            "Uses wrong verb for reading magazines and notebooks.",
                            "wrong",
                            feedback="Say it directly: 日本語の雑誌とノートを読みます.",
                        ),
                        chat_opt(
                            "o3",
                            "日本語の本に読みます。",
                            "Uses に instead of を.",
                            "wrong",
                            feedback="読みます is transitive — mark the thing you read with を, not に.",
                        ),
                    ],
                ),
                "t4": chat_turn(
                    [
                        chat_msg("そうですか。私は日本語の雑誌を読みます。", "I see. I read Japanese magazines."),
                        chat_msg("あなたのノートは、どこにありますか。", "Where is your notebook?"),
                    ],
                    prompt="Answer where your notebook is:",
                    options=[
                        chat_opt(
                            "o1",
                            "私のノートは、辞書の下にあります。",
                            "My notebook is under the dictionary.",
                            "correct",
                            "t5",
                            feedback="Precise spatial location with の下に + あります.",
                        ),
                        chat_opt(
                            "o2",
                            "机の左にあります。ペンの隣です。",
                            "It's on the left of the desk. Next to the pen.",
                            "correct",
                            "t5",
                            feedback="Clear left/neighbor coordinates with の左に and の隣.",
                        ),
                        chat_opt(
                            "o3",
                            "私のノートは、机の中へあります。",
                            "Uses へ with あります.",
                            "wrong",
                            feedback="Use に (not へ) to indicate where something is located.",
                        ),
                    ],
                ),
                "t5": chat_turn(
                    [
                        chat_msg("なるほど。テレビを見ますか。ラジオを聞きますか。", "I see. Do you watch TV or listen to the radio?"),
                    ],
                    prompt="Tell Ken what media you watch or listen to:",
                    options=[
                        chat_opt(
                            "o1",
                            "テレビを見ません。ラジオを聞きます。",
                            "I don't watch TV. I listen to the radio.",
                            "correct",
                            "t6_radio",
                            branch_label="Radio",
                            feedback="Clear negative/affirmative contrast with を.",
                        ),
                        chat_opt(
                            "o2",
                            "日本語の映画を見ます。テレビも見ます。",
                            "I watch Japanese movies. I watch TV too.",
                            "correct",
                            "t6_tv",
                            branch_label="Movies & TV",
                            feedback="Uses 見ます for visual media and additive も.",
                        ),
                        chat_opt(
                            "o3",
                            "テレビを聞きます。",
                            "Wrong verb for TV.",
                            "wrong",
                            feedback="For TV/movies use 見ます (watch), and for radio use 聞きます (listen).",
                        ),
                    ],
                ),
                "t6_radio": chat_turn(
                    [
                        chat_msg("ラジオですか！私もラジオを聞きます。", "The radio! I listen to the radio too."),
                        chat_msg("スマホで聞きますか。", "Do you listen on your smartphone?"),
                    ],
                    prompt="Confirm how you listen to the radio:",
                    options=[
                        chat_opt(
                            "o1",
                            "はい、スマホで聞きます。",
                            "Yes, I listen on my smartphone.",
                            "correct",
                            "t7",
                            feedback="Instrumental で marks the device (スマホ).",
                        ),
                        chat_opt(
                            "o2",
                            "いいえ、スマホで聞きません。家のラジオで聞きます。",
                            "No, I don't listen on my smartphone. I listen on the radio at home.",
                            "correct",
                            "t7",
                            feedback="Negative + affirmative contrast using instrumental で.",
                        ),
                        chat_opt(
                            "o3",
                            "はい、スマホを聞きます。",
                            "Uses を instead of で.",
                            "wrong",
                            feedback="スマホ is the device/medium used to listen, so mark it with で.",
                        ),
                    ],
                ),
                "t6_tv": chat_turn(
                    [
                        chat_msg("日本語の映画ですか！本当ですか。", "Japanese movies! Really?"),
                        chat_msg("スマホで見ますか。テレビで見ますか。", "Do you watch them on a smartphone or on TV?"),
                    ],
                    prompt="Say which device you watch movies on:",
                    options=[
                        chat_opt(
                            "o1",
                            "家のテレビで見ます。",
                            "I watch them on the TV at home.",
                            "correct",
                            "t7",
                            feedback="Clean instrumental で with テレビ.",
                        ),
                        chat_opt(
                            "o2",
                            "スマホで見ます。",
                            "I watch them on my smartphone.",
                            "correct",
                            "t7",
                            feedback="Short, natural reply using instrumental で.",
                        ),
                        chat_opt(
                            "o3",
                            "スマホに見ます。",
                            "Uses に instead of で.",
                            "wrong",
                            feedback="Devices and media take instrumental で, not に.",
                        ),
                    ],
                ),
                "t7": chat_turn(
                    [
                        chat_msg("なるほど。誰がそこで勉強しますか。", "I see. Who studies there?"),
                        chat_msg("友達もそこで勉強しますか。", "Do your friends study there too?"),
                    ],
                    prompt="Answer whether your friends study with/at the same place:",
                    options=[
                        chat_opt(
                            "o1",
                            "はい、友達も図書館で勉強します。",
                            "Yes, my friends also study at the library.",
                            "correct",
                            "t8",
                            feedback="Additive も + action location で.",
                        ),
                        chat_opt(
                            "o2",
                            "いいえ、友達は教室で勉強します。",
                            "No, my friends study in the classroom.",
                            "correct",
                            "t8",
                            feedback="Contrastive は + different location marked by で.",
                        ),
                        chat_opt(
                            "o3",
                            "はい、友達は図書館に勉強します。",
                            "Uses に instead of で.",
                            "wrong",
                            feedback="勉強します is an action verb, so its location takes で, not に.",
                        ),
                    ],
                ),
                "t8": chat_turn(
                    [
                        chat_msg("そうですか。先生もそこにいますか。", "I see. Is the teacher there too?"),
                    ],
                    prompt="Tell Ken whether the teacher is in the classroom/library:",
                    options=[
                        chat_opt(
                            "o1",
                            "いいえ、先生は教室にいます。",
                            "No, the teacher is in the classroom.",
                            "correct",
                            "t9",
                            feedback="Correct animate existence います with に.",
                        ),
                        chat_opt(
                            "o2",
                            "はい、先生もあそこにいます。",
                            "Yes, the teacher is over there too.",
                            "correct",
                            "t9",
                            feedback="Natural use of も + あそこにいます.",
                        ),
                        chat_opt(
                            "o3",
                            "はい、先生もあそこにあります。",
                            "Uses あります for a person.",
                            "wrong",
                            feedback="先生 is a person (animate), so use います, never あります.",
                        ),
                    ],
                ),
                "t9": chat_turn(
                    [
                        chat_msg("ああ、そうですか！メモは、何で書きますか。", "Oh, I see! What do you write notes with?"),
                    ],
                    prompt="Tell Ken whether you write notes with a pen or pencil:",
                    options=[
                        chat_opt(
                            "o1",
                            "ノートにペンで書きます。",
                            "I write in my notebook with a pen.",
                            "correct",
                            "t10_pen",
                            branch_label="Pen & notebook",
                            feedback="Target surface に + tool で + 書きます.",
                        ),
                        chat_opt(
                            "o2",
                            "紙に鉛筆で書きます。",
                            "I write on paper with a pencil.",
                            "correct",
                            "t10_pencil",
                            branch_label="Pencil & paper",
                            feedback="Great contrast of に (paper) and で (pencil).",
                        ),
                        chat_opt(
                            "o3",
                            "ペンを書きます。",
                            "Uses を instead of で.",
                            "wrong",
                            feedback="ペン is the writing tool, so use で (with a pen), not を.",
                        ),
                    ],
                ),
                "t10_pen": chat_turn(
                    [
                        chat_msg("ペンですか！そのペンは、どのペンですか。", "A pen! Which pen is that pen?"),
                    ],
                    prompt="Identify your pen politely:",
                    options=[
                        chat_opt(
                            "o1",
                            "このペンです。私のペンです。",
                            "It's this pen. It's my pen.",
                            "correct",
                            "t11",
                            feedback="Determiner この before noun + possessive 私の.",
                        ),
                        chat_opt(
                            "o2",
                            "あれは、友達のペンです。私のはこれです。",
                            "That one over there is my friend's pen. Mine is this one.",
                            "correct",
                            "t11",
                            feedback="Sharp contrast between あれ and これ with の.",
                        ),
                        chat_opt(
                            "o3",
                            "これペンです。",
                            "Missing particle or wrong demonstrative.",
                            "wrong",
                            feedback="Before a noun, use この (not これ): このペンです.",
                        ),
                    ],
                ),
                "t10_pencil": chat_turn(
                    [
                        chat_msg("鉛筆ですか！紙は、その机の上にありますか。", "A pencil! Is the paper on that desk?"),
                    ],
                    prompt="Confirm where the paper and pencil are:",
                    options=[
                        chat_opt(
                            "o1",
                            "はい、紙と鉛筆は机の上にあります。",
                            "Yes, the paper and pencil are on the desk.",
                            "correct",
                            "t11",
                            feedback="Clear と list + spatial location の上にあります.",
                        ),
                        chat_opt(
                            "o2",
                            "いいえ、紙は本の中にあります。",
                            "No, the paper is inside the book.",
                            "correct",
                            "t11",
                            feedback="Uses の中にあります cleanly.",
                        ),
                        chat_opt(
                            "o3",
                            "はい、紙は机の上であります。",
                            "Uses で with あります.",
                            "wrong",
                            feedback="Existence あります requires に, not で.",
                        ),
                    ],
                ),
                "t11": chat_turn(
                    [
                        chat_msg("なるほど。私も家で勉強します！ありがとうございます！", "I see. I'll study at home too! Thank you!"),
                    ],
                    prompt="Close the chat with a warm note:",
                    options=[
                        chat_opt(
                            "o1",
                            "こちらこそ、ありがとうございます！",
                            "Thank you too!",
                            "correct",
                            "end_a",
                            branch_label="Warm thanks",
                            feedback="Natural polite reply to ありがとうございます.",
                        ),
                        chat_opt(
                            "o2",
                            "どういたしまして。また話します！",
                            "You're welcome. I'll study hard!",
                            "correct",
                            "end_b",
                            branch_label="Encouraging",
                            feedback="Very natural polite wrap-up.",
                        ),
                        chat_opt(
                            "o3",
                            "いいえ、勉強しません。",
                            "Says you won't study at all.",
                            "wrong",
                            feedback="That breaks the friendly wrap-up. Respond warmly with ありがとうございます or どういたしまして.",
                        ),
                    ],
                ),
                "end_a": chat_turn(
                    [
                        chat_msg("じゃあ、また教室で話します！", "Okay, we'll talk in the classroom again!"),
                    ],
                    is_end=True,
                    end_summary="You compared study spots, reading/listening media, and writing tools using で vs に vs を.",
                ),
                "end_b": chat_turn(
                    [
                        chat_msg("はい！私も日本語を勉強します！", "Yes! I'll study Japanese too!"),
                    ],
                    is_end=True,
                    end_summary="Great study-habits chat contrasting action locations, static existence, and instrumental tools.",
                ),
            },
        ),
        # ------------------------------------------------------------------
        # CHAT-N5-20-03: Dishes, Utensils & Writing Tools
        # ------------------------------------------------------------------
        _chat(
            "CHAT-N5-20-03",
            "Dishes, Utensils & Writing Tools",
            "Maria is learning Japanese meal and desk vocabulary and asks you which tools to use and what words mean.",
            "Maria",
            "M",
            "Study partner",
            {
                "t1": chat_turn(
                    [
                        chat_msg("こんにちは！すこし聞きます。", "Hello! I have a quick question."),
                        chat_msg("日本では、ご飯を何で食べますか。", "In Japan, what do you eat rice with?"),
                    ],
                    prompt="Explain how you eat rice (and curry):",
                    options=[
                        chat_opt(
                            "o1",
                            "ご飯は、箸で食べます。",
                            "As for rice, I eat it with chopsticks.",
                            "correct",
                            "t2_chop",
                            branch_label="Chopsticks",
                            feedback="Instrumental で marks the utensil (箸).",
                        ),
                        chat_opt(
                            "o2",
                            "ご飯は箸で食べます。カレーはスプーンで食べます。",
                            "I eat rice with chopsticks. I eat curry with a spoon.",
                            "correct",
                            "t2_spoon",
                            branch_label="Chopsticks & spoon",
                            feedback="Awesome contrast pairing each dish with its utensil via で.",
                        ),
                        chat_opt(
                            "o3",
                            "ご飯は、箸を食べます。",
                            "Uses を instead of で.",
                            "wrong",
                            feedback="箸を would mean eating the chopsticks! Use で for the tool.",
                        ),
                    ],
                ),
                "t2_chop": chat_turn(
                    [
                        chat_msg("箸ですか！魚も箸で食べますか。", "Chopsticks! Do you eat fish with chopsticks too?"),
                    ],
                    prompt="Confirm that you eat fish with chopsticks:",
                    options=[
                        chat_opt(
                            "o1",
                            "はい、魚も箸で食べます。",
                            "Yes, I eat fish with chopsticks too.",
                            "correct",
                            "t3",
                            feedback="Clean additive も + instrumental で.",
                        ),
                        chat_opt(
                            "o2",
                            "はい、箸で食べます。手では食べません。",
                            "Yes, I eat with chopsticks. I don't eat with my hands.",
                            "correct",
                            "t3",
                            feedback="Great negative contrast with では.",
                        ),
                        chat_opt(
                            "o3",
                            "はい、魚に箸を食べます。",
                            "Swapped particles on fish and chopsticks.",
                            "wrong",
                            feedback="Mark the dish with も/を and the utensil with で: 魚も箸で食べます.",
                        ),
                    ],
                ),
                "t2_spoon": chat_turn(
                    [
                        chat_msg("なるほど！カレーはスプーンで食べますね。", "I see! You eat curry with a spoon."),
                        chat_msg("サラダもスプーンで食べますか。", "Do you eat salad with a spoon too?"),
                    ],
                    prompt="Clarify that you eat salad with a fork or chopsticks:",
                    options=[
                        chat_opt(
                            "o1",
                            "いいえ、サラダはフォークで食べます。",
                            "No, I eat salad with a fork.",
                            "correct",
                            "t3",
                            feedback="Polite denial + right utensil marked with で.",
                        ),
                        chat_opt(
                            "o2",
                            "いいえ、スプーンでは食べません。箸で食べます。",
                            "No, I don't eat it with a spoon. I eat it with chopsticks.",
                            "correct",
                            "t3",
                            feedback="Natural contrast using では + affirmative で.",
                        ),
                        chat_opt(
                            "o3",
                            "いいえ、サラダはフォークを食べます。",
                            "Uses を instead of で on fork.",
                            "wrong",
                            feedback="フォーク is the utensil, so mark it with で (not を).",
                        ),
                    ],
                ),
                "t3": chat_turn(
                    [
                        chat_msg("ああ、そうですか！肉は、何で食べますか。", "Oh, I see! What do you eat meat with?"),
                    ],
                    prompt="Answer that you use a knife and fork (or chopsticks):",
                    options=[
                        chat_opt(
                            "o1",
                            "ナイフとフォークで食べます。",
                            "I eat it with a knife and fork.",
                            "correct",
                            "t4",
                            feedback="と joins both utensils before instrumental で.",
                        ),
                        chat_opt(
                            "o2",
                            "箸で食べます。ナイフはつかいません。",
                            "I eat it with chopsticks. I don't use a knife.",
                            "wrong",
                            feedback="使いません hasn't been unlocked yet — keep it to 食べます: 箸で食べます。",
                        ),
                        chat_opt(
                            "o3",
                            "ナイフとフォークを食べます。",
                            "Uses を instead of で.",
                            "wrong",
                            feedback="Use instrumental で for tools: ナイフとフォークで食べます.",
                        ),
                    ],
                ),
                "t4": chat_turn(
                    [
                        chat_msg("ありがとうございます！これは日本語で何と言いますか。", "Thank you! How do you say this (chopsticks) in Japanese?"),
                    ],
                    prompt="Answer Maria's language question:",
                    options=[
                        chat_opt(
                            "o1",
                            "日本語で「箸」と言います。",
                            "In Japanese, we say 'hashi'.",
                            "correct",
                            "t5",
                            feedback="Exact pattern: [Language] で「X」と言います.",
                        ),
                        chat_opt(
                            "o2",
                            "「箸」です。",
                            "It's 'hashi'.",
                            "correct",
                            "t5",
                            feedback="Short, accurate answer.",
                        ),
                        chat_opt(
                            "o3",
                            "日本語を「箸」と言います。",
                            "Uses を instead of で for language.",
                            "wrong",
                            feedback="Languages used as a medium take で, not を: 日本語で「箸」と言います.",
                        ),
                    ],
                ),
                "t5": chat_turn(
                    [
                        chat_msg("「箸」ですね！じゃあ、サンドイッチとケーキは何で食べますか。", "Hashi! Then what do you eat a sandwich and cake with?"),
                    ],
                    prompt="Explain whether you eat a sandwich by hand or cake with a fork:",
                    options=[
                        chat_opt(
                            "o1",
                            "サンドイッチは手で食べます。",
                            "I eat a sandwich by hand.",
                            "correct",
                            "t6_hand",
                            branch_label="By hand",
                            feedback="手 takes instrumental で (手で食べます).",
                        ),
                        chat_opt(
                            "o2",
                            "ケーキはフォークで食べます。",
                            "I eat cake with a fork.",
                            "correct",
                            "t6_fork",
                            branch_label="With fork",
                            feedback="Accurate utensil + で.",
                        ),
                        chat_opt(
                            "o3",
                            "サンドイッチは手を食べます。",
                            "Uses を instead of で.",
                            "wrong",
                            feedback="Use で (手で食べます) to mean 'with your hands'.",
                        ),
                    ],
                ),
                "t6_hand": chat_turn(
                    [
                        chat_msg("手で食べますね！バナナも手で食べますか。", "By hand! Do you eat bananas by hand too?"),
                    ],
                    prompt="Confirm that you eat bananas by hand:",
                    options=[
                        chat_opt(
                            "o1",
                            "はい、バナナも手で食べます。",
                            "Yes, I eat bananas by hand too.",
                            "correct",
                            "t7",
                            feedback="Clean additive も + instrumental で.",
                        ),
                        chat_opt(
                            "o2",
                            "はい、パンもバナナも手で食べます。",
                            "Yes, I eat both bread and bananas by hand.",
                            "correct",
                            "t7",
                            feedback="Natural double も pairing with 手で.",
                        ),
                        chat_opt(
                            "o3",
                            "いいえ、バナナは箸で食べます。",
                            "Bananas with chopsticks is odd here.",
                            "wrong",
                            feedback="Normally bananas are eaten by hand — say はい、バナナも手で食べます.",
                        ),
                    ],
                ),
                "t6_fork": chat_turn(
                    [
                        chat_msg("なるほど！パンもフォークで食べますか。", "I see! Do you eat bread with a fork too?"),
                    ],
                    prompt="Clarify that you eat bread by hand:",
                    options=[
                        chat_opt(
                            "o1",
                            "いいえ、パンは手で食べます。",
                            "No, I eat bread by hand.",
                            "correct",
                            "t7",
                            feedback="Clean denial + 手で食べます.",
                        ),
                        chat_opt(
                            "o2",
                            "いいえ、フォークでは食べません。手で食べます。",
                            "No, I don't eat it with a fork. I eat it by hand.",
                            "correct",
                            "t7",
                            feedback="Spot-on contrast with では + で.",
                        ),
                        chat_opt(
                            "o3",
                            "いいえ、パンは手に食べます。",
                            "Uses に instead of で.",
                            "wrong",
                            feedback="Means/tools (including 手) take で, not に.",
                        ),
                    ],
                ),
                "t7": chat_turn(
                    [
                        chat_msg("ありがとうございます！", "Thank you!"),
                        chat_msg("それは日本語で何と言いますか。", "How do you say that (hand) in Japanese?"),
                    ],
                    prompt="Answer Maria's question:",
                    options=[
                        chat_opt(
                            "o1",
                            "日本語で「手」と言います。",
                            "In Japanese, we say 'te'.",
                            "correct",
                            "t8",
                            feedback="Exact [Language] で「X」と言います pattern.",
                        ),
                        chat_opt(
                            "o2",
                            "英語でなく、日本語で「手」です。",
                            "It's 'te' in Japanese.",
                            "correct",
                            "t8",
                            feedback="Very clear explanation linking 英語 and 日本語.",
                        ),
                        chat_opt(
                            "o3",
                            "日本語に「手」と言います。",
                            "Uses に instead of で.",
                            "wrong",
                            feedback="Use で (not に) to mark the language: 日本語で「手」と言います.",
                        ),
                    ],
                ),
                "t8": chat_turn(
                    [
                        chat_msg("メモを書きます！", "I'll write a memo!"),
                        chat_msg("メモは、紙に書きますか。ノートに書きますか。", "Should I write the memo on paper or in a notebook?"),
                    ],
                    prompt="Suggest where Maria should write the memo:",
                    options=[
                        chat_opt(
                            "o1",
                            "ノートに書きます。そこに机があります。",
                            "Write it in a notebook. There's a desk over there.",
                            "correct",
                            "t9",
                            feedback="Clean に target for 書きます + あります.",
                        ),
                        chat_opt(
                            "o2",
                            "この紙に書きます。どうぞ！",
                            "Write it on this paper. Here you go!",
                            "correct",
                            "t9",
                            feedback="Natural determiner この + に + どうぞ.",
                        ),
                        chat_opt(
                            "o3",
                            "この紙を書きます。",
                            "Means 'write this paper'.",
                            "wrong",
                            feedback="You write ON paper (紙にメモを書きます), not write the paper itself.",
                        ),
                    ],
                ),
                "t9": chat_turn(
                    [
                        chat_msg("ありがとうございます！何で書きますか。", "Thank you! What do you write with?"),
                    ],
                    prompt="Choose between a pen/pencil or a smartphone:",
                    options=[
                        chat_opt(
                            "o1",
                            "ペンか鉛筆で書きます。",
                            "I write with a pen or pencil.",
                            "correct",
                            "t10_pen",
                            branch_label="Pen / pencil",
                            feedback="か links two writing tools before instrumental で.",
                        ),
                        chat_opt(
                            "o2",
                            "私はスマホでメモを書きます。",
                            "I write memos on my smartphone.",
                            "correct",
                            "t10_phone",
                            branch_label="Smartphone",
                            feedback="Device で + direct object を + 書きます.",
                        ),
                        chat_opt(
                            "o3",
                            "ペンと鉛筆を書きます。",
                            "Uses を instead of で.",
                            "wrong",
                            feedback="Tools take で (ペンで書きます), not を.",
                        ),
                    ],
                ),
                "t10_pen": chat_turn(
                    [
                        chat_msg("あ、ペンがありません。どこにありますか。", "Oh, I don't have a pen. Where is it?"),
                    ],
                    prompt="Tell Maria where the pen is:",
                    options=[
                        chat_opt(
                            "o1",
                            "辞書の隣にあります。どうぞ！",
                            "It's next to the dictionary. Here you go!",
                            "correct",
                            "t11",
                            feedback="Clear position with の隣に + あります.",
                        ),
                        chat_opt(
                            "o2",
                            "机の上にあります。本とノートの間です。",
                            "It's on the desk. Between the book and the notebook.",
                            "correct",
                            "t11",
                            feedback="Nice use of と...の間です.",
                        ),
                        chat_opt(
                            "o3",
                            "辞書の隣にいます。",
                            "Uses います for a pen.",
                            "wrong",
                            feedback="ペン is inanimate — use あります, not います.",
                        ),
                    ],
                ),
                "t10_phone": chat_turn(
                    [
                        chat_msg("スマホですか！英語で書きますか。日本語で書きますか。", "A smartphone! Do you write in English or Japanese?"),
                    ],
                    prompt="Tell Maria which language you write notes in:",
                    options=[
                        chat_opt(
                            "o1",
                            "日本語と英語で書きます。",
                            "I write in Japanese and English.",
                            "correct",
                            "t11",
                            feedback="Instrumental で marks the language.",
                        ),
                        chat_opt(
                            "o2",
                            "日本語で書きます。",
                            "I write in Japanese.",
                            "correct",
                            "t11",
                            feedback="Concise and natural reply with で.",
                        ),
                        chat_opt(
                            "o3",
                            "日本語を書きます。",
                            "Uses を instead of で.",
                            "wrong",
                            feedback="Mark the language of writing with で: 日本語で書きます.",
                        ),
                    ],
                ),
                "t11": chat_turn(
                    [
                        chat_msg("ああ、ありがとうございます！日本語のメモ、あります！", "Oh, thank you! I have my Japanese memo!"),
                    ],
                    prompt="Wrap up the conversation kindly:",
                    options=[
                        chat_opt(
                            "o1",
                            "どういたしまして！また話します！",
                            "You're welcome! We'll talk again!",
                            "correct",
                            "end_a",
                            branch_label="Friendly",
                            feedback="Warm polite closing.",
                        ),
                        chat_opt(
                            "o2",
                            "こちらこそ！またいつでもどうぞ！",
                            "Likewise! Ask anytime!",
                            "correct",
                            "end_b",
                            branch_label="Helpful",
                            feedback="Encouraging closing keeping it polite.",
                        ),
                        chat_opt(
                            "o3",
                            "いいえ、メモはありません。",
                            "Contradicts Maria's thanks.",
                            "wrong",
                            feedback="Maria just thanked you for helping her make a memo. Reply politely!",
                        ),
                    ],
                ),
                "end_a": chat_turn(
                    [
                        chat_msg("はい！また話します！", "Yes! Let's talk again!"),
                    ],
                    is_end=True,
                    end_summary="You explained utensils, writing tools, and 「X」は日本語で何と言いますか cleanly with instrumental で.",
                ),
                "end_b": chat_turn(
                    [
                        chat_msg("ありがとうございます！本当にありがとうございます！", "Thank you! Thank you so much!"),
                    ],
                    is_end=True,
                    end_summary="Great explanation of eating utensils, writing media, and language expressions.",
                ),
            },
        ),
        # ------------------------------------------------------------------
        # CHAT-N5-20-04: Languages for Email, Letters & Phone
        # ------------------------------------------------------------------
        _chat(
            "CHAT-N5-20-04",
            "Languages for Email, Letters & Phone",
            "Colleague Tom asks which languages you use for emails, paper letters, phone calls, and reading.",
            "Tom",
            "T",
            "Colleague",
            {
                "t1": chat_turn(
                    [
                        chat_msg("こんにちは！スミスさんは、会社でメールを書きますか。", "Hello! Do you write emails at the office, Smith?"),
                    ],
                    prompt="Tell Tom what language you write emails in:",
                    options=[
                        chat_opt(
                            "o1",
                            "はい、英語でメールを書きます。",
                            "Yes, I write emails in English.",
                            "correct",
                            "t2_en",
                            branch_label="English",
                            feedback="Language で + object を + 書きます.",
                        ),
                        chat_opt(
                            "o2",
                            "はい、日本語でメールを書きます。",
                            "Yes, I write emails in Japanese.",
                            "correct",
                            "t2_ja",
                            branch_label="Japanese",
                            feedback="Clean instrumental で for Japanese.",
                        ),
                        chat_opt(
                            "o3",
                            "はい、英語をメールを書きます。",
                            "Double を error.",
                            "wrong",
                            feedback="Mark the language with で, not を: 英語でメールを書きます.",
                        ),
                    ],
                ),
                "t2_en": chat_turn(
                    [
                        chat_msg("英語ですか！アメリカの会社員にも書きますか。", "English! Do you write to employees in America too?"),
                    ],
                    prompt="Answer Tom about writing to colleagues in America:",
                    options=[
                        chat_opt(
                            "o1",
                            "はい、アメリカの会社員にも英語で書きます。",
                            "Yes, I write to employees in America in English too.",
                            "correct",
                            "t3",
                            feedback="Nice layering of にも (to... too) and 英語で.",
                        ),
                        chat_opt(
                            "o2",
                            "いいえ、アメリカの友達に書きます。",
                            "No, I write to friends in America.",
                            "correct",
                            "t3",
                            feedback="Clean contrast with いいえ and recipient に.",
                        ),
                        chat_opt(
                            "o3",
                            "はい、アメリカで会社員を書きます。",
                            "Says 'write an employee in America'.",
                            "wrong",
                            feedback="Mark the recipient with に, not を: アメリカの会社員に書きます.",
                        ),
                    ],
                ),
                "t2_ja": chat_turn(
                    [
                        chat_msg("日本語ですか！すごいですね！田中先生にも日本語で書きますか。", "Japanese! Nice! Do you write to Tanaka-sensei in Japanese too?"),
                    ],
                    prompt="Confirm whether you write to Tanaka in Japanese:",
                    options=[
                        chat_opt(
                            "o1",
                            "はい、田中先生に日本語でメールを書きます。",
                            "Yes, I write emails to Tanaka-sensei in Japanese.",
                            "correct",
                            "t3",
                            feedback="Recipient に + language で + object を + 書きます.",
                        ),
                        chat_opt(
                            "o2",
                            "いいえ、先生には手紙を書きます。",
                            "No, to the teacher I write letters.",
                            "correct",
                            "t3",
                            feedback="Contrastive には marks the teacher cleanly.",
                        ),
                        chat_opt(
                            "o3",
                            "はい、田中先生で日本語に書きます。",
                            "Swapped に and で.",
                            "wrong",
                            feedback="Use に for the recipient (田中先生に) and で for the language (日本語で).",
                        ),
                    ],
                ),
                "t3": chat_turn(
                    [
                        chat_msg("なるほど。手紙も書きますか。", "I see. Do you write paper letters too?"),
                    ],
                    prompt="Tell Tom whether you write letters on paper:",
                    options=[
                        chat_opt(
                            "o1",
                            "はい、紙にペンで手紙を書きます。",
                            "Yes, I write letters on paper with a pen.",
                            "correct",
                            "t4",
                            feedback="Clean stacking of surface に, tool で, and object を.",
                        ),
                        chat_opt(
                            "o2",
                            "いいえ、手紙は書きません。スマホでメールを書きます。",
                            "No, I don't write letters. I write emails on my smartphone.",
                            "correct",
                            "t4",
                            feedback="Clear negative contrast + device で.",
                        ),
                        chat_opt(
                            "o3",
                            "はい、手紙で紙を書きます。",
                            "Reversed tool/object.",
                            "wrong",
                            feedback="You write 手紙 (letter) ON 紙 (paper): 紙に手紙を書きます.",
                        ),
                    ],
                ),
                "t4": chat_turn(
                    [
                        chat_msg("そうですか。トムさんの友達は、フランス人ですか。", "I see. Are your friends French?"),
                    ],
                    prompt="Answer about your friend's nationality and language:",
                    options=[
                        chat_opt(
                            "o1",
                            "はい、フランス人です。フランス語で話します。",
                            "Yes, my friend is French. We speak in French.",
                            "correct",
                            "t5",
                            feedback="Instrumental で marks the spoken language.",
                        ),
                        chat_opt(
                            "o2",
                            "いいえ、韓国人です。韓国語と日本語で話します。",
                            "No, my friend is Korean. We speak in Korean and Japanese.",
                            "correct",
                            "t5",
                            feedback="Natural denial + two languages connected by と before で.",
                        ),
                        chat_opt(
                            "o3",
                            "はい、フランス人を話します。",
                            "Uses を instead of で with 話します.",
                            "wrong",
                            feedback="Use で for the language you speak in: フランス語で話します.",
                        ),
                    ],
                ),
                "t5": chat_turn(
                    [
                        chat_msg("電話でも話しますか。", "Do you speak on the phone too?"),
                    ],
                    prompt="Tell Tom what language you use on the phone:",
                    options=[
                        chat_opt(
                            "o1",
                            "はい、電話で日本語を話します。",
                            "Yes, I speak Japanese on the phone.",
                            "correct",
                            "t6_ja",
                            branch_label="Japanese phone",
                            feedback="電話で marks the communication medium cleanly.",
                        ),
                        chat_opt(
                            "o2",
                            "はい、電話では英語で話します。",
                            "Yes, on the phone I speak in English.",
                            "correct",
                            "t6_en",
                            branch_label="English phone",
                            feedback="Natural contrast では + language で.",
                        ),
                        chat_opt(
                            "o3",
                            "はい、電話に話します。",
                            "Uses に instead of で.",
                            "wrong",
                            feedback="Medium of communication takes で: 電話で話します.",
                        ),
                    ],
                ),
                "t6_ja": chat_turn(
                    [
                        chat_msg("電話で日本語ですか！その電話は、スマホですか。", "Japanese on the phone! Is that phone a smartphone?"),
                    ],
                    prompt="Confirm what phone you use:",
                    options=[
                        chat_opt(
                            "o1",
                            "はい、私のスマホで話します。",
                            "Yes, I speak on my smartphone.",
                            "correct",
                            "t7",
                            feedback="Possessive 私の + instrumental で.",
                        ),
                        chat_opt(
                            "o2",
                            "いいえ、会社の電話で話します。",
                            "No, I speak on the company phone.",
                            "correct",
                            "t7",
                            feedback="Natural contrast with 会社の電話で.",
                        ),
                        chat_opt(
                            "o3",
                            "はい、私のスマホを話します。",
                            "Uses を instead of で.",
                            "wrong",
                            feedback="Devices take で (スマホで話します), not を.",
                        ),
                    ],
                ),
                "t6_en": chat_turn(
                    [
                        chat_msg("なるほど。私は会社で電話を聞きます。", "I see. I answer/hear the phone at the office."),
                        chat_msg("トムさんは、どこで電話をしますか。あ、話しますか。", "Where do you talk on the phone?"),
                    ],
                    prompt="Tell Tom where you usually make phone calls:",
                    options=[
                        chat_opt(
                            "o1",
                            "家の部屋で話します。",
                            "I talk in my room at home.",
                            "correct",
                            "t7",
                            feedback="Action location で with 話します.",
                        ),
                        chat_opt(
                            "o2",
                            "カフェの外で話します。",
                            "I talk outside the cafe.",
                            "correct",
                            "t7",
                            feedback="Uses spatial 外 + action location で.",
                        ),
                        chat_opt(
                            "o3",
                            "家の部屋に話します。",
                            "Uses に instead of で.",
                            "wrong",
                            feedback="Action location for 話します requires で, not に.",
                        ),
                    ],
                ),
                "t7": chat_turn(
                    [
                        chat_msg("あ、すみません。これは日本語で何と言いますか。", "Oh, excuse me. How do you say this (email) in Japanese?"),
                    ],
                    prompt="Answer Tom's quick word check:",
                    options=[
                        chat_opt(
                            "o1",
                            "日本語で「メール」と言います。",
                            "In Japanese, we say 'meeru'.",
                            "correct",
                            "t8",
                            feedback="Exact [Language] で「X」と言います.",
                        ),
                        chat_opt(
                            "o2",
                            "「メール」と言います。",
                            "We say 'meeru'.",
                            "correct",
                            "t8",
                            feedback="Concise and completely natural.",
                        ),
                        chat_opt(
                            "o3",
                            "「手紙」と言います。",
                            "Wrong word (means paper letter).",
                            "wrong",
                            feedback="手紙 is a paper letter. Email is メール!",
                        ),
                    ],
                ),
                "t8": chat_turn(
                    [
                        chat_msg("「メール」ですね！ありがとうございます。", "Meeru! Thank you."),
                        chat_msg("日本の友達に、メールを書きますか。", "Do you write emails to your Japanese friends?"),
                    ],
                    prompt="Answer whether you write emails to Japanese friends:",
                    options=[
                        chat_opt(
                            "o1",
                            "はい、日本語にメールを書きます。",
                            "Uses に instead of で for the language.",
                            "wrong",
                            feedback="Mark the language of writing with で (not に): はい、日本語でメールを書きます。",
                        ),
                        chat_opt(
                            "o2",
                            "はい、日本語でメールを書きます。",
                            "Yes, I write emails in Japanese.",
                            "correct",
                            "t9",
                            feedback="Clean instrumental で + object を.",
                        ),
                        chat_opt(
                            "o3",
                            "いいえ、友達とは英語で話します。メールは書きません。",
                            "No, I speak with friends in English. I don't write emails.",
                            "correct",
                            "t9",
                            feedback="Clear contrast with は and negative 書きません.",
                        ),
                    ],
                ),
                "t9": chat_turn(
                    [
                        chat_msg("なるほど。雑誌や本は、何語で読みますか。", "I see. In what language do you read magazines and books?"),
                    ],
                    prompt="Choose which languages you read magazines/books in:",
                    options=[
                        chat_opt(
                            "o1",
                            "日本語の雑誌を読みます。",
                            "I read Japanese magazines.",
                            "correct",
                            "t10_ja",
                            branch_label="Japanese mags",
                            feedback="Clean の modifier + を + 読みます.",
                        ),
                        chat_opt(
                            "o2",
                            "英語とフランス語の本を読みます。",
                            "I read English and French books.",
                            "correct",
                            "t10_ef",
                            branch_label="English & French",
                            feedback="Great pairing with と + の + を.",
                        ),
                        chat_opt(
                            "o3",
                            "日本語の雑誌に読みます。",
                            "Uses に instead of を.",
                            "wrong",
                            feedback="読みます takes direct object を, not に.",
                        ),
                    ],
                ),
                "t10_ja": chat_turn(
                    [
                        chat_msg("日本語の雑誌はどこで買いますか。", "Where do you buy Japanese magazines?"),
                    ],
                    prompt="Tell Tom where you buy them:",
                    options=[
                        chat_opt(
                            "o1",
                            "駅の近くのコンビニで買います。",
                            "I buy them at the convenience store near the station.",
                            "correct",
                            "t11",
                            feedback="Combines 駅の近く with action location で.",
                        ),
                        chat_opt(
                            "o2",
                            "あの店に本を買います。",
                            "Uses に instead of で for the shop.",
                            "wrong",
                            feedback="買います is an action verb, so use で for the store: あの店で本を買います。",
                        ),
                        chat_opt(
                            "o3",
                            "駅の近くの店に買います。",
                            "Uses に instead of で.",
                            "wrong",
                            feedback="買います is an action verb, so use で for the store.",
                        ),
                    ],
                ),
                "t10_ef": chat_turn(
                    [
                        chat_msg("英語とフランス語の本ですか！辞書も読みますか。", "English and French books! Do you use/read a dictionary too?"),
                    ],
                    prompt="Confirm that you check your dictionary:",
                    options=[
                        chat_opt(
                            "o1",
                            "はい、英語の辞書も読みます。",
                            "Yes, I read an English dictionary too.",
                            "correct",
                            "t11",
                            feedback="Clean additive も + 読みます.",
                        ),
                        chat_opt(
                            "o2",
                            "はい、スマホの辞書を見ます。",
                            "Yes, I look at the dictionary on my smartphone.",
                            "correct",
                            "t11",
                            feedback="Natural の phrase + 見ます.",
                        ),
                        chat_opt(
                            "o3",
                            "はい、英語の辞書も聞きます。",
                            "Wrong verb for a dictionary.",
                            "wrong",
                            feedback="Use 見ます (look at) or 読みます (read) for a dictionary, not 聞きます.",
                        ),
                    ],
                ),
                "t11": chat_turn(
                    [
                        chat_msg("なるほど。私も日本語のメールを書きます！", "I see. I'll write emails in Japanese too!"),
                    ],
                    prompt="Wrap up the conversation politely:",
                    options=[
                        chat_opt(
                            "o1",
                            "はい、どうぞよろしくお願いします！",
                            "Yes, please keep in touch / thank you!",
                            "correct",
                            "end_a",
                            branch_label="Polite",
                            feedback="Classic polite closing phrase.",
                        ),
                        chat_opt(
                            "o2",
                            "ありがとうございます！またメールで話します。",
                            "Thank you! We'll talk by email again.",
                            "correct",
                            "end_b",
                            branch_label="Email sign-off",
                            feedback="Clean tie-in to the chat topic with メールで.",
                        ),
                        chat_opt(
                            "o3",
                            "メールは書きません。",
                            "Refuses email abruptly.",
                            "wrong",
                            feedback="Finish warmly and naturally matching Tom's friendly message.",
                        ),
                    ],
                ),
                "end_a": chat_turn(
                    [
                        chat_msg("はい！よろしくお願いします！", "Yes! Take care!"),
                    ],
                    is_end=True,
                    end_summary="You talked fluently about languages, email, paper letters, and phone calls with instrumental で.",
                ),
                "end_b": chat_turn(
                    [
                        chat_msg("はい、メールで見ます！ありがとうございます！", "Yes, I'll check by email! Thank you!"),
                    ],
                    is_end=True,
                    end_summary="Great communication wrap-up pairing languages, devices, and locations accurately.",
                ),
            },
        ),
        # ------------------------------------------------------------------
        # CHAT-N5-20-05: Part-Time Shop Job & Everyday Errands
        # ------------------------------------------------------------------
        _chat(
            "CHAT-N5-20-05",
            "Part-Time Shop Job & Everyday Errands",
            "Your friend Anna asks about your job at the shop near the station and what you buy on errands.",
            "Anna",
            "A",
            "Friend",
            {
                "t1": chat_turn(
                    [
                        chat_msg("こんにちは！今、どこで働きますか。", "Hello! Where do you work now?"),
                    ],
                    prompt="Tell Anna whether you work at a cafe or a convenience store:",
                    options=[
                        chat_opt(
                            "o1",
                            "駅の近くのコンビニで働きます。",
                            "I work at the convenience store near the station.",
                            "correct",
                            "t2_conv",
                            branch_label="Convenience store",
                            feedback="Action location で marks where you work.",
                        ),
                        chat_opt(
                            "o2",
                            "大学の前のカフェで働きます。",
                            "I work at the cafe in front of the university.",
                            "correct",
                            "t2_cafe",
                            branch_label="Cafe",
                            feedback="Exact use of の前 + action marker で.",
                        ),
                        chat_opt(
                            "o3",
                            "駅の近くのコンビニに働きます。",
                            "Uses に instead of で.",
                            "wrong",
                            feedback="働きます is an action verb — use で (not に) for the workplace.",
                        ),
                    ],
                ),
                "t2_conv": chat_turn(
                    [
                        chat_msg("コンビニですか！誰がそこにいますか。", "A convenience store! Who is there?"),
                        chat_msg("友達もそこで働きますか。", "Do friends work there too?"),
                    ],
                    prompt="Tell Anna who works with you at the store:",
                    options=[
                        chat_opt(
                            "o1",
                            "はい、友達のケンさんもそこで働きます。",
                            "Yes, my friend Ken also works there.",
                            "correct",
                            "t3",
                            feedback="Natural possessive の + additive も + location で.",
                        ),
                        chat_opt(
                            "o2",
                            "いいえ、友達はいません。会社の人がいます。",
                            "No, my friends aren't there. Company staff are there.",
                            "correct",
                            "t3",
                            feedback="Sharp animate existence using いません/います.",
                        ),
                        chat_opt(
                            "o3",
                            "はい、友達はそこにありません。",
                            "Uses ありません for a person.",
                            "wrong",
                            feedback="Friends are animate — use います/いません, not あります/ありません.",
                        ),
                    ],
                ),
                "t2_cafe": chat_turn(
                    [
                        chat_msg("カフェですか！いいですね！友達もそこで働きますか。", "A cafe! Nice! Do friends work there too?"),
                    ],
                    prompt="Answer who else is at the cafe:",
                    options=[
                        chat_opt(
                            "o1",
                            "はい、マリアさんもそこで働きます。",
                            "Yes, Maria works there too.",
                            "correct",
                            "t3",
                            feedback="Clean も + action location で.",
                        ),
                        chat_opt(
                            "o2",
                            "いいえ、リサさんはレストランで働きます。",
                            "No, Lisa works at a restaurant.",
                            "correct",
                            "t3",
                            feedback="Contrastive は + action location で.",
                        ),
                        chat_opt(
                            "o3",
                            "いいえ、マリアさんはレストランに働きます。",
                            "Uses に instead of で with 働きます.",
                            "wrong",
                            feedback="Use で for the workplace before 働きます.",
                        ),
                    ],
                ),
                "t3": chat_turn(
                    [
                        chat_msg("なるほど。その店は、レストランの隣にありますか。", "I see. Is that shop next to the restaurant?"),
                    ],
                    prompt="Confirm the shop's exact position:",
                    options=[
                        chat_opt(
                            "o1",
                            "はい、レストランの隣にあります。",
                            "Yes, it's next to the restaurant.",
                            "correct",
                            "t4",
                            feedback="Exact use of の隣に + あります.",
                        ),
                        chat_opt(
                            "o2",
                            "いいえ、銀行とレストランの間にあります。",
                            "No, it's between the bank and the restaurant.",
                            "correct",
                            "t4",
                            feedback="Spot-on [A] と [B] の間に pattern.",
                        ),
                        chat_opt(
                            "o3",
                            "はい、レストランの隣であります。",
                            "Uses で instead of に with あります.",
                            "wrong",
                            feedback="Existence verbs (あります/います) always require に, not で.",
                        ),
                    ],
                ),
                "t4": chat_turn(
                    [
                        chat_msg("ああ、そこですか！店の鍵は、誰の鍵ですか。", "Oh, there! Whose key is the shop key?"),
                    ],
                    prompt="Clarify whose key it is:",
                    options=[
                        chat_opt(
                            "o1",
                            "店の鍵は、あの方の鍵です。",
                            "The shop key is that person's key.",
                            "correct",
                            "t5",
                            feedback="Polite あの方 + possessive の.",
                        ),
                        chat_opt(
                            "o2",
                            "私の鍵じゃありません。会社の鍵です。",
                            "It's not my key. It's the company's key.",
                            "correct",
                            "t5",
                            feedback="Natural denial じゃありません + の.",
                        ),
                        chat_opt(
                            "o3",
                            "私を鍵です。",
                            "Uses を instead of の.",
                            "wrong",
                            feedback="Possession requires の: 私の鍵です.",
                        ),
                    ],
                ),
                "t5": chat_turn(
                    [
                        chat_msg("なるほど。ところで、ここで昼ご飯を買いますか。レストランで食べますか。", "I see. By the way, do you buy lunch here or eat at a restaurant?"),
                    ],
                    prompt="Choose your everyday lunch errand:",
                    options=[
                        chat_opt(
                            "o1",
                            "コンビニでパンとジュースを買います。",
                            "I buy bread and juice at the convenience store.",
                            "correct",
                            "t6_conv",
                            branch_label="Buy at store",
                            feedback="Action location で + direct objects with と + を.",
                        ),
                        chat_opt(
                            "o2",
                            "隣のレストランでカレーを食べます。",
                            "I eat curry at the restaurant next door.",
                            "correct",
                            "t6_rest",
                            branch_label="Eat at restaurant",
                            feedback="Clear の neighbor + location で + を.",
                        ),
                        chat_opt(
                            "o3",
                            "コンビニにパンを買います。",
                            "Uses に instead of で with 買います.",
                            "wrong",
                            feedback="買います is an action verb — mark the shop with で, not に.",
                        ),
                    ],
                ),
                "t6_conv": chat_turn(
                    [
                        chat_msg("私もそこで買います！何を買いますか。", "I buy there too! What else do you buy?"),
                        chat_msg("傘もそこにありますか。", "Are there umbrellas there too?"),
                    ],
                    prompt="Confirm that umbrellas and magazines are inside the store:",
                    options=[
                        chat_opt(
                            "o1",
                            "はい、店の中に傘があります。",
                            "Yes, there are umbrellas inside the store.",
                            "correct",
                            "t7",
                            feedback="Inanimate existence with の中にあります.",
                        ),
                        chat_opt(
                            "o2",
                            "はい、傘も雑誌もあります。",
                            "Yes, there are both umbrellas and magazines.",
                            "correct",
                            "t7",
                            feedback="Clean double も with あります.",
                        ),
                        chat_opt(
                            "o3",
                            "はい、店の中に傘がいます。",
                            "Uses います for umbrellas.",
                            "wrong",
                            feedback="傘 (umbrella) is inanimate — use あります, not います.",
                        ),
                    ],
                ),
                "t6_rest": chat_turn(
                    [
                        chat_msg("レストランのカレー、いいですね！水も飲みますか。", "Restaurant curry sounds nice! Do you drink water too?"),
                    ],
                    prompt="Tell Anna what you drink at the restaurant:",
                    options=[
                        chat_opt(
                            "o1",
                            "はい、水とお茶を飲みます。",
                            "Yes, I drink water and tea.",
                            "correct",
                            "t7",
                            feedback="Clean と pair + を + 飲みます.",
                        ),
                        chat_opt(
                            "o2",
                            "いいえ、水は飲みません。お酒も飲みます。",
                            "Says you drink alcohol instead of tea.",
                            "wrong",
                            feedback="Match the natural cafe drink: いいえ、水は飲みません。お茶を飲みます。",
                        ),
                        chat_opt(
                            "o3",
                            "はい、水を飲みません。",
                            "Mismatch between はい and negative.",
                            "wrong",
                            feedback="Match はい with affirmative 飲みます, or いいえ with negative 飲みません.",
                        ),
                    ],
                ),
                "t7": chat_turn(
                    [
                        chat_msg("なるほど。家の近くにもコンビニがありますか。", "I see. Is there a convenience store near your home too?"),
                    ],
                    prompt="Answer about the shop near your home:",
                    options=[
                        chat_opt(
                            "o1",
                            "はい、家の近くにコンビニがあります。",
                            "Yes, there's a convenience store near my home.",
                            "correct",
                            "t8",
                            feedback="Accurate の近くに + あります.",
                        ),
                        chat_opt(
                            "o2",
                            "いいえ、家の近くにはありません。駅の前にあります。",
                            "No, there isn't one near my home. There's one in front of the station.",
                            "correct",
                            "t8",
                            feedback="Great contrast with にはありません and 駅の前に.",
                        ),
                        chat_opt(
                            "o3",
                            "はい、家の近くでコンビニがあります。",
                            "Uses で instead of に with あります.",
                            "wrong",
                            feedback="Existence あります always takes に, never で.",
                        ),
                    ],
                ),
                "t8": chat_turn(
                    [
                        chat_msg("あ、店に犬はいますか。", "Oh, is there a dog at the shop?"),
                    ],
                    prompt="Answer clearly about the dog:",
                    options=[
                        chat_opt(
                            "o1",
                            "いいえ、店の中に犬はいません。外にいます。",
                            "No, there's no dog inside the shop. It's outside.",
                            "correct",
                            "t9",
                            feedback="Exact animate negation いません + contrast 外にいます.",
                        ),
                        chat_opt(
                            "o2",
                            "いいえ、違います。猫がいます。",
                            "No, that's wrong. There's a cat.",
                            "correct",
                            "t9",
                            feedback="Clean 違います correction + animate います.",
                        ),
                        chat_opt(
                            "o3",
                            "いいえ、犬はありません。",
                            "Uses ありません for a dog.",
                            "wrong",
                            feedback="犬 (dog) is animate — use いません, not ありません.",
                        ),
                    ],
                ),
                "t9": chat_turn(
                    [
                        chat_msg("かわいいですね！ここで何を買いますか。", "Cute! What else do you buy here?"),
                    ],
                    prompt="Choose your errand items:",
                    options=[
                        chat_opt(
                            "o1",
                            "傘とペンを買います。",
                            "I'll buy an umbrella and a pen.",
                            "correct",
                            "t10_goods",
                            branch_label="Umbrella & pen",
                            feedback="Clean と pair + を + 買います.",
                        ),
                        chat_opt(
                            "o2",
                            "雑誌とコーヒーを買います。",
                            "I'll buy a magazine and coffee.",
                            "correct",
                            "t10_mag",
                            branch_label="Magazine & coffee",
                            feedback="Accurate object を + 買います.",
                        ),
                        chat_opt(
                            "o3",
                            "傘とペンに買います。",
                            "Uses に instead of を.",
                            "wrong",
                            feedback="Mark items you buy with direct-object を, not に.",
                        ),
                    ],
                ),
                "t10_goods": chat_turn(
                    [
                        chat_msg("傘ですか！その傘は誰のですか。", "An umbrella! Whose is that umbrella?"),
                    ],
                    prompt="Say it's for yourself or clarify the owner:",
                    options=[
                        chat_opt(
                            "o1",
                            "私のです。",
                            "It's mine.",
                            "correct",
                            "t11",
                            feedback="Simple, natural possessive answer.",
                        ),
                        chat_opt(
                            "o2",
                            "私のではありません。友達の傘です。",
                            "It's not mine. It's my friend's umbrella.",
                            "correct",
                            "t11",
                            feedback="Clear negative possessive + right owner.",
                        ),
                        chat_opt(
                            "o3",
                            "私を傘です。",
                            "Uses を instead of の.",
                            "wrong",
                            feedback="Use possessive の (私の傘です / 私のです), not を.",
                        ),
                    ],
                ),
                "t10_mag": chat_turn(
                    [
                        chat_msg("雑誌ですか！英語の雑誌ですか。日本語の雑誌ですか。", "A magazine! An English magazine or a Japanese magazine?"),
                    ],
                    prompt="Answer which language the magazine is in:",
                    options=[
                        chat_opt(
                            "o1",
                            "日本語の雑誌です。",
                            "It's a Japanese magazine.",
                            "correct",
                            "t11",
                            feedback="Clean の modifier before です.",
                        ),
                        chat_opt(
                            "o2",
                            "英語の雑誌ではありません。日本語の雑誌です。",
                            "It's not an English magazine. It's a Japanese magazine.",
                            "correct",
                            "t11",
                            feedback="Clear denial followed by the right language.",
                        ),
                        chat_opt(
                            "o3",
                            "日本語で雑誌です。",
                            "Uses で instead of の.",
                            "wrong",
                            feedback="Connect two nouns with の (日本語の雑誌), not で.",
                        ),
                    ],
                ),
                "t11": chat_turn(
                    [
                        chat_msg("なるほど。私も駅のコンビニで買います！ありがとうございます！", "I see. I'll buy at the station convenience store too! Thanks!"),
                    ],
                    prompt="Wrap up the chat with Anna:",
                    options=[
                        chat_opt(
                            "o1",
                            "どういたしまして！また店で話します！",
                            "You're welcome! We'll talk at the shop again!",
                            "correct",
                            "end_a",
                            branch_label="See you at shop",
                            feedback="Ties cleanly back to the shop workplace with で.",
                        ),
                        chat_opt(
                            "o2",
                            "こちらこそ、ありがとうございます！またね！",
                            "Thank you too! See you!",
                            "correct",
                            "end_b",
                            branch_label="Casual goodbye",
                            feedback="Natural friendly wrap-up.",
                        ),
                        chat_opt(
                            "o3",
                            "いいえ、店で働きません。",
                            "Contradicts the whole chat.",
                            "wrong",
                            feedback="Close politely matching Anna's friendly sign-off.",
                        ),
                    ],
                ),
                "end_a": chat_turn(
                    [
                        chat_msg("はい！また話します！", "Yes! Talk again soon!"),
                    ],
                    is_end=True,
                    end_summary="You talked through a part-time shop job and everyday errands using action で, existence に, and direct-object を.",
                ),
                "end_b": chat_turn(
                    [
                        chat_msg("はい！またね！", "Yes! See you!"),
                    ],
                    is_end=True,
                    end_summary="Natural errands wrap-up contrasting animate/inanimate existence, possessions, and store actions.",
                ),
            },
        ),
    ]

    return build_conversation_lab_node(
        node_id="N5-NODE-20",
        batch_number=4,
        slug="conversation-milestone-lab-04",
        title="Conversation Lab: Cafes, Work & Everyday Verbs",
        display_order=20,
        prerequisites=["N5-NODE-19"],
        pedagogical_focus="5 branching chats synthesizing Nodes 01-19: transitive を, action location で, instrumental で, and daily verbs.",
        grammar_summary={
            "rule_id": "GR-N5-20",
            "name": "Conversation Lab: Cafes, Work & Everyday Verbs",
            "syntax_pattern": "[Place] で [O] を [Verb-ます/ません] / [Tool/Language] で [Verb]",
            "explanation": "Zero new vocabulary or kanji. 5 branching chats strictly limited to Nodes 01-19.",
            "particle_mechanics": "Distinguishes direct object を, action site で, and instrumental で from static existence に.",
        },
        chats=chats,
    )


def build_lab_25() -> Dict[str, Any]:
    """N5-NODE-25: Commuting & Getting Around (strictly Nodes 01-24)."""
    chats = [
        # ------------------------------------------------------------------
        # CHAT-N5-25-01: Morning Commute Route to University
        # ------------------------------------------------------------------
        _chat(
            "CHAT-N5-25-01",
            "Morning Commute Route to University",
            "Your classmate Ken asks how you get from home to the university every morning and how long the route takes.",
            "Ken",
            "K",
            "Classmate",
            {
                "t1": chat_turn(
                    [
                        chat_msg("こんにちは！いつも何で大学へ行きますか。", "Hello! How do you always go to the university?"),
                    ],
                    prompt="Tell Ken how you commute to university:",
                    options=[
                        chat_opt(
                            "o1",
                            "電車で大学へ行きます。",
                            "I go to the university by train.",
                            "correct",
                            "t2_train",
                            branch_label="By train",
                            feedback="Vehicle で + destination へ + 行きます.",
                        ),
                        chat_opt(
                            "o2",
                            "自転車か歩いて大学へ行きます。",
                            "I go to the university by bicycle or on foot.",
                            "correct",
                            "t2_walk",
                            branch_label="Bike / walk",
                            feedback="Notice 歩いて takes NO で!",
                        ),
                        chat_opt(
                            "o3",
                            "歩いてで大学へ行きます。",
                            "Adds で after 歩いて.",
                            "wrong",
                            feedback="歩いて already means 'on foot' — NEVER add で after 歩いて!",
                        ),
                    ],
                ),
                "t2_train": chat_turn(
                    [
                        chat_msg("電車ですか！家から駅まで、どうやって行きますか。", "By train! How do you get from your home to the station?"),
                    ],
                    prompt="Explain your first leg from home to the station:",
                    options=[
                        chat_opt(
                            "o1",
                            "家から駅まで歩いて行きます。",
                            "I walk from home to the station.",
                            "correct",
                            "t3",
                            feedback="Clean から〜まで span + 歩いて (no で).",
                        ),
                        chat_opt(
                            "o2",
                            "家から駅までバスで行きます。",
                            "I take the bus from home to the station.",
                            "correct",
                            "t3",
                            feedback="Clear から〜まで origin/terminus + vehicle で.",
                        ),
                        chat_opt(
                            "o3",
                            "家まで駅から歩いて行きます。",
                            "Swapped から and まで.",
                            "wrong",
                            feedback="Use から on the starting point (家から) and まで on the destination (駅まで).",
                        ),
                    ],
                ),
                "t2_walk": chat_turn(
                    [
                        chat_msg("自転車か歩いてですか！家は大学の近くにありますか。", "By bike or on foot! Is your home near the university?"),
                    ],
                    prompt="Confirm how close your home is to the university:",
                    options=[
                        chat_opt(
                            "o1",
                            "はい、家の近くに大学があります。",
                            "Yes, the university is near my home.",
                            "correct",
                            "t3",
                            feedback="Accurate の近くに + あります.",
                        ),
                        chat_opt(
                            "o2",
                            "はい、歩いて十五分かかります。",
                            "Yes, it takes 15 minutes on foot.",
                            "correct",
                            "t3",
                            feedback="Clean 歩いて (no で) + duration + かかります.",
                        ),
                        chat_opt(
                            "o3",
                            "はい、自転車に大学へ行きます。",
                            "Uses に instead of で for bicycle.",
                            "wrong",
                            feedback="Means of transport take で (自転車で), not に.",
                        ),
                    ],
                ),
                "t3": chat_turn(
                    [
                        chat_msg("なるほど。家から大学まで、どのくらいかかりますか。", "I see. How long does it take from home to the university?"),
                    ],
                    prompt="Tell Ken the total commute time:",
                    options=[
                        chat_opt(
                            "o1",
                            "三十分かかります。",
                            "It takes 30 minutes.",
                            "correct",
                            "t4",
                            feedback="Natural duration + かかります.",
                        ),
                        chat_opt(
                            "o2",
                            "二十分かかります。一時間はかかりません。",
                            "It takes 20 minutes. It doesn't take an hour.",
                            "correct",
                            "t4",
                            feedback="Great contrast using かかります and negative かかりません.",
                        ),
                        chat_opt(
                            "o3",
                            "三十分に行きます。",
                            "Uses 行きます instead of かかります.",
                            "wrong",
                            feedback="To express how long a trip takes, use かかります (not 行きます).",
                        ),
                    ],
                ),
                "t4": chat_turn(
                    [
                        chat_msg("私は地下鉄で大学へ来ます。駅は公園の隣にあります。", "I come to the university by subway. The station is next to the park."),
                        chat_msg("あなたの駅も公園の近くですか。", "Is your station near the park too?"),
                    ],
                    prompt="Answer about your station's location:",
                    options=[
                        chat_opt(
                            "o1",
                            "いいえ、銀行とコンビニの間にあります。",
                            "No, it's between the bank and the convenience store.",
                            "correct",
                            "t5",
                            feedback="Exact [A] と [B] の間に + あります.",
                        ),
                        chat_opt(
                            "o2",
                            "はい、公園の前にあります。",
                            "Yes, it's in front of the park.",
                            "correct",
                            "t5",
                            feedback="Clean の前に + あります.",
                        ),
                        chat_opt(
                            "o3",
                            "はい、公園の前であります。",
                            "Uses で instead of に with あります.",
                            "wrong",
                            feedback="Static existence あります requires に, never で.",
                        ),
                    ],
                ),
                "t5": chat_turn(
                    [
                        chat_msg("ああ、そこですか！いつも一人で行きますか。友達と行きますか。", "Oh, there! Do you always go alone, or with a friend?"),
                    ],
                    prompt="Tell Ken whether you commute alone or with someone:",
                    options=[
                        chat_opt(
                            "o1",
                            "一人で行きます。",
                            "I go alone.",
                            "correct",
                            "t6_alone",
                            branch_label="Alone",
                            feedback="一人で expresses 'alone' with NO と!",
                        ),
                        chat_opt(
                            "o2",
                            "兄と行きます。兄も学生です。",
                            "I go with my older brother. My brother is a student too.",
                            "correct",
                            "t6_bro",
                            branch_label="With brother",
                            feedback="Accompaniment と + additive も.",
                        ),
                        chat_opt(
                            "o3",
                            "一人と行きます。",
                            "Uses と after 一人.",
                            "wrong",
                            feedback="Use で (not と) after 一人: 一人で行きます.",
                        ),
                    ],
                ),
                "t6_alone": chat_turn(
                    [
                        chat_msg("一人ですか。電車の中で何をしますか。", "Alone! What do you do inside the train?"),
                    ],
                    prompt="Tell Ken what you read or listen to during the commute:",
                    options=[
                        chat_opt(
                            "o1",
                            "スマホでラジオを聞きます。本も読みます。",
                            "I listen to the radio on my smartphone. I read books too.",
                            "correct",
                            "t7",
                            feedback="Clean device で + を + 聞きます/読みます.",
                        ),
                        chat_opt(
                            "o2",
                            "日本語の辞書と雑誌を見ます。",
                            "I look at a Japanese dictionary and magazines.",
                            "correct",
                            "t7",
                            feedback="Natural と + を + 見ます.",
                        ),
                        chat_opt(
                            "o3",
                            "電車のに本を読みます。",
                            "Uses に instead of で for action location.",
                            "wrong",
                            feedback="Mark where an action takes place with で: 電車の中で本を読みます.",
                        ),
                    ],
                ),
                "t6_bro": chat_turn(
                    [
                        chat_msg("お兄さんとですか！いいですね！お兄さんは、駅の近くで誰に会いますか。", "With your older brother! Nice! Does he meet anyone near the station?"),
                    ],
                    prompt="Answer who your brother meets at the station:",
                    options=[
                        chat_opt(
                            "o1",
                            "はい、駅で友達に会います。",
                            "Yes, he meets a friend at the station.",
                            "correct",
                            "t7",
                            feedback="Spot-on! Action location で + person に + 会います.",
                        ),
                        chat_opt(
                            "o2",
                            "いいえ、誰にも会いません。一人で行きます。",
                            "No, he doesn't meet anyone. He goes alone.",
                            "correct",
                            "t7",
                            feedback="Clean 誰にも + negative + 一人で.",
                        ),
                        chat_opt(
                            "o3",
                            "はい、駅で友達を会います。",
                            "Uses を instead of に with 会います.",
                            "wrong",
                            feedback="会います ALWAYS takes に for the person you meet: 友達に会います.",
                        ),
                    ],
                ),
                "t7": chat_turn(
                    [
                        chat_msg("なるほど。あめの日も自転車ですか。", "I see. On rainy days, do you also use a bicycle?"),
                    ],
                    prompt="Explain how you commute when it rains:",
                    options=[
                        chat_opt(
                            "o1",
                            "いいえ、自転車で行きません。バスで行きます。",
                            "No, I don't go by bicycle. I go by bus.",
                            "correct",
                            "t8",
                            feedback="Clean vehicle で contrast.",
                        ),
                        chat_opt(
                            "o2",
                            "いいえ、タクシーか電車で行きます。",
                            "No, I go by taxi or train.",
                            "correct",
                            "t8",
                            feedback="か links vehicle choices naturally before で.",
                        ),
                        chat_opt(
                            "o3",
                            "いいえ、バスに行きます。",
                            "Uses に instead of で on bus.",
                            "wrong",
                            feedback="Vehicles take で (バスで行きます), not に.",
                        ),
                    ],
                ),
                "t8": chat_turn(
                    [
                        chat_msg("そうですね！タクシーは駅前から大学のもんまでどのくらいかかりますか。", "True! How long does a taxi take from the station front to the university gate?"),
                    ],
                    prompt="Tell Ken the taxi duration from the station to the university:",
                    options=[
                        chat_opt(
                            "o1",
                            "駅から大学までタクシーで十分かかります。",
                            "It takes 10 minutes by taxi from the station to the university.",
                            "correct",
                            "t9",
                            feedback="Full から〜まで + vehicle で + duration + かかります.",
                        ),
                        chat_opt(
                            "o2",
                            "五分かかります。十分はかかりません。",
                            "It takes 5 minutes. It doesn't take 10 minutes.",
                            "correct",
                            "t9",
                            feedback="Sharp contrast with かかります and かかりません.",
                        ),
                        chat_opt(
                            "o3",
                            "駅へ大学からタクシーで十分かかります。",
                            "Swapped から/まで and used へ wrong.",
                            "wrong",
                            feedback="Start with から and end with まで: 駅から大学まで.",
                        ),
                    ],
                ),
                "t9": chat_turn(
                    [
                        chat_msg("ああ、はやいですね！大学の後、どこへ行きますか。", "Oh, that's fast! After university, where do you go?"),
                    ],
                    prompt="Say where you head after class:",
                    options=[
                        chat_opt(
                            "o1",
                            "駅の前のカフェへ行きます。それから家へ帰ります。",
                            "I go to the cafe in front of the station. Then I go back home.",
                            "correct",
                            "t10_cafe",
                            branch_label="Cafe then home",
                            feedback="Uses 行きます (go) and 帰ります (return home) accurately.",
                        ),
                        chat_opt(
                            "o2",
                            "どこへも行きません。家へ帰ります。",
                            "I don't go anywhere. I go straight back home.",
                            "correct",
                            "t10_home",
                            branch_label="Straight home",
                            feedback="Great use of どこへも + negative + 帰ります.",
                        ),
                        chat_opt(
                            "o3",
                            "家へ行きます。",
                            "Uses 行きます instead of 帰ります for your own home.",
                            "wrong",
                            feedback="To return to your own home, use 帰ります (not 行きます).",
                        ),
                    ],
                ),
                "t10_cafe": chat_turn(
                    [
                        chat_msg("カフェですか！誰に会いますか。", "The cafe! Who are you meeting there?"),
                    ],
                    prompt="Say who you meet at the cafe:",
                    options=[
                        chat_opt(
                            "o1",
                            "友達のユキさんに会います。",
                            "I'm meeting my friend Yuki.",
                            "correct",
                            "t11",
                            feedback="Spot-on に with 会います.",
                        ),
                        chat_opt(
                            "o2",
                            "誰にも会いません。一人でコーヒーを飲みます。",
                            "I'm not meeting anyone. I'll drink coffee alone.",
                            "correct",
                            "t11",
                            feedback="Great pairing of 誰にも会いません + 一人で.",
                        ),
                        chat_opt(
                            "o3",
                            "友達のユキさんを会います。",
                            "Uses を instead of に with 会います.",
                            "wrong",
                            feedback="会います requires に: ユキさんに会います.",
                        ),
                    ],
                ),
                "t10_home": chat_turn(
                    [
                        chat_msg("家へ帰りますね！家族は家にいますか。", "Going straight home! Is your family at home?"),
                    ],
                    prompt="Answer whether your family is at home:",
                    options=[
                        chat_opt(
                            "o1",
                            "はい、父と母が家にいます。",
                            "Yes, my father and mother are at home.",
                            "correct",
                            "t11",
                            feedback="Clean family terms + に + animate います.",
                        ),
                        chat_opt(
                            "o2",
                            "いいえ、姉は会社へ行きます。家にはいません。",
                            "No, my older sister goes to the office. She isn't at home.",
                            "correct",
                            "t11",
                            feedback="Natural contrast with へ + 行きます and にはいません.",
                        ),
                        chat_opt(
                            "o3",
                            "はい、父と母が家にあります。",
                            "Uses あります for people.",
                            "wrong",
                            feedback="People are animate — use います, never あります.",
                        ),
                    ],
                ),
                "t11": chat_turn(
                    [
                        chat_msg("なるほど！じゃあ、私も電車で大学へ行きます。ありがとうございます！", "I see! Well then, I'll go to university by train too. Thanks!"),
                    ],
                    prompt="Close the commute chat warmly:",
                    options=[
                        chat_opt(
                            "o1",
                            "はい、大学で会います！",
                            "Yes, I'll see you at university!",
                            "correct",
                            "end_a",
                            branch_label="See you on campus",
                            feedback="Clean action location で + 会います.",
                        ),
                        chat_opt(
                            "o2",
                            "どういたしまして！また駅で話します！",
                            "You're welcome! We'll talk at the station again!",
                            "correct",
                            "end_b",
                            branch_label="See you at station",
                            feedback="Natural, warm wrap-up.",
                        ),
                        chat_opt(
                            "o3",
                            "はい、大学に歩いてで帰ります。",
                            "Adds で after 歩いて and mixes verb.",
                            "wrong",
                            feedback="Drop で after 歩いて and match the context cleanly.",
                        ),
                    ],
                ),
                "end_a": chat_turn(
                    [
                        chat_msg("はい！教室の前で会います！", "Yes! Let's meet in front of the classroom!"),
                    ],
                    is_end=True,
                    end_summary="You mapped out a full morning commute using へ/に, transit で, 歩いて (no で), 一人で, and から〜まで.",
                ),
                "end_b": chat_turn(
                    [
                        chat_msg("はい！またね！", "Yes! See you!"),
                    ],
                    is_end=True,
                    end_summary="Great commute chat covering vehicles, durations with かかります, and meeting people with に会います.",
                ),
            },
        ),
        # ------------------------------------------------------------------
        # CHAT-N5-25-02: Getting from the Hotel to the Airport
        # ------------------------------------------------------------------
        _chat(
            "CHAT-N5-25-02",
            "Getting from the Hotel to the Airport",
            "Traveler John texts you from his hotel asking how to reach the airport and how long each route takes.",
            "John",
            "J",
            "Traveler",
            {
                "t1": chat_turn(
                    [
                        chat_msg("すみません！今、ホテルにいます。", "Excuse me! I'm at the hotel right now."),
                        chat_msg("ホテルから空港まで、何で行きますか。", "How should I go from the hotel to the airport?"),
                    ],
                    prompt="Suggest the best transport from the hotel to the airport:",
                    options=[
                        chat_opt(
                            "o1",
                            "電車かバスで空港へ行きます。",
                            "Go to the airport by train or bus.",
                            "correct",
                            "t2_pub",
                            branch_label="Train / bus",
                            feedback="Clear か choice + vehicle で + へ + 行きます.",
                        ),
                        chat_opt(
                            "o2",
                            "タクシーで空港へ行きます。",
                            "Go to the airport by taxi.",
                            "correct",
                            "t2_taxi",
                            branch_label="Taxi",
                            feedback="Direct vehicle で + destination へ.",
                        ),
                        chat_opt(
                            "o3",
                            "電車を空港へ行きます。",
                            "Uses を instead of で.",
                            "wrong",
                            feedback="Mark the means of transport with で (電車で), not を.",
                        ),
                    ],
                ),
                "t2_pub": chat_turn(
                    [
                        chat_msg("電車かバスですね！駅はホテルの近くにありますか。", "Train or bus! Is the station near the hotel?"),
                    ],
                    prompt="Confirm how far the station is from the hotel:",
                    options=[
                        chat_opt(
                            "o1",
                            "はい、ホテルの近くにあります。歩いて五分です。",
                            "Yes, it's near the hotel. It's 5 minutes on foot.",
                            "correct",
                            "t3",
                            feedback="Accurate の近く + 歩いて (no で).",
                        ),
                        chat_opt(
                            "o2",
                            "はい、ホテルから駅まで歩いて十分かかります。",
                            "Yes, it takes 10 minutes on foot from the hotel to the station.",
                            "correct",
                            "t3",
                            feedback="Clean から〜まで + 歩いて + かかります.",
                        ),
                        chat_opt(
                            "o3",
                            "はい、ホテルから駅まで歩いてで五分かかります。",
                            "Adds で after 歩いて.",
                            "wrong",
                            feedback="Never put で after 歩いて!",
                        ),
                    ],
                ),
                "t2_taxi": chat_turn(
                    [
                        chat_msg("タクシーですか！ホテルの前にタクシーはありますか。", "A taxi! Are there taxis in front of the hotel?"),
                    ],
                    prompt="Confirm where taxis wait outside the hotel:",
                    options=[
                        chat_opt(
                            "o1",
                            "はい、ホテルの外にあります。",
                            "Yes, there are taxis outside the hotel.",
                            "correct",
                            "t3",
                            feedback="Inanimate existence with の外に + あります.",
                        ),
                        chat_opt(
                            "o2",
                            "はい、ホテルの前と駅の前にあります。",
                            "Yes, they are in front of the hotel and in front of the station.",
                            "correct",
                            "t3",
                            feedback="Clean と pairing + に + あります.",
                        ),
                        chat_opt(
                            "o3",
                            "はい、ホテルの前であります。",
                            "Uses で instead of に with あります.",
                            "wrong",
                            feedback="Use に (not で) with あります.",
                        ),
                    ],
                ),
                "t3": chat_turn(
                    [
                        chat_msg("ありがとうございます！どのくらいかかりますか。", "Thank you! How long does it take?"),
                    ],
                    prompt="Tell John the total travel time to the airport:",
                    options=[
                        chat_opt(
                            "o1",
                            "ホテルから空港まで一時間かかります。",
                            "It takes 1 hour from the hotel to the airport.",
                            "correct",
                            "t4",
                            feedback="Full から〜まで + duration + かかります.",
                        ),
                        chat_opt(
                            "o2",
                            "五十分かかります。二時間はかかりません。",
                            "It takes 50 minutes. It doesn't take 2 hours.",
                            "correct",
                            "t4",
                            feedback="Clear affirmative and negative durations with かかります.",
                        ),
                        chat_opt(
                            "o3",
                            "一時間にホテルから空港まで行きます。",
                            "Confuses duration with clock time に.",
                            "wrong",
                            feedback="Use かかります for travel duration: ホテルから空港まで一時間かかります.",
                        ),
                    ],
                ),
                "t4": chat_turn(
                    [
                        chat_msg("なるほど。空港まで一人で行きますか。あ、私は兄と行きます。", "I see. Are you going alone? Oh, I'm going with my older brother."),
                    ],
                    prompt="Respond about John's brother meeting him:",
                    options=[
                        chat_opt(
                            "o1",
                            "お兄さんもホテルに来ますか。",
                            "Will your brother come to the hotel too?",
                            "correct",
                            "t5",
                            feedback="Uses 来ます correctly for coming toward the hotel.",
                        ),
                        chat_opt(
                            "o2",
                            "いいですね！お兄さんは今、どこにいますか。",
                            "Nice! Where is your older brother now?",
                            "correct",
                            "t5",
                            feedback="Clean animate います question.",
                        ),
                        chat_opt(
                            "o3",
                            "お兄さんは今、どこにありますか。",
                            "Uses あります for a person.",
                            "wrong",
                            feedback="Use います (not あります) for people!",
                        ),
                    ],
                ),
                "t5": chat_turn(
                    [
                        chat_msg("兄は今、東京駅にいます。空港で兄に会います。", "My brother is at Tokyo Station now. I'll meet him at the airport."),
                        chat_msg("東京駅から空港まで、何で来ますか。", "How will he come from Tokyo Station to the airport?"),
                    ],
                    prompt="Suggest how his brother can get from Tokyo Station to the airport:",
                    options=[
                        chat_opt(
                            "o1",
                            "東京駅から電車で空港へ行きます。",
                            "He goes from Tokyo Station to the airport by train.",
                            "correct",
                            "t6_train",
                            branch_label="Train",
                            feedback="Origin から + vehicle で + destination へ.",
                        ),
                        chat_opt(
                            "o2",
                            "東京駅からバスで空港へ行きます。",
                            "He goes from Tokyo Station to the airport by bus.",
                            "correct",
                            "t6_bus",
                            branch_label="Bus",
                            feedback="Origin から + bus で + destination へ.",
                        ),
                        chat_opt(
                            "o3",
                            "東京駅から電車を空港まで行きます。",
                            "Uses を instead of で for train.",
                            "wrong",
                            feedback="Use で (電車で), not を, for the vehicle.",
                        ),
                    ],
                ),
                "t6_train": chat_turn(
                    [
                        chat_msg("電車はいいですね！歩いては行きませんね。", "Train is nice! He won't walk, of course."),
                        chat_msg("東京駅から空港まで、三十分ですか。", "From Tokyo Station to the airport, is it 30 minutes?"),
                    ],
                    prompt="Answer the duration check clearly:",
                    options=[
                        chat_opt(
                            "o1",
                            "はい、三十分くらいかかります。",
                            "Yes, it takes about 30 minutes.",
                            "correct",
                            "t7",
                            feedback="Natural duration + くらい + かかります.",
                        ),
                        chat_opt(
                            "o2",
                            "いいえ、三十分じゃありません。一時間かかります。",
                            "No, not 30 minutes. It takes an hour.",
                            "correct",
                            "t7",
                            feedback="Clear correction with じゃありません + かかります.",
                        ),
                        chat_opt(
                            "o3",
                            "はい、三十分でかかります。",
                            "Extraneous で after duration.",
                            "wrong",
                            feedback="Durations before かかります take no particle: 三十分かかります.",
                        ),
                    ],
                ),
                "t6_bus": chat_turn(
                    [
                        chat_msg("バスですか！バスはどこにありますか。", "A bus! Where is the bus stop/bus?"),
                    ],
                    prompt="Point out where the bus is at the station:",
                    options=[
                        chat_opt(
                            "o1",
                            "東京駅の外にあります。ホテルの前にもあります。",
                            "It's outside Tokyo Station. There's one in front of the hotel too.",
                            "correct",
                            "t7",
                            feedback="Uses の外に and の前に with あります.",
                        ),
                        chat_opt(
                            "o2",
                            "駅の右にあります。コンビニの隣です。",
                            "It's to the right of the station. Next to the convenience store.",
                            "correct",
                            "t7",
                            feedback="Clear right/next-to directions.",
                        ),
                        chat_opt(
                            "o3",
                            "駅の右にいます。",
                            "Uses います for a bus.",
                            "wrong",
                            feedback="バス (bus) is inanimate — use あります, not います.",
                        ),
                    ],
                ),
                "t7": chat_turn(
                    [
                        chat_msg("なるほど！空港で何を買いますか。", "I see! What will I buy at the airport?"),
                        chat_msg("空港にコンビニはありますか。", "Is there a convenience store at the airport?"),
                    ],
                    prompt="Confirm shops and cafes inside the airport:",
                    options=[
                        chat_opt(
                            "o1",
                            "はい、空港の中にコンビニとカフェがあります。",
                            "Yes, there's a convenience store and a cafe inside the airport.",
                            "correct",
                            "t8",
                            feedback="Clean の中に + と + あります.",
                        ),
                        chat_opt(
                            "o2",
                            "はい、レストランもあります。そこでご飯を食べます。",
                            "Yes, there's a restaurant too. You can eat a meal there.",
                            "correct",
                            "t8",
                            feedback="Great contrast of に/も あります vs action location で.",
                        ),
                        chat_opt(
                            "o3",
                            "はい、空港の中でコンビニがあります。",
                            "Uses で instead of に with あります.",
                            "wrong",
                            feedback="Existence あります always uses に, never で.",
                        ),
                    ],
                ),
                "t8": chat_turn(
                    [
                        chat_msg("ああ、いいですね！空港のカフェでコーヒーを飲みます。", "Oh, nice! I'll drink coffee at the airport cafe."),
                        chat_msg("それから、飛行機でどこへ行きますか。あ、私はアメリカへ帰ります。", "I'm going back to America by plane."),
                    ],
                    prompt="Wish John a good trip home and ask about his family:",
                    options=[
                        chat_opt(
                            "o1",
                            "アメリカへ帰りますか！ご家族はアメリカにいますか。",
                            "Going back to America! Is your family in America?",
                            "correct",
                            "t9",
                            feedback="Uses 帰ります for home country + animate います.",
                        ),
                        chat_opt(
                            "o2",
                            "飛行機で帰りますね！お父さんとお母さんに会いますか。",
                            "Going back by plane! Will you meet your father and mother?",
                            "correct",
                            "t9",
                            feedback="Natural vehicle で + に + 会います.",
                        ),
                        chat_opt(
                            "o3",
                            "飛行機にアメリカへ行きますね。",
                            "Uses に instead of で on airplane.",
                            "wrong",
                            feedback="Mark vehicles with で: 飛行機でアメリカへ帰ります.",
                        ),
                    ],
                ),
                "t9": chat_turn(
                    [
                        chat_msg("はい！父と母と姉が空港に来ます。", "Yes! My father, mother, and older sister will come to the airport."),
                        chat_msg("今、ホテルから駅へ行きますか。コンビニへ行きますか。", "Should I go to the station or the convenience store first?"),
                    ],
                    prompt="Give John a final route tip:",
                    options=[
                        chat_opt(
                            "o1",
                            "ホテルの隣のコンビニでパンを買います。それから駅へ行きます。",
                            "Buy bread at the convenience store next to the hotel. Then go to the station.",
                            "correct",
                            "t10_shop",
                            branch_label="Store first",
                            feedback="Action location で for buying + へ for motion.",
                        ),
                        chat_opt(
                            "o2",
                            "歩いて駅へ行きます。空港で昼ご飯を食べます。",
                            "Walk to the station. Eat lunch at the airport.",
                            "correct",
                            "t10_direct",
                            branch_label="Straight to station",
                            feedback="歩いて (no で) + へ + action location で.",
                        ),
                        chat_opt(
                            "o3",
                            "歩いてで駅へ帰ります。",
                            "Adds で after 歩いて and misuses 帰ります.",
                            "wrong",
                            feedback="Drop で after 歩いて and use 行きます for heading to the station.",
                        ),
                    ],
                ),
                "t10_shop": chat_turn(
                    [
                        chat_msg("いいですね！コンビニで水とパンを買います。", "Nice! I'll buy water and bread at the convenience store."),
                        chat_msg("空港まで、あとどのくらいかかりますか。", "After that, how long does it take to the airport?"),
                    ],
                    prompt="Reconfirm the time from the station to the airport:",
                    options=[
                        chat_opt(
                            "o1",
                            "駅から空港まで電車で五十分かかります。",
                            "It takes 50 minutes by train from the station to the airport.",
                            "correct",
                            "t11",
                            feedback="Full から〜まで + vehicle で + かかります.",
                        ),
                        chat_opt(
                            "o2",
                            "電車で三十分くらいです。",
                            "It's about 30 minutes by train.",
                            "correct",
                            "t11",
                            feedback="Concise and clear estimate.",
                        ),
                        chat_opt(
                            "o3",
                            "駅まで空港から電車で行きます。",
                            "Swapped origin and destination.",
                            "wrong",
                            feedback="From the station TO the airport is 駅から空港まで.",
                        ),
                    ],
                ),
                "t10_direct": chat_turn(
                    [
                        chat_msg("なるほど、ホテルの鍵をおきます。それから駅へ行きます！", "I see, I'll leave my hotel key and head to the station!"),
                        chat_msg("空港では、兄に会います！", "At the airport, I'll meet my brother!"),
                    ],
                    prompt="Confirm John's particle fix warmly:",
                    options=[
                        chat_opt(
                            "o1",
                            "はい、空港でお兄さんに会います！",
                            "Yes, you'll meet your brother at the airport!",
                            "correct",
                            "t11",
                            feedback="Reinforces action site で + に会います.",
                        ),
                        chat_opt(
                            "o2",
                            "そうですね！いい、ありがとうございます！",
                            "Yes! Have a good trip!",
                            "wrong",
                            feedback="Keep the reply natural and within learned grammar: はい、お兄さんに会いますね！",
                        ),
                        chat_opt(
                            "o3",
                            "はい、空港にお兄さんを会います。",
                            "Wrong particles for both location and 会います.",
                            "wrong",
                            feedback="Use で for location (空港で) and に for the person (お兄さんに会います).",
                        ),
                    ],
                ),
                "t11": chat_turn(
                    [
                        chat_msg("本当にありがとうございます！じゃあ、空港へ行きます！", "Thank you so much! Well then, I'm heading to the airport!"),
                    ],
                    prompt="Say goodbye to John:",
                    options=[
                        chat_opt(
                            "o1",
                            "どういたしまして！アメリカへ、また日本へ来ますね！",
                            "You're welcome! Have a safe trip back to America!",
                            "correct",
                            "end_a",
                            branch_label="Safe trip",
                            feedback="Warm polite send-off.",
                        ),
                        chat_opt(
                            "o2",
                            "こちらこそ！また日本へ来ますね！",
                            "Thank you too! Come to Japan again!",
                            "correct",
                            "end_b",
                            branch_label="Come again",
                            feedback="Uses 来ます naturally for coming back to Japan.",
                        ),
                        chat_opt(
                            "o3",
                            "アメリカへ帰りません。",
                            "Contradicts John's flight home.",
                            "wrong",
                            feedback="Give John a warm send-off instead!",
                        ),
                    ],
                ),
                "end_a": chat_turn(
                    [
                        chat_msg("はい！ありがとうございます！", "Yes! Thank you!"),
                    ],
                    is_end=True,
                    end_summary="You guided John from the hotel to the airport using transit で, 歩いて, から〜まで, and かかります.",
                ),
                "end_b": chat_turn(
                    [
                        chat_msg("はい！また日本に来ます！", "Yes! I'll come to Japan again!"),
                    ],
                    is_end=True,
                    end_summary="Natural send-off contrasting 行きます, 来ます, 帰ります, and に会います.",
                ),
            },
        ),
        # ------------------------------------------------------------------
        # CHAT-N5-25-03: Meeting a Friend or Family Member at the Station
        # ------------------------------------------------------------------
        _chat(
            "CHAT-N5-25-03",
            "Meeting a Friend or Family Member at the Station",
            "Your friend Yuki messages you to coordinate meeting up with someone at the station and grabbing coffee.",
            "Yuki",
            "Y",
            "Friend",
            {
                "t1": chat_turn(
                    [
                        chat_msg("こんにちは！今、駅へ行きますか。", "Hello! Are you heading to the station now?"),
                        chat_msg("駅で誰に会いますか。", "Who are you meeting at the station?"),
                    ],
                    prompt="Tell Yuki who you are meeting at the station:",
                    options=[
                        chat_opt(
                            "o1",
                            "はい、駅で姉に会います。",
                            "Yes, I'm meeting my older sister at the station.",
                            "correct",
                            "t2_sis",
                            branch_label="Older sister",
                            feedback="Action site で + person に + 会います.",
                        ),
                        chat_opt(
                            "o2",
                            "はい、友達のトムさんに会います。",
                            "Yes, I'm meeting my friend Tom.",
                            "correct",
                            "t2_tom",
                            branch_label="Friend Tom",
                            feedback="Possessive の + person に + 会います.",
                        ),
                        chat_opt(
                            "o3",
                            "はい、駅で姉を会います。",
                            "Uses を instead of に with 会います.",
                            "wrong",
                            feedback="会います ALWAYS marks the person with に, never を.",
                        ),
                    ],
                ),
                "t2_sis": chat_turn(
                    [
                        chat_msg("お姉さんですか！お姉さんはどこから来ますか。", "Your older sister! Where is she coming from?"),
                    ],
                    prompt="Tell Yuki where your sister is coming from:",
                    options=[
                        chat_opt(
                            "o1",
                            "会社から電車で来ます。",
                            "She's coming from her office by train.",
                            "correct",
                            "t3",
                            feedback="Origin から + vehicle で + 来ます.",
                        ),
                        chat_opt(
                            "o2",
                            "家からバスで来ます。",
                            "She's coming from home by bus.",
                            "correct",
                            "t3",
                            feedback="Clear origin + means of transport + 来ます.",
                        ),
                        chat_opt(
                            "o3",
                            "会社まで電車で来ます。",
                            "Uses まで instead of から for origin.",
                            "wrong",
                            feedback="Use から (not まで) for the starting point: 会社から来ます.",
                        ),
                    ],
                ),
                "t2_tom": chat_turn(
                    [
                        chat_msg("トムさんですか！トムさんはどこから来ますか。", "Tom! Where is Tom coming from?"),
                    ],
                    prompt="Tell Yuki where Tom is coming from:",
                    options=[
                        chat_opt(
                            "o1",
                            "大学から地下鉄で来ます。",
                            "He's coming from the university by subway.",
                            "correct",
                            "t3",
                            feedback="Origin から + subway で + 来ます.",
                        ),
                        chat_opt(
                            "o2",
                            "ホテルから歩いて来ます。",
                            "He's coming from the hotel on foot.",
                            "correct",
                            "t3",
                            feedback="Origin から + 歩いて (no で) + 来ます.",
                        ),
                        chat_opt(
                            "o3",
                            "ホテルから歩いてで来ます。",
                            "Adds で after 歩いて.",
                            "wrong",
                            feedback="Never add で after 歩いて!",
                        ),
                    ],
                ),
                "t3": chat_turn(
                    [
                        chat_msg("なるほど。ここまでどのくらいかかりますか。", "I see. How long does it take to get here?"),
                    ],
                    prompt="Estimate how long their trip takes:",
                    options=[
                        chat_opt(
                            "o1",
                            "二十分かかります。",
                            "It takes 20 minutes.",
                            "correct",
                            "t4",
                            feedback="Clean duration + かかります.",
                        ),
                        chat_opt(
                            "o2",
                            "十五分かかります。三十分はかかりません。",
                            "It takes 15 minutes. It doesn't take 30 minutes.",
                            "correct",
                            "t4",
                            feedback="Nice affirmative/negative contrast with かかります.",
                        ),
                        chat_opt(
                            "o3",
                            "二十分で行きます。",
                            "Uses 行きます instead of かかります.",
                            "wrong",
                            feedback="To state travel duration, use かかります without で: 二十分かかります。",
                        ),
                    ],
                ),
                "t4": chat_turn(
                    [
                        chat_msg("ユキも駅へ行きます！どこで会いますか。", "Yuki will go to the station too! Where should we meet?"),
                    ],
                    prompt="Suggest a meeting spot around the station:",
                    options=[
                        chat_opt(
                            "o1",
                            "駅の前のカフェで会います。",
                            "Let's meet at the cafe in front of the station.",
                            "correct",
                            "t5",
                            feedback="Clean spatial の前 + action location で + 会います.",
                        ),
                        chat_opt(
                            "o2",
                            "コンビニと銀行の間で会います。",
                            "Let's meet between the convenience store and the bank.",
                            "correct",
                            "t5",
                            feedback="Exact [A] と [B] の間で + 会います.",
                        ),
                        chat_opt(
                            "o3",
                            "駅の前のカフェに会います。",
                            "Uses に for the meeting place.",
                            "wrong",
                            feedback="With 会います, mark the PLACE with で and the PERSON with に.",
                        ),
                    ],
                ),
                "t5": chat_turn(
                    [
                        chat_msg("いいですね！ユキは何で駅へ行きますか。あ、自転車で来ます。", "Nice! I'll come by bicycle."),
                        chat_msg("自転車は、駅の近くにどこにありますか。", "Where is there space for bicycles near the station?"),
                    ],
                    prompt="Tell Yuki where to go or suggest walking instead:",
                    options=[
                        chat_opt(
                            "o1",
                            "公園の隣にあります。",
                            "There is a spot next to the park.",
                            "correct",
                            "t6_park",
                            branch_label="Near park",
                            feedback="Clear の隣に + あります.",
                        ),
                        chat_opt(
                            "o2",
                            "自転車で来ません。歩いて来ます。",
                            "Don't come by bike. Walk instead.",
                            "correct",
                            "t6_walk",
                            branch_label="Suggest walking",
                            feedback="Natural contrast: 自転車で vs 歩いて (no で).",
                        ),
                        chat_opt(
                            "o3",
                            "公園の隣にいます。",
                            "Uses います for bicycle space.",
                            "wrong",
                            feedback="Use あります (not います) for inanimate objects and spaces.",
                        ),
                    ],
                ),
                "t6_park": chat_turn(
                    [
                        chat_msg("公園の隣ですね！ありがとうございます。", "Next to the park! Thank you."),
                        chat_msg("駅で、一人でコーヒーを飲みますか。", "Will you drink coffee alone at the station?"),
                    ],
                    prompt="Answer whether you'll be alone or with Yuki:",
                    options=[
                        chat_opt(
                            "o1",
                            "いいえ、ユキさんに飲みます。",
                            "Uses に instead of と for accompaniment.",
                            "wrong",
                            feedback="Say it simply and naturally: いいえ、ユキさんと飲みます。",
                        ),
                        chat_opt(
                            "o2",
                            "はい、カフェで本を読みます。コーヒーも飲みます。",
                            "Yes, I'll read a book at the cafe. I'll drink coffee too.",
                            "correct",
                            "t7",
                            feedback="Clean action で + を + 読みます/飲みます.",
                        ),
                        chat_opt(
                            "o3",
                            "いいえ、ユキさんと飲みます。",
                            "No, I'll drink it with Yuki.",
                            "correct",
                            "t7",
                            feedback="Exact accompaniment と before 飲みます.",
                        ),
                    ],
                ),
                "t6_walk": chat_turn(
                    [
                        chat_msg("そうですね！家から駅まで歩いて十分です。", "True! It's 10 minutes walking from my home to the station."),
                        chat_msg("ユキは一人で駅へ行きます。", "I'll walk to the station alone."),
                    ],
                    prompt="Check if Yuki will bring anything or meet at the cafe:",
                    options=[
                        chat_opt(
                            "o1",
                            "いいですね！カフェの右の机にいます。",
                            "Nice! I'll be at the table on the right side of the cafe.",
                            "correct",
                            "t7",
                            feedback="Animate existence います with に.",
                        ),
                        chat_opt(
                            "o2",
                            "はい、駅の前のカフェで本を読みます。",
                            "Yes, I'll be reading a book at the cafe in front of the station.",
                            "correct",
                            "t7",
                            feedback="Action location で + direct object を.",
                        ),
                        chat_opt(
                            "o3",
                            "はい、一人ででカフェへ行きます。",
                            "Double で after 一人で.",
                            "wrong",
                            feedback="Do not repeat で after 一人で.",
                        ),
                    ],
                ),
                "t7": chat_turn(
                    [
                        chat_msg("カフェで何を食べますか。", "What will we eat at the cafe?"),
                    ],
                    prompt="Suggest food and drinks at the cafe:",
                    options=[
                        chat_opt(
                            "o1",
                            "サンドイッチとケーキを食べます。お茶も飲みます。",
                            "We'll eat sandwiches and cake. We'll drink tea too.",
                            "correct",
                            "t8",
                            feedback="Clean と + を + も.",
                        ),
                        chat_opt(
                            "o2",
                            "パンとサラダを食べます。",
                            "We'll eat bread and salad.",
                            "correct",
                            "t8",
                            feedback="Simple, accurate direct object を.",
                        ),
                        chat_opt(
                            "o3",
                            "サンドイッチに食べます。",
                            "Uses に instead of を.",
                            "wrong",
                            feedback="Direct objects take を: サンドイッチを食べます.",
                        ),
                    ],
                ),
                "t8": chat_turn(
                    [
                        chat_msg("あ、家族も駅に来ますか。", "Oh, is your family coming to the station too?"),
                    ],
                    prompt="Clarify who in your family is or isn't coming:",
                    options=[
                        chat_opt(
                            "o1",
                            "いいえ、父と母は家にいます。兄は会社です。",
                            "No, my father and mother are at home. My brother is at the office.",
                            "correct",
                            "t9",
                            feedback="Accurate family terms + animate います.",
                        ),
                        chat_opt(
                            "o2",
                            "はい、姉が来ます。父と母は来ません。",
                            "Yes, my older sister is coming. My father and mother aren't coming.",
                            "correct",
                            "t9",
                            feedback="Clear affirmative/negative contrast with 来ます/来ません.",
                        ),
                        chat_opt(
                            "o3",
                            "いいえ、父と母は家にあります。",
                            "Uses あります for parents.",
                            "wrong",
                            feedback="People are animate — use います, never あります.",
                        ),
                    ],
                ),
                "t9": chat_turn(
                    [
                        chat_msg("なるほど。カフェの後、どこへ行きますか。", "I see. After the cafe, where will we go?"),
                    ],
                    prompt="Suggest where to go next:",
                    options=[
                        chat_opt(
                            "o1",
                            "公園へ行きます。公園を話します。",
                            "Uses wrong particle for location before 話します.",
                            "wrong",
                            feedback="Keep it clean: 公園へ行きます。公園で話します。",
                        ),
                        chat_opt(
                            "o2",
                            "公園へ行きます。それから家へ帰ります。",
                            "We'll go to the park. Then I'll go back home.",
                            "correct",
                            "t10_park",
                            branch_label="Park",
                            feedback="Clear motion vector へ with 行きます and 帰ります.",
                        ),
                        chat_opt(
                            "o3",
                            "駅の近くのレストランへ行きます。",
                            "We'll go to the restaurant near the station.",
                            "correct",
                            "t10_rest",
                            branch_label="Restaurant",
                            feedback="Clean の近く + へ + 行きます.",
                        ),
                    ],
                ),
                "t10_park": chat_turn(
                    [
                        chat_msg("公園ですか！駅から公園までどのくらいかかりますか。", "The park! How long does it take from the station to the park?"),
                    ],
                    prompt="Give the walking time to the park:",
                    options=[
                        chat_opt(
                            "o1",
                            "歩いて十分かかります。",
                            "It takes 10 minutes on foot.",
                            "correct",
                            "t11",
                            feedback="歩いて (no で) + かかります.",
                        ),
                        chat_opt(
                            "o2",
                            "駅から公園まで歩いて五分です。",
                            "It's 5 minutes on foot from the station to the park.",
                            "correct",
                            "t11",
                            feedback="Clean から〜まで + 歩いて.",
                        ),
                        chat_opt(
                            "o3",
                            "歩いてで十分かかります。",
                            "Adds で after 歩いて.",
                            "wrong",
                            feedback="歩いて takes NO で!",
                        ),
                    ],
                ),
                "t10_rest": chat_turn(
                    [
                        chat_msg("レストランですね！ユキはカレーを食べます。", "A restaurant! I'll eat curry."),
                        chat_msg("その後、家へ電車で帰りますか。", "After that, will you go back home by train?"),
                    ],
                    prompt="Confirm how you'll return home:",
                    options=[
                        chat_opt(
                            "o1",
                            "はい、電車で家へ帰ります。",
                            "Yes, I'll go back home by train.",
                            "correct",
                            "t11",
                            feedback="Vehicle で + home へ + 帰ります.",
                        ),
                        chat_opt(
                            "o2",
                            "いいえ、歩いて帰ります。家は近くです。",
                            "No, I'll walk home. My home is nearby.",
                            "correct",
                            "t11",
                            feedback="歩いて (no で) + 帰ります.",
                        ),
                        chat_opt(
                            "o3",
                            "はい、電車で家へ行きます。",
                            "Uses 行きます instead of 帰ります for your own home.",
                            "wrong",
                            feedback="Use 帰ります when returning to your own home.",
                        ),
                    ],
                ),
                "t11": chat_turn(
                    [
                        chat_msg("じゃあ、駅の前のカフェで会います！", "Okay, let's meet at the cafe in front of the station!"),
                    ],
                    prompt="Confirm the meetup and wrap up:",
                    options=[
                        chat_opt(
                            "o1",
                            "はい！カフェで会います。ありがとうございます！",
                            "Yes! We'll meet at the cafe. Thank you!",
                            "correct",
                            "end_a",
                            branch_label="Confirm cafe",
                            feedback="Clean action site で + 会います.",
                        ),
                        chat_opt(
                            "o2",
                            "はい！カフェでユキさんに会います！",
                            "Yes! I'll meet you at the cafe, Yuki!",
                            "correct",
                            "end_b",
                            branch_label="Confirm Yuki",
                            feedback="Uses both カフェで (place) and ユキさんに (person) + 会います.",
                        ),
                        chat_opt(
                            "o3",
                            "いいえ、カフェでユキさんを会います。",
                            "Uses を instead of に with 会います.",
                            "wrong",
                            feedback="会います requires に: ユキさんに会います.",
                        ),
                    ],
                ),
                "end_a": chat_turn(
                    [
                        chat_msg("はい！またね！", "Yes! See you!"),
                    ],
                    is_end=True,
                    end_summary="You coordinated a station meetup using に会います, origin から, vehicles で, and 歩いて.",
                ),
                "end_b": chat_turn(
                    [
                        chat_msg("はい！カフェにいます！", "Yes! I'll be at the cafe!"),
                    ],
                    is_end=True,
                    end_summary="Great meetup chat combining spatial coordinates, transit modes, and に会います.",
                ),
            },
        ),
        # ------------------------------------------------------------------
        # CHAT-N5-25-04: Heading Home After Class
        # ------------------------------------------------------------------
        _chat(
            "CHAT-N5-25-04",
            "Heading Home After Class",
            "Study partner Maria texts you right after class to talk about your trip home: alone vs with friends, stops, and legs.",
            "Maria",
            "M",
            "Study partner",
            {
                "t1": chat_turn(
                    [
                        chat_msg("こんにちは！もう家へ帰りますか。", "Hello! Are you heading back home from university now?"),
                    ],
                    prompt="Tell Maria whether you're going home alone or with friends:",
                    options=[
                        chat_opt(
                            "o1",
                            "はい、一人で家へ帰ります。",
                            "Yes, I'm going home alone.",
                            "correct",
                            "t2_alone",
                            branch_label="Alone",
                            feedback="一人で + home へ + 帰ります.",
                        ),
                        chat_opt(
                            "o2",
                            "はい、友達と駅まで帰ります。",
                            "Yes, I'm heading back to the station with a friend.",
                            "correct",
                            "t2_friend",
                            branch_label="With friend",
                            feedback="Accompaniment と + terminus まで + 帰ります.",
                        ),
                        chat_opt(
                            "o3",
                            "はい、一人と家へ行きます。",
                            "Uses と after 一人 and 行きます instead of 帰ります.",
                            "wrong",
                            feedback="Say 一人で (not 一人と) and 帰ります for returning home.",
                        ),
                    ],
                ),
                "t2_alone": chat_turn(
                    [
                        chat_msg("一人ですか！大学から駅まで何で行きますか。", "Alone! How do you go from the university to the station?"),
                    ],
                    prompt="Explain the first leg of your trip home:",
                    options=[
                        chat_opt(
                            "o1",
                            "大学から駅まで歩いて行きます。",
                            "I walk from the university to the station.",
                            "correct",
                            "t3",
                            feedback="Origin から + terminus まで + 歩いて (no で).",
                        ),
                        chat_opt(
                            "o2",
                            "大学から駅までバスで行きます。",
                            "I take the bus from the university to the station.",
                            "correct",
                            "t3",
                            feedback="Clear multi-leg start with から〜まで + バスで.",
                        ),
                        chat_opt(
                            "o3",
                            "大学まで駅から歩いて行きます。",
                            "Swapped から and まで.",
                            "wrong",
                            feedback="Start at 大学から and end at 駅まで.",
                        ),
                    ],
                ),
                "t2_friend": chat_turn(
                    [
                        chat_msg("お友達とですか！いいですね！誰と帰りますか。", "With a friend! Nice! Who are you going back with?"),
                    ],
                    prompt="Say which friend you are walking/commuting with:",
                    options=[
                        chat_opt(
                            "o1",
                            "ケンさんと帰ります。ケンさんの家も近くです。",
                            "I'm going back with Ken. Ken's home is nearby too.",
                            "correct",
                            "t3",
                            feedback="Accompaniment と + possessive の + も.",
                        ),
                        chat_opt(
                            "o2",
                            "リサさんと帰ります。駅まで歩いて行きます。",
                            "I'm going back with Lisa. We walk to the station.",
                            "correct",
                            "t3",
                            feedback="Clean と + まで + 歩いて (no で).",
                        ),
                        chat_opt(
                            "o3",
                            "ケンさんに帰ります。",
                            "Uses に instead of と for accompaniment.",
                            "wrong",
                            feedback="Use と (not に) for doing an action together: ケンさんと帰ります.",
                        ),
                    ],
                ),
                "t3": chat_turn(
                    [
                        chat_msg("なるほど。それから、駅から家まで何で行きますか。", "I see. Then how do you go from the station to your home?"),
                    ],
                    prompt="Explain the second leg of your commute home:",
                    options=[
                        chat_opt(
                            "o1",
                            "駅から家まで電車で行きます。",
                            "I go from the station to my home by train.",
                            "correct",
                            "t4",
                            feedback="Origin から + terminus まで + vehicle で.",
                        ),
                        chat_opt(
                            "o2",
                            "地下鉄で帰ります。十五分かかります。",
                            "I go back by subway. It takes 15 minutes.",
                            "correct",
                            "t4",
                            feedback="Clean vehicle で + 帰ります + かかります.",
                        ),
                        chat_opt(
                            "o3",
                            "電車に家まで帰ります。",
                            "Uses に instead of で on train.",
                            "wrong",
                            feedback="Vehicles take で: 電車で家まで帰ります.",
                        ),
                    ],
                ),
                "t4": chat_turn(
                    [
                        chat_msg("そうですか。大学から家まで、どのくらいかかりますか。", "I see. How long does it take from the university to your home?"),
                    ],
                    prompt="Answer with the total duration:",
                    options=[
                        chat_opt(
                            "o1",
                            "三十分かかります。",
                            "It takes 30 minutes.",
                            "correct",
                            "t5",
                            feedback="Natural duration + かかります.",
                        ),
                        chat_opt(
                            "o2",
                            "一時間かかります。二時間はかかりません。",
                            "It takes an hour. It doesn't take two hours.",
                            "correct",
                            "t5",
                            feedback="Clear contrast with かかります and かかりません.",
                        ),
                        chat_opt(
                            "o3",
                            "三十分で行きます。",
                            "Uses 行きます instead of かかります.",
                            "wrong",
                            feedback="To state travel duration, use かかります: 三十分かかります.",
                        ),
                    ],
                ),
                "t5": chat_turn(
                    [
                        chat_msg("駅の近くでコンビニへ行きますか。", "Do you stop at the convenience store near the station?"),
                    ],
                    prompt="Tell Maria whether you stop at a store on the way home:",
                    options=[
                        chat_opt(
                            "o1",
                            "はい、コンビニへ行きます。パンと水を買います。",
                            "Yes, I go to the convenience store. I buy bread and water.",
                            "correct",
                            "t6_stop",
                            branch_label="Stop at store",
                            feedback="Motion へ + object を + 買います.",
                        ),
                        chat_opt(
                            "o2",
                            "いいえ、どこへも行きません。家へ帰ります。",
                            "No, I don't go anywhere. I go straight home.",
                            "correct",
                            "t6_skip",
                            branch_label="Go straight home",
                            feedback="Spot-on どこへも行きません + 帰ります.",
                        ),
                        chat_opt(
                            "o3",
                            "いいえ、どこも行きます。",
                            "Pairs どこも with affirmative 行きます.",
                            "wrong",
                            feedback="どこへも pairs with NEGATIVE 行きません to mean 'nowhere'.",
                        ),
                    ],
                ),
                "t6_stop": chat_turn(
                    [
                        chat_msg("私もよくコンビニへ行きます！そこで何を買いますか。", "I go to the convenience store too! What else do you buy there?"),
                    ],
                    prompt="Name what else you pick up at the convenience store:",
                    options=[
                        chat_opt(
                            "o1",
                            "ミルクとバナナを買います。雑誌も買います。",
                            "I buy milk and bananas. I buy a magazine too.",
                            "correct",
                            "t7",
                            feedback="Clean と + を + も.",
                        ),
                        chat_opt(
                            "o2",
                            "サンドイッチとお茶を買います。",
                            "I buy a sandwich and tea.",
                            "correct",
                            "t7",
                            feedback="Direct object を + 買います.",
                        ),
                        chat_opt(
                            "o3",
                            "コンビニにバナナを買います。",
                            "Uses に instead of で for buying location.",
                            "wrong",
                            feedback="Mark the store where you buy with で: コンビニでバナナを買います.",
                        ),
                    ],
                ),
                "t6_skip": chat_turn(
                    [
                        chat_msg("そうですね！家にご飯がありますか。", "Right! Do you have food at home?"),
                    ],
                    prompt="Confirm what food is waiting at home:",
                    options=[
                        chat_opt(
                            "o1",
                            "はい、家にカレーとサラダがあります。",
                            "Yes, there's curry and salad at home.",
                            "correct",
                            "t7",
                            feedback="Static existence に + と + あります.",
                        ),
                        chat_opt(
                            "o2",
                            "はい、家でパンと魚があります。",
                            "Uses で instead of に with あります.",
                            "wrong",
                            feedback="Existence verbs (あります/います) always require に, not で: はい、家にパンと魚があります。",
                        ),
                        chat_opt(
                            "o3",
                            "はい、家でカレーがあります。",
                            "Uses で instead of に with あります.",
                            "wrong",
                            feedback="Existence あります always uses に, never で.",
                        ),
                    ],
                ),
                "t7": chat_turn(
                    [
                        chat_msg("なるほど。家に家族はいますか。", "I see. Is your family at home?"),
                    ],
                    prompt="Answer about who is at home:",
                    options=[
                        chat_opt(
                            "o1",
                            "はい、母と姉が家にいます。",
                            "Yes, my mother and older sister are at home.",
                            "correct",
                            "t8",
                            feedback="Clean family nouns + に + animate います.",
                        ),
                        chat_opt(
                            "o2",
                            "いいえ、誰もいません。猫がいます。",
                            "No, nobody is home. There's a cat.",
                            "correct",
                            "t8",
                            feedback="Sharp contrast with 誰もいません + 猫がいます.",
                        ),
                        chat_opt(
                            "o3",
                            "はい、母と姉が家にあります。",
                            "Uses あります for family members.",
                            "wrong",
                            feedback="People are animate — use います, never あります.",
                        ),
                    ],
                ),
                "t8": chat_turn(
                    [
                        chat_msg("そうですか！家で何をしますか。勉強しますか。", "I see! What do you do at home? Do you study?"),
                    ],
                    prompt="Tell Maria what you do after getting home:",
                    options=[
                        chat_opt(
                            "o1",
                            "はい、部屋で日本語を勉強します。テレビも見ます。",
                            "Yes, I study Japanese in my room. I watch TV too.",
                            "correct",
                            "t9",
                            feedback="Action location で + を + も.",
                        ),
                        chat_opt(
                            "o2",
                            "いいえ、勉強しません。ラジオを聞きます。",
                            "No, I don't study. I listen to the radio.",
                            "correct",
                            "t9",
                            feedback="Clean negative + alternative with を.",
                        ),
                        chat_opt(
                            "o3",
                            "はい、部屋に日本語を勉強します。",
                            "Uses に instead of で with 勉強します.",
                            "wrong",
                            feedback="勉強します is an action verb — use で for the room.",
                        ),
                    ],
                ),
                "t9": chat_turn(
                    [
                        chat_msg("いいですね！マリアは今、図書館へ行きます。", "Nice! I'm going to the library now."),
                        chat_msg("電車で行きますか。歩いて行きますか。", "Should I take the train or walk?"),
                    ],
                    prompt="Give Maria advice on getting to the library:",
                    options=[
                        chat_opt(
                            "o1",
                            "歩いて行きます。十分かかりません。",
                            "Walk there. It doesn't take 10 minutes.",
                            "correct",
                            "t10_walk",
                            branch_label="Suggest walking",
                            feedback="歩いて (no で) + negative かかりません.",
                        ),
                        chat_opt(
                            "o2",
                            "自転車かバスで行きます。バスは大学の前です。",
                            "Go by bicycle or bus. The bus is in front of the university.",
                            "correct",
                            "t10_bus",
                            branch_label="Bike / bus",
                            feedback="か links transport modes before で.",
                        ),
                        chat_opt(
                            "o3",
                            "歩いてで行きます。",
                            "Adds で after 歩いて.",
                            "wrong",
                            feedback="Never add で after 歩いて!",
                        ),
                    ],
                ),
                "t10_walk": chat_turn(
                    [
                        chat_msg("そうですね！歩いて図書館へ行きます。", "Right! I'll walk to the library."),
                        chat_msg("私は一人で勉強します。", "I'll study alone at the library."),
                    ],
                    prompt="Encourage Maria's study session:",
                    options=[
                        chat_opt(
                            "o1",
                            "いいですね！図書館に勉強します！",
                            "Uses に instead of で for study location.",
                            "wrong",
                            feedback="勉強します is an action verb, so use で for the library: 図書館で勉強ですね！",
                        ),
                        chat_opt(
                            "o2",
                            "いいですね！私も家で勉強します。",
                            "Nice! I'll study at home too.",
                            "correct",
                            "t11",
                            feedback="Additive も + action location で.",
                        ),
                        chat_opt(
                            "o3",
                            "そうですね！私も一人で部屋で本を読みます。",
                            "I see! I'll read a book alone in my room too.",
                            "correct",
                            "t11",
                            feedback="Clean 一人で + action location で + を.",
                        ),
                    ],
                ),
                "t10_bus": chat_turn(
                    [
                        chat_msg("バスですか！大学から図書館まで、五分ですか。", "By bus! Is it 5 minutes from the university to the library?"),
                    ],
                    prompt="Confirm the bus time:",
                    options=[
                        chat_opt(
                            "o1",
                            "はい、五分くらいかかります。",
                            "Yes, it takes about 5 minutes.",
                            "correct",
                            "t11",
                            feedback="Natural estimate with くらい + かかります.",
                        ),
                        chat_opt(
                            "o2",
                            "いいえ、十分かかります。",
                            "No, it takes 10 minutes.",
                            "correct",
                            "t11",
                            feedback="Direct correction with かかります.",
                        ),
                        chat_opt(
                            "o3",
                            "はい、五分で帰ります。",
                            "Wrong verb and particle.",
                            "wrong",
                            feedback="Use かかります without で: 五分かかります.",
                        ),
                    ],
                ),
                "t11": chat_turn(
                    [
                        chat_msg("ありがとうございます！じゃあ、マリアは図書館へ行きます。またね！", "Thank you! Well then, I'll go to the library. See you!"),
                    ],
                    prompt="Say goodbye as you head home:",
                    options=[
                        chat_opt(
                            "o1",
                            "はい！私は家へ帰ります。また大学で会います！",
                            "Yes! I'm heading home. See you at university!",
                            "correct",
                            "end_a",
                            branch_label="See you at uni",
                            feedback="Clean 帰ります + action location で + 会います.",
                        ),
                        chat_opt(
                            "o2",
                            "またね！また会います！",
                            "See you! Take care!",
                            "correct",
                            "end_b",
                            branch_label="Warm goodbye",
                            feedback="Natural, friendly closing.",
                        ),
                        chat_opt(
                            "o3",
                            "はい、私は家へ行きます。",
                            "Uses 行きます instead of 帰ります for your own home.",
                            "wrong",
                            feedback="Use 帰ります for going back to your own home.",
                        ),
                    ],
                ),
                "end_a": chat_turn(
                    [
                        chat_msg("はい！また大学で会います！", "Yes! See you at university!"),
                    ],
                    is_end=True,
                    end_summary="You talked through a multi-leg commute home using 一人で, と, 歩いて, から〜まで, and どこへも行きません.",
                ),
                "end_b": chat_turn(
                    [
                        chat_msg("はい！ありがとうございます！", "Yes! Thank you!"),
                    ],
                    is_end=True,
                    end_summary="Clean wrap-up contrasting 帰ります vs 行きます and action location で vs existence に.",
                ),
            },
        ),
        # ------------------------------------------------------------------
        # CHAT-N5-25-05: Planning a Family Trip to Tokyo, Osaka & Kyoto
        # ------------------------------------------------------------------
        _chat(
            "CHAT-N5-25-05",
            "Planning a Family Trip to Tokyo, Osaka & Kyoto",
            "Your friend Lisa asks about your family trip plan across Tokyo, Osaka, and Kyoto: transport, stops, and hotels.",
            "Lisa",
            "L",
            "Friend",
            {
                "t1": chat_turn(
                    [
                        chat_msg("こんにちは！家族とどこへ行きますか。", "Hello! Where are you going with your family?"),
                    ],
                    prompt="Tell Lisa where your family trip is heading:",
                    options=[
                        chat_opt(
                            "o1",
                            "家族と東京と京都へ行きます。",
                            "I'm going to Tokyo and Kyoto with my family.",
                            "correct",
                            "t2_tk",
                            branch_label="Tokyo & Kyoto",
                            feedback="Accompaniment と + destinations with と + へ + 行きます.",
                        ),
                        chat_opt(
                            "o2",
                            "家族と大阪へ行きます。",
                            "I'm going to Osaka with my family.",
                            "correct",
                            "t2_osaka",
                            branch_label="Osaka",
                            feedback="Clean 家族と + destination へ + 行きます.",
                        ),
                        chat_opt(
                            "o3",
                            "家族に東京へ行きます。",
                            "Uses に instead of と for accompaniment.",
                            "wrong",
                            feedback="Use と (not に) for traveling with someone: 家族と行きます.",
                        ),
                    ],
                ),
                "t2_tk": chat_turn(
                    [
                        chat_msg("東京と京都ですか！いいね！誰と行きますか。", "Tokyo and Kyoto! Nice! Who in your family is going?"),
                    ],
                    prompt="Name which family members are traveling:",
                    options=[
                        chat_opt(
                            "o1",
                            "父と母と兄と行きます。",
                            "I'm going with my father, mother, and older brother.",
                            "correct",
                            "t3",
                            feedback="Clean family list with と + 行きます.",
                        ),
                        chat_opt(
                            "o2",
                            "父と母と姉です。兄は行きません。",
                            "My father, mother, and older sister. My brother isn't going.",
                            "correct",
                            "t3",
                            feedback="Clear affirmative/negative contrast.",
                        ),
                        chat_opt(
                            "o3",
                            "父と母と兄に行きます。",
                            "Uses に instead of と for people.",
                            "wrong",
                            feedback="Use と (not に) when traveling together with people.",
                        ),
                    ],
                ),
                "t2_osaka": chat_turn(
                    [
                        chat_msg("大阪ですか！いいですね！誰と行きますか。", "Osaka! Nice! Who in your family is going?"),
                    ],
                    prompt="Answer which family members are coming to Osaka:",
                    options=[
                        chat_opt(
                            "o1",
                            "母と姉と行きます。",
                            "I'm going with my mother and older sister.",
                            "correct",
                            "t3",
                            feedback="Clean accompaniment と before 行きます.",
                        ),
                        chat_opt(
                            "o2",
                            "家族はみんな行きます。父も母も兄も姉もです。",
                            "My whole family is going. Father, mother, brother, and sister too.",
                            "correct",
                            "t3",
                            feedback="Great use of additive も across family terms.",
                        ),
                        chat_opt(
                            "o3",
                            "一人で家族と行きます。",
                            "Contradicts 'alone' with 'with family'.",
                            "wrong",
                            feedback="Choose either 一人で (alone) OR 家族と (with family), never both!",
                        ),
                    ],
                ),
                "t3": chat_turn(
                    [
                        chat_msg("いいですね！そこまで何で行きますか。", "Nice! How are you getting there?"),
                    ],
                    prompt="Explain whether you travel by plane or train:",
                    options=[
                        chat_opt(
                            "o1",
                            "空港から飛行機で行きます。",
                            "We go from the airport by plane.",
                            "correct",
                            "t4",
                            feedback="Origin から + vehicle で + 行きます.",
                        ),
                        chat_opt(
                            "o2",
                            "電車で行きます。飛行機では行きません。",
                            "We go by train. We don't go by plane.",
                            "correct",
                            "t4",
                            feedback="Sharp contrast between 電車で and 飛行機では.",
                        ),
                        chat_opt(
                            "o3",
                            "空港から飛行機を行きます。",
                            "Uses を instead of で.",
                            "wrong",
                            feedback="Mark the transport mode with で: 飛行機で行きます.",
                        ),
                    ],
                ),
                "t4": chat_turn(
                    [
                        chat_msg("なるほど。空港まで何で行きますか。", "I see. How do you get to the airport?"),
                    ],
                    prompt="Answer how your family travels to the airport:",
                    options=[
                        chat_opt(
                            "o1",
                            "家から空港までタクシーで行きます。",
                            "We go from home to the airport by taxi.",
                            "correct",
                            "t5",
                            feedback="Full から〜まで + vehicle で.",
                        ),
                        chat_opt(
                            "o2",
                            "バスで空港へ行きます。三十分かかります。",
                            "We go to the airport by bus. It takes 30 minutes.",
                            "correct",
                            "t5",
                            feedback="Vehicle で + へ + かかります.",
                        ),
                        chat_opt(
                            "o3",
                            "家まで空港からタクシーで行きます。",
                            "Swapped から and まで.",
                            "wrong",
                            feedback="Origin takes から and terminus takes まで: 家から空港まで.",
                        ),
                    ],
                ),
                "t5": chat_turn(
                    [
                        chat_msg("そうですか！ホテルはどこにありますか。", "I see! Where is your hotel?"),
                    ],
                    prompt="Choose where your hotel is located:",
                    options=[
                        chat_opt(
                            "o1",
                            "駅の前にあります。",
                            "It's in front of the station.",
                            "correct",
                            "t6_sta",
                            branch_label="Near station",
                            feedback="Exact の前に + あります.",
                        ),
                        chat_opt(
                            "o2",
                            "公園の近くにあります。",
                            "It's near the park.",
                            "correct",
                            "t6_park",
                            branch_label="Near park",
                            feedback="Clean の近くに + あります.",
                        ),
                        chat_opt(
                            "o3",
                            "駅の前にいます。",
                            "Uses います for a hotel.",
                            "wrong",
                            feedback="ホテル (hotel) is inanimate — use あります, not います.",
                        ),
                    ],
                ),
                "t6_sta": chat_turn(
                    [
                        chat_msg("駅の前ですか！駅からホテルまで歩いて五分ですか。", "In front of the station! Is it 5 minutes walking from the station to the hotel?"),
                    ],
                    prompt="Confirm how fast the walk from the station is:",
                    options=[
                        chat_opt(
                            "o1",
                            "はい、歩いて五分かかりません。",
                            "Yes, it takes less than 5 minutes on foot.",
                            "correct",
                            "t7",
                            feedback="歩いて (no で) + negative かかりません.",
                        ),
                        chat_opt(
                            "o2",
                            "はい、ホテルは駅の隣にあります。",
                            "Yes, the hotel is right next to the station.",
                            "correct",
                            "t7",
                            feedback="Clear の隣に + あります.",
                        ),
                        chat_opt(
                            "o3",
                            "はい、歩いてで五分です。",
                            "Adds で after 歩いて.",
                            "wrong",
                            feedback="Never put で after 歩いて!",
                        ),
                    ],
                ),
                "t6_park": chat_turn(
                    [
                        chat_msg("公園の近くですか！いいですね！ホテルの近くにレストランはありますか。", "Near the park! Nice! Are there restaurants near the hotel?"),
                    ],
                    prompt="Confirm restaurants and cafes around the hotel:",
                    options=[
                        chat_opt(
                            "o1",
                            "はい、ホテルの近くにレストランとカフェがあります。",
                            "Yes, there's a restaurant and a cafe near the hotel.",
                            "correct",
                            "t7",
                            feedback="Exact の近くに + と + あります.",
                        ),
                        chat_opt(
                            "o2",
                            "はい、コンビニもあります。ホテルの外にあります。",
                            "Yes, there's a convenience store too. It's outside the hotel.",
                            "correct",
                            "t7",
                            feedback="Clean も + の外に + あります.",
                        ),
                        chat_opt(
                            "o3",
                            "はい、ホテルの近くでレストランがあります。",
                            "Uses で instead of に with あります.",
                            "wrong",
                            feedback="Static existence あります requires に, never で.",
                        ),
                    ],
                ),
                "t7": chat_turn(
                    [
                        chat_msg("東京から京都まで、電車でどのくらいかかりますか。", "How long does it take from Tokyo to Kyoto by train?"),
                    ],
                    prompt="Tell Lisa the train duration between Tokyo and Kyoto:",
                    options=[
                        chat_opt(
                            "o1",
                            "東京から京都まで電車で二時間かかります。",
                            "It takes 2 hours by train from Tokyo to Kyoto.",
                            "correct",
                            "t8",
                            feedback="Clean から〜まで + vehicle で + duration + かかります.",
                        ),
                        chat_opt(
                            "o2",
                            "三時間はかかりません。二時間くらいです。",
                            "It doesn't take 3 hours. It's about 2 hours.",
                            "correct",
                            "t8",
                            feedback="Natural negative/estimate contrast.",
                        ),
                        chat_opt(
                            "o3",
                            "東京へ京都から二時間です。",
                            "Swapped origin and destination.",
                            "wrong",
                            feedback="From Tokyo TO Kyoto is 東京から京都まで.",
                        ),
                    ],
                ),
                "t8": chat_turn(
                    [
                        chat_msg("京都から大阪までも行きますか。", "Will you go from Kyoto to Osaka too?"),
                    ],
                    prompt="Answer about visiting Osaka from Kyoto:",
                    options=[
                        chat_opt(
                            "o1",
                            "はい、電車で大阪へ行きます。三十分かかります。",
                            "Yes, we go to Osaka by train. It takes 30 minutes.",
                            "correct",
                            "t9",
                            feedback="Clean vehicle で + へ + かかります.",
                        ),
                        chat_opt(
                            "o2",
                            "いいえ、大阪へ行きます。東京と京都へ行きません。",
                            "Contradicts your plan to visit Tokyo and Kyoto.",
                            "wrong",
                            feedback="Keep it clear and consistent: いいえ、大阪へは行きません。",
                        ),
                        chat_opt(
                            "o3",
                            "いいえ、大阪へは行きません。",
                            "No, we aren't going to Osaka.",
                            "correct",
                            "t9",
                            feedback="Sharp contrastive へは with negative 行きません.",
                        ),
                    ],
                ),
                "t9": chat_turn(
                    [
                        chat_msg("京都で誰かに会いますか。友達はいますか。", "Will you meet anyone in Kyoto? Do you have friends there?"),
                    ],
                    prompt="Tell Lisa whether you're meeting someone in Kyoto:",
                    options=[
                        chat_opt(
                            "o1",
                            "はい、京都で友達の田中さんを会います。",
                            "Uses を instead of に with 会います.",
                            "wrong",
                            feedback="Say it with に before 会います: はい、京都で友達の田中さんに会います。",
                        ),
                        chat_opt(
                            "o2",
                            "はい、京都で友達の田中さんに会います。",
                            "Yes, I'm meeting my friend Tanaka in Kyoto.",
                            "correct",
                            "t10_meet",
                            branch_label="Meet Tanaka",
                            feedback="Spot-on action site で + person に + 会います.",
                        ),
                        chat_opt(
                            "o3",
                            "いいえ、誰にも会いません。家族と公園へ行きます。",
                            "No, I'm not meeting anyone. I'm going to the park with my family.",
                            "correct",
                            "t10_fam",
                            branch_label="Family only",
                            feedback="Clean 誰にも会いません + 家族と.",
                        ),
                    ],
                ),
                "t10_meet": chat_turn(
                    [
                        chat_msg("田中さんですか！京都のどこで会いますか。", "Tanaka! Where in Kyoto will you meet?"),
                    ],
                    prompt="Say where in Kyoto you'll meet Tanaka:",
                    options=[
                        chat_opt(
                            "o1",
                            "京都駅の前で会います。それからカフェへ行きます。",
                            "We'll meet in front of Kyoto Station. Then we'll go to a cafe.",
                            "correct",
                            "t11",
                            feedback="Spatial の前 + action site で + へ.",
                        ),
                        chat_opt(
                            "o2",
                            "レストランで会います。魚とご飯を食べます。",
                            "We'll meet at a restaurant. We'll eat fish and rice.",
                            "correct",
                            "t11",
                            feedback="Consistent action location で + を.",
                        ),
                        chat_opt(
                            "o3",
                            "京都駅の前に会います。",
                            "Uses に instead of で for the meeting place.",
                            "wrong",
                            feedback="Mark the meeting PLACE with で: 京都駅の前で会います.",
                        ),
                    ],
                ),
                "t10_fam": chat_turn(
                    [
                        chat_msg("ご家族と公園、いいですね！レストランでご飯を食べますか。", "The park with your family sounds nice! Will you eat at a restaurant?"),
                    ],
                    prompt="Confirm what your family will eat in Kyoto:",
                    options=[
                        chat_opt(
                            "o1",
                            "はい、家族とレストランで魚を食べます。",
                            "Yes, I'll eat fish at a restaurant with my family.",
                            "correct",
                            "t11",
                            feedback="Accompaniment と + action location で + を.",
                        ),
                        chat_opt(
                            "o2",
                            "はい、カフェでお茶とケーキを食べます。",
                            "Yes, we'll have tea and cake at a cafe.",
                            "correct",
                            "t11",
                            feedback="Action location で + direct objects with と.",
                        ),
                        chat_opt(
                            "o3",
                            "はい、家族とレストランに魚を食べます。",
                            "Uses に instead of で with 食べます.",
                            "wrong",
                            feedback="Action verbs like 食べます require で, not に.",
                        ),
                    ],
                ),
                "t11": chat_turn(
                    [
                        chat_msg("東京と京都、楽しみですね！", "Tokyo and Kyoto sound so exciting!"),
                    ],
                    prompt="Thank Lisa and wrap up the trip chat:",
                    options=[
                        chat_opt(
                            "o1",
                            "ありがとうございます！また帰ります！",
                            "Thank you! I'll come back safely!",
                            "correct",
                            "end_a",
                            branch_label="Thank & return",
                            feedback="Uses 帰ります cleanly.",
                        ),
                        chat_opt(
                            "o2",
                            "ありがとうございます！また東京の話をします！",
                            "Thank you! I'll tell you about Tokyo again!",
                            "correct",
                            "end_b",
                            branch_label="Share stories",
                            feedback="Warm natural closing using 話をします.",
                        ),
                        chat_opt(
                            "o3",
                            "東京へは行きません。",
                            "Contradicts the whole trip plan.",
                            "wrong",
                            feedback="Thank Lisa warmly for her wish!",
                        ),
                    ],
                ),
                "end_a": chat_turn(
                    [
                        chat_msg("はい！また会います！", "Yes! See you again!"),
                    ],
                    is_end=True,
                    end_summary="You planned a family trip across Tokyo, Kyoto, and Osaka using 家族と, transit で, から〜まで, and hotels.",
                ),
                "end_b": chat_turn(
                    [
                        chat_msg("はい！また話します！", "Yes! Talk again soon!"),
                    ],
                    is_end=True,
                    end_summary="Great travel chat combining destinations, flight/train times, and meeting friends with に会います.",
                ),
            },
        ),
    ]

    return build_conversation_lab_node(
        node_id="N5-NODE-25",
        batch_number=5,
        slug="conversation-milestone-lab-05",
        title="Conversation Lab: Commuting & Getting Around",
        display_order=25,
        prerequisites=["N5-NODE-24"],
        pedagogical_focus="5 branching chats synthesizing Nodes 01-24: motion vectors へ/に, transit で, 歩いて, accompaniment と, and から〜まで.",
        grammar_summary={
            "rule_id": "GR-N5-25",
            "name": "Conversation Lab: Commuting & Getting Around",
            "syntax_pattern": "[Vehicle] で / 歩いて [Dest] へ/に [行きます/来ます/帰ります] / [A] から [B] まで",
            "explanation": "Zero new vocabulary or kanji. 5 branching chats strictly limited to Nodes 01-24.",
            "particle_mechanics": "Contrasts transit で (omitted with 歩いて), companion と (一人で for alone), and に会います.",
        },
        chats=chats,
    )


def build_lab_30() -> Dict[str, Any]:
    """N5-NODE-30: Daily Schedules & Appointments (strictly Nodes 01-29)."""
    chats = [
        # ------------------------------------------------------------------
        # CHAT-N5-30-01: Morning-to-Night Daily Routines
        # ------------------------------------------------------------------
        _chat(
            "CHAT-N5-30-01",
            "Morning-to-Night Daily Routines",
            "Your classmate Ken messages you to compare your full daily schedules from waking up in the morning to going to bed at night.",
            "Ken",
            "K",
            "Classmate",
            {
                "t1": chat_turn(
                    [
                        chat_msg("こんにちは！毎朝、何時に起きますか。", "Hello! What time do you wake up every morning?"),
                    ],
                    prompt="Tell Ken what time you wake up every morning:",
                    options=[
                        chat_opt(
                            "o1",
                            "毎朝、六時半に起きます。",
                            "I wake up at 6:30 every morning.",
                            "correct",
                            "t2_early",
                            branch_label="6:30 AM",
                            feedback="No に after 毎朝, and clock time 六時半 takes に before 起きます.",
                        ),
                        chat_opt(
                            "o2",
                            "毎朝、七時十五分に起きます。",
                            "I wake up at 7:15 every morning.",
                            "correct",
                            "t2_seven",
                            branch_label="7:15 AM",
                            feedback="Clean pairing of relative 毎朝 (no に) and specific time に.",
                        ),
                        chat_opt(
                            "o3",
                            "毎朝に、七時で起きます。",
                            "Adds に after 毎朝 and uses で on the clock time.",
                            "wrong",
                            feedback="Relative time words like 毎朝 never take に, and clock times take に (not で).",
                        ),
                    ],
                ),
                "t2_early": chat_turn(
                    [
                        chat_msg("六時半ですか！毎朝、朝ご飯を食べますか。", "6:30! Do you eat breakfast every morning?"),
                    ],
                    prompt="Tell Ken what you eat for breakfast and at what time:",
                    options=[
                        chat_opt(
                            "o1",
                            "はい、七時にパンとバナナを食べます。",
                            "Yes, I eat bread and bananas at 7:00.",
                            "correct",
                            "t3",
                            feedback="Exact clock time 七時に + direct objects with と.",
                        ),
                        chat_opt(
                            "o2",
                            "はい、七時ごろコーヒーを飲みます。パンも食べます。",
                            "Yes, I drink coffee around 7:00. I eat bread too.",
                            "correct",
                            "t3",
                            feedback="Natural approximate time ごろ + additive も.",
                        ),
                        chat_opt(
                            "o3",
                            "はい、毎朝にパンを食べます。",
                            "Adds に after 毎朝.",
                            "wrong",
                            feedback="Drop に after relative time words like 毎朝・毎日.",
                        ),
                    ],
                ),
                "t2_seven": chat_turn(
                    [
                        chat_msg("七時十五分ですね！朝、何を飲みますか。", "7:15! What do you drink in the morning?"),
                    ],
                    prompt="Tell Ken what you drink every morning:",
                    options=[
                        chat_opt(
                            "o1",
                            "毎朝、コーヒーとミルクを飲みます。",
                            "I drink coffee and milk every morning.",
                            "correct",
                            "t3",
                            feedback="Relative 毎朝 (no に) + と + を + 飲みます.",
                        ),
                        chat_opt(
                            "o2",
                            "七時半にお茶を飲みます。コーヒーは飲みません。",
                            "I drink tea at 7:30. I don't drink coffee.",
                            "correct",
                            "t3",
                            feedback="Clock time に + contrastive negative は飲みません.",
                        ),
                        chat_opt(
                            "o3",
                            "七時半でコーヒーを飲みます。",
                            "Uses で instead of に for clock time.",
                            "wrong",
                            feedback="Specific clock times take に (七時半に), not で.",
                        ),
                    ],
                ),
                "t3": chat_turn(
                    [
                        chat_msg("いいですね！何時に家から出ますか。", "Nice! What time do you leave home?"),
                    ],
                    prompt="Tell Ken what time you head to university from home:",
                    options=[
                        chat_opt(
                            "o1",
                            "八時に大学へ行きます。",
                            "I go to university at 8:00.",
                            "correct",
                            "t4",
                            feedback="Clean clock time に + destination へ + 行きます.",
                        ),
                        chat_opt(
                            "o2",
                            "午前八時二十分に家を出ます。電車で行きます。",
                            "I leave home at 8:20 AM. I go by train.",
                            "correct",
                            "t4",
                            feedback="午前 clearly marks AM + origin を出ます + vehicle で.",
                        ),
                        chat_opt(
                            "o3",
                            "八時ごろに、歩いてで行きます。",
                            "Adds で after 歩いて.",
                            "wrong",
                            feedback="歩いて takes NO で! Simply say 歩いて行きます.",
                        ),
                    ],
                ),
                "t4": chat_turn(
                    [
                        chat_msg("私は午前八時半に電車で大学へ行きます。", "I go to university by train at 8:30 AM."),
                        chat_msg("大学の午前は何時から何時までですか。", "When are your morning classes?"),
                    ],
                    prompt="Give the start and end time of your morning classes:",
                    options=[
                        chat_opt(
                            "o1",
                            "午前九時から十二時までです。",
                            "From 9:00 AM to 12:00 PM.",
                            "correct",
                            "t5",
                            feedback="Clean 午前 + から〜まで temporal range.",
                        ),
                        chat_opt(
                            "o2",
                            "九時十分から十一時五十分まで勉強します。",
                            "I study from 9:10 to 11:50.",
                            "correct",
                            "t5",
                            feedback="Accurate minutes with から〜まで + 勉強します.",
                        ),
                        chat_opt(
                            "o3",
                            "午前九時まで十二時から勉強します。",
                            "Swapped から and まで.",
                            "wrong",
                            feedback="Mark the start time with から and the end time with まで.",
                        ),
                    ],
                ),
                "t5": chat_turn(
                    [
                        chat_msg("昼ご飯は、何時にどこで食べますか。", "What time and where do you eat lunch?"),
                    ],
                    prompt="Tell Ken your lunch time and spot:",
                    options=[
                        chat_opt(
                            "o1",
                            "昼の十二時半にカフェで食べます。",
                            "I eat at the cafe at 12:30 at noon.",
                            "correct",
                            "t6_cafe",
                            branch_label="Cafe lunch",
                            feedback="Combines clock time に with action location で.",
                        ),
                        chat_opt(
                            "o2",
                            "午後一時ごろ、大学のレストランで食べます。",
                            "I eat at the university restaurant around 1:00 PM.",
                            "correct",
                            "t6_rest",
                            branch_label="Restaurant lunch",
                            feedback="Natural 午後 + ごろ + action location で.",
                        ),
                        chat_opt(
                            "o3",
                            "十二時半でカフェに食べます。",
                            "Swapped に and で.",
                            "wrong",
                            feedback="Clock time takes に (十二時半に) and action location takes で (カフェで).",
                        ),
                    ],
                ),
                "t6_cafe": chat_turn(
                    [
                        chat_msg("カフェですか！午後の何時までカフェにいますか。", "A cafe! Until what time in the afternoon are you at the cafe?"),
                    ],
                    prompt="Tell Ken when you leave the cafe for afternoon study:",
                    options=[
                        chat_opt(
                            "o1",
                            "午後一時半までいます。",
                            "I'm there until 1:30 PM.",
                            "correct",
                            "t7",
                            feedback="Clean 午後 + まで + animate います.",
                        ),
                        chat_opt(
                            "o2",
                            "一時十五分までカフェにいます。それから図書館へ行きます。",
                            "I'm at the cafe until 1:15. Then I go to the library.",
                            "correct",
                            "t7",
                            feedback="Great contrast of animate います and motion 行きます.",
                        ),
                        chat_opt(
                            "o3",
                            "午後一時半まであります。",
                            "Uses あります for yourself.",
                            "wrong",
                            feedback="People are animate — use います, never あります.",
                        ),
                    ],
                ),
                "t6_rest": chat_turn(
                    [
                        chat_msg("レストランですね！午後は何時から何時まで勉強しますか。", "A restaurant! What time do you study in the afternoon?"),
                    ],
                    prompt="Give your afternoon study window:",
                    options=[
                        chat_opt(
                            "o1",
                            "午後二時から五時まで勉強します。",
                            "I study from 2:00 PM to 5:00 PM.",
                            "correct",
                            "t7",
                            feedback="Exact 午後 + から〜まで + 勉強します.",
                        ),
                        chat_opt(
                            "o2",
                            "二時から四時半まで図書館で勉強します。",
                            "I study at the library from 2:00 to 4:30.",
                            "correct",
                            "t7",
                            feedback="Clean time range + action location で.",
                        ),
                        chat_opt(
                            "o3",
                            "午後二時で五時まで図書館に勉強します。",
                            "Wrong particles on time and place.",
                            "wrong",
                            feedback="Use から on start time (二時から) and で on place (図書館で).",
                        ),
                    ],
                ),
                "t7": chat_turn(
                    [
                        chat_msg("なるほど。毎日、何時に家へ帰りますか。", "I see. What time do you go back home every day?"),
                    ],
                    prompt="Tell Ken when you return home:",
                    options=[
                        chat_opt(
                            "o1",
                            "毎日、午後六時ごろ家へ帰ります。",
                            "I go back home around 6:00 PM every day.",
                            "correct",
                            "t8",
                            feedback="No に after 毎日; natural ごろ + 帰ります.",
                        ),
                        chat_opt(
                            "o2",
                            "午後五時半に電車で家へ帰ります。",
                            "I go back home by train at 5:30 PM.",
                            "correct",
                            "t8",
                            feedback="Clock time に + vehicle で + home へ + 帰ります.",
                        ),
                        chat_opt(
                            "o3",
                            "毎日に、午後六時に家へ行きます。",
                            "Adds に after 毎日 and uses 行きます for home.",
                            "wrong",
                            feedback="Drop に after 毎日 and use 帰ります for returning to your own home.",
                        ),
                    ],
                ),
                "t8": chat_turn(
                    [
                        chat_msg("夜は何時に夜ご飯を食べますか。", "What time do you eat dinner at night?"),
                    ],
                    prompt="Answer when and with whom you eat dinner:",
                    options=[
                        chat_opt(
                            "o1",
                            "夜の七時に家族と食べます。",
                            "I eat with my family at 7:00 at night.",
                            "correct",
                            "t9",
                            feedback="Natural 夜の七時に + accompaniment と.",
                        ),
                        chat_opt(
                            "o2",
                            "午後七時半に一人で食べます。",
                            "I eat alone at 7:30 PM.",
                            "correct",
                            "t9",
                            feedback="Clean 午後 + に + 一人で.",
                        ),
                        chat_opt(
                            "o3",
                            "午前七時に夜ご飯を食べます。",
                            "Says 7:00 AM for dinner.",
                            "wrong",
                            feedback="午前 means AM! Use 午後 or 夜 for evening dinner.",
                        ),
                    ],
                ),
                "t9": chat_turn(
                    [
                        chat_msg("それから、夜は何をしますか。", "Then, what do you do at night?"),
                    ],
                    prompt="Tell Ken your evening wind-down routine:",
                    options=[
                        chat_opt(
                            "o1",
                            "八時から十時まで日本語を勉強します。テレビも見ます。",
                            "I study Japanese from 8:00 to 10:00. I watch TV too.",
                            "correct",
                            "t10_study",
                            branch_label="Study & TV",
                            feedback="Time span から〜まで + を + additive も.",
                        ),
                        chat_opt(
                            "o2",
                            "部屋でラジオを聞きます。九時半に本を読みます。",
                            "I listen to the radio in my room. I read a book at 9:30.",
                            "correct",
                            "t10_relax",
                            branch_label="Radio & book",
                            feedback="Action location で + clock time に + を.",
                        ),
                        chat_opt(
                            "o3",
                            "夜にテレビを聞きます。",
                            "Uses 聞きます instead of 見ます for TV.",
                            "wrong",
                            feedback="Use 見ます (watch) for TV and 聞きます (listen) for radio.",
                        ),
                    ],
                ),
                "t10_study": chat_turn(
                    [
                        chat_msg("毎日二時間も勉強しますか！何時に寝ますか。", "You study 2 hours every day! What time do you go to bed?"),
                    ],
                    prompt="Tell Ken your bedtime:",
                    options=[
                        chat_opt(
                            "o1",
                            "夜、十一時に寝ます。",
                            "I go to bed at 11:00 at night.",
                            "correct",
                            "t11",
                            feedback="Specific clock time 十一時に + 寝ます.",
                        ),
                        chat_opt(
                            "o2",
                            "午後十一時半に寝ます。十二時には寝ません。",
                            "I go to bed at 11:30 PM. I don't go to bed at 12:00.",
                            "correct",
                            "t11",
                            feedback="Sharp contrast with には寝ません.",
                        ),
                        chat_opt(
                            "o3",
                            "午前十一時に寝ます。",
                            "Says 11:00 AM.",
                            "wrong",
                            feedback="午前 means AM; use 午後 or 夜 for nighttime bedtime.",
                        ),
                    ],
                ),
                "t10_relax": chat_turn(
                    [
                        chat_msg("いいですね！何時に寝ますか。", "Nice! What time do you go to bed?"),
                    ],
                    prompt="Tell Ken what time you go to sleep:",
                    options=[
                        chat_opt(
                            "o1",
                            "午後十時半に寝ます。",
                            "I go to bed at 10:30 PM.",
                            "correct",
                            "t11",
                            feedback="Clean 午後 + 半 + に + 寝ます.",
                        ),
                        chat_opt(
                            "o2",
                            "夜の十一時ごろ寝ます。",
                            "I go to bed around 11:00 at night.",
                            "correct",
                            "t11",
                            feedback="Natural ごろ estimate with 寝ます.",
                        ),
                        chat_opt(
                            "o3",
                            "夜十時半で寝ます。",
                            "Uses で instead of に for clock time.",
                            "wrong",
                            feedback="Clock times take に (十時半に), never で.",
                        ),
                    ],
                ),
                "t11": chat_turn(
                    [
                        chat_msg("今、何時ですか。あ、もう十一時ですね！", "What time is it now? Oh, it's already 11:00!"),
                    ],
                    prompt="Say goodnight and wrap up the daily routine chat:",
                    options=[
                        chat_opt(
                            "o1",
                            "本当ですね！また明日、大学で会います！",
                            "It really is! See you at university tomorrow!",
                            "correct",
                            "end_a",
                            branch_label="See you tomorrow",
                            feedback="No に after 明日 + action location で + 会います.",
                        ),
                        chat_opt(
                            "o2",
                            "はい、十一時です！ありがとうございます、また明日！",
                            "Yes, it's 11:00! Thanks, see you tomorrow!",
                            "correct",
                            "end_b",
                            branch_label="Warm goodnight",
                            feedback="Natural polite wrap-up with relative 明日.",
                        ),
                        chat_opt(
                            "o3",
                            "はい、明日に大学で会います。",
                            "Adds に after 明日.",
                            "wrong",
                            feedback="Relative time words like 明日 take NO に!",
                        ),
                    ],
                ),
                "end_a": chat_turn(
                    [
                        chat_msg("はい！また明日、教室で会います！", "Yes! See you in the classroom tomorrow!"),
                    ],
                    is_end=True,
                    end_summary="You compared full morning-to-night routines using clock に, relative time (no に), 午前/午後, and から〜まで.",
                ),
                "end_b": chat_turn(
                    [
                        chat_msg("また明日！ありがとうございます！", "See you tomorrow! Thank you!"),
                    ],
                    is_end=True,
                    end_summary="Clean daily-schedule wrap-up distinguishing AM/PM, ごろ, and specific vs relative time words.",
                ),
            },
        ),
        # ------------------------------------------------------------------
        # CHAT-N5-30-02: Scheduling a Library Study Session
        # ------------------------------------------------------------------
        _chat(
            "CHAT-N5-30-02",
            "Scheduling a Library Study Session",
            "Study partner Maria wants to book a time this week to study Japanese together at the library: day, AM/PM, start/end, and lunch.",
            "Maria",
            "M",
            "Study partner",
            {
                "t1": chat_turn(
                    [
                        chat_msg("こんにちは！今週、図書館で勉強しますか。", "Hello! Will you study at the library this week?"),
                    ],
                    prompt="Agree and suggest a day this week:",
                    options=[
                        chat_opt(
                            "o1",
                            "はい！木曜日に勉強しますか。",
                            "Yes! Shall we study on Thursday?",
                            "correct",
                            "t2_thu",
                            branch_label="Thursday",
                            feedback="Weekdays take に before action verbs: 木曜日に.",
                        ),
                        chat_opt(
                            "o2",
                            "はい！土曜日に図書館で勉強しますか。",
                            "Yes! Shall we study at the library on Saturday?",
                            "correct",
                            "t2_sat",
                            branch_label="Saturday",
                            feedback="Weekday に + action location で + 勉強します.",
                        ),
                        chat_opt(
                            "o3",
                            "はい！今週に木曜日で勉強します。",
                            "Adds に after 今週 and uses で after 木曜日.",
                            "wrong",
                            feedback="今週 takes NO に, and weekdays take に (not で).",
                        ),
                    ],
                ),
                "t2_thu": chat_turn(
                    [
                        chat_msg("木曜日ですか！私は木曜日の午前、大学があります。", "Thursday! I have university on Thursday morning."),
                        chat_msg("木曜日の午後は、どうですか。", "How about Thursday afternoon?"),
                    ],
                    prompt="Confirm whether Thursday afternoon works:",
                    options=[
                        chat_opt(
                            "o1",
                            "はい、木曜日の午後は休みです。",
                            "Yes, Thursday afternoon is free (off).",
                            "correct",
                            "t3",
                            feedback="Clean possessive の + 休みです.",
                        ),
                        chat_opt(
                            "o2",
                            "はい、午後は大学がありません。",
                            "Yes, I don't have university in the afternoon.",
                            "correct",
                            "t3",
                            feedback="Accurate negative existence ありません.",
                        ),
                        chat_opt(
                            "o3",
                            "はい、木曜日の午後に休みです。",
                            "Uses に before です instead of は.",
                            "wrong",
                            feedback="Mark the topic with は before 休みです: 木曜日の午後は休みです.",
                        ),
                    ],
                ),
                "t2_sat": chat_turn(
                    [
                        chat_msg("土曜日ですか！土曜日は店は休みですか。", "Saturday! Is your shop off on Saturday?"),
                    ],
                    prompt="Confirm you are off on Saturday morning or all day:",
                    options=[
                        chat_opt(
                            "o1",
                            "はい、土曜日は休みです。午前も午後も休みです。",
                            "Yes, Saturday is my day off. Both morning and afternoon are free.",
                            "correct",
                            "t3",
                            feedback="Clean double も with 午前 and 午後.",
                        ),
                        chat_opt(
                            "o2",
                            "はい、今週の土曜日は働きません。",
                            "Yes, I don't work this Saturday.",
                            "correct",
                            "t3",
                            feedback="Clean 今週の土曜日 + negative 働きません.",
                        ),
                        chat_opt(
                            "o3",
                            "はい、土曜日は働きません。休みではありません。",
                            "Contradicts yourself.",
                            "wrong",
                            feedback="If you don't work, Saturday IS a day off: 休みです.",
                        ),
                    ],
                ),
                "t3": chat_turn(
                    [
                        chat_msg("いいですね！何時に図書館で会いますか。", "Nice! What time shall we meet at the library?"),
                    ],
                    prompt="Propose a specific start time:",
                    options=[
                        chat_opt(
                            "o1",
                            "午後二時に会いますか。",
                            "Shall we meet at 2:00 PM?",
                            "correct",
                            "t4",
                            feedback="午後 + specific clock time に + 会います.",
                        ),
                        chat_opt(
                            "o2",
                            "一時半に図書館の前で会います。",
                            "Let's meet in front of the library at 1:30.",
                            "correct",
                            "t4",
                            feedback="Clock time に + place で + 会います.",
                        ),
                        chat_opt(
                            "o3",
                            "午後二時で図書館に会います。",
                            "Swapped に and で.",
                            "wrong",
                            feedback="Use に for clock time (二時に) and で for meeting place (図書館で).",
                        ),
                    ],
                ),
                "t4": chat_turn(
                    [
                        chat_msg("いいですね！何時から何時まで勉強しますか。", "Nice! From what time until what time will we study?"),
                    ],
                    prompt="Set the start and end time of the session:",
                    options=[
                        chat_opt(
                            "o1",
                            "二時から五時まで勉強します。",
                            "We'll study from 2:00 until 5:00.",
                            "correct",
                            "t5",
                            feedback="Clean から〜まで schedule window.",
                        ),
                        chat_opt(
                            "o2",
                            "一時半から四時半までです。三時間勉強します。",
                            "From 1:30 until 4:30. We'll study for 3 hours.",
                            "correct",
                            "t5",
                            feedback="Accurate range から〜まで + duration 三時間.",
                        ),
                        chat_opt(
                            "o3",
                            "二時まで五時から勉強します。",
                            "Swapped から and まで.",
                            "wrong",
                            feedback="Put から on the start time and まで on the end time.",
                        ),
                    ],
                ),
                "t5": chat_turn(
                    [
                        chat_msg("図書館の前で会いますね。昼ご飯かコーヒーはどうですか。", "We'll meet in front of the library. How about lunch or coffee?"),
                    ],
                    prompt="Choose whether to meet earlier for lunch or take a coffee break after:",
                    options=[
                        chat_opt(
                            "o1",
                            "十二時半にカフェで昼ご飯を食べます。",
                            "Let's eat lunch at the cafe at 12:30.",
                            "correct",
                            "t6_lunch",
                            branch_label="Lunch first",
                            feedback="Clock time に + action location で + を.",
                        ),
                        chat_opt(
                            "o2",
                            "勉強の後、五時にカフェでコーヒーを飲みます。",
                            "After studying, let's drink coffee at the cafe at 5:00.",
                            "correct",
                            "t6_after",
                            branch_label="Coffee after",
                            feedback="Clean 後 + clock time に + action location で.",
                        ),
                        chat_opt(
                            "o3",
                            "十二時半でカフェにパンを食べます。",
                            "Swapped に and で.",
                            "wrong",
                            feedback="Time takes に (十二時半に) and cafe takes で (カフェで).",
                        ),
                    ],
                ),
                "t6_lunch": chat_turn(
                    [
                        chat_msg("いいですね！何時に駅のカフェへ行きますか。", "Nice! What time should we go to the station cafe?"),
                    ],
                    prompt="Confirm the cafe meetup time:",
                    options=[
                        chat_opt(
                            "o1",
                            "十二時二十分にカフェへ行きます。",
                            "Let's go to the cafe at 12:20.",
                            "correct",
                            "t7",
                            feedback="Exact minute clock time に + へ + 行きます.",
                        ),
                        chat_opt(
                            "o2",
                            "昼の十二時ごろ会います。サンドイッチを食べます。",
                            "Let's meet around 12:00 noon. We'll eat sandwiches.",
                            "correct",
                            "t7",
                            feedback="Natural ごろ + object を + 食べます.",
                        ),
                        chat_opt(
                            "o3",
                            "十二時二十分でカフェへ行きます。",
                            "Uses で instead of に after clock time.",
                            "wrong",
                            feedback="Use に (not で) after specific clock times.",
                        ),
                    ],
                ),
                "t6_after": chat_turn(
                    [
                        chat_msg("五時のコーヒー、いいですね！何時までカフェにいますか。", "Coffee at 5:00 sounds nice! Until what time will we stay at the cafe?"),
                    ],
                    prompt="Say how long you'll stay at the cafe:",
                    options=[
                        chat_opt(
                            "o1",
                            "六時までカフェにいます。六時半に家へ帰ります。",
                            "We'll stay at the cafe until 6:00. I'll go home at 6:30.",
                            "correct",
                            "t7",
                            feedback="Clean まで + animate います + に + 帰ります.",
                        ),
                        chat_opt(
                            "o2",
                            "午後五時五十分までいます。",
                            "I'll be there until 5:50 PM.",
                            "correct",
                            "t7",
                            feedback="Exact 午後 + minute + まで.",
                        ),
                        chat_opt(
                            "o3",
                            "午後五時五十分から帰ります。",
                            "Uses から instead of まで for staying until.",
                            "wrong",
                            feedback="Use まで to express 'until' what time you stay.",
                        ),
                    ],
                ),
                "t7": chat_turn(
                    [
                        chat_msg("あ、今日は何曜日ですか。メモを見ます。", "Oh, what day is today? Let me check my memo."),
                    ],
                    prompt="Tell Maria what day today and tomorrow are:",
                    options=[
                        chat_opt(
                            "o1",
                            "今日は水曜日です。明日は木曜日です。",
                            "Today is Wednesday. Tomorrow is Thursday.",
                            "correct",
                            "t8",
                            feedback="Relative time words 今日/明日 take は (no に) before です.",
                        ),
                        chat_opt(
                            "o2",
                            "今日は月曜日です。明日は火曜日です。",
                            "Today is Monday. Tomorrow is Tuesday.",
                            "correct",
                            "t8",
                            feedback="Accurate weekday names with zero に.",
                        ),
                        chat_opt(
                            "o3",
                            "今日には水曜日です。",
                            "Adds に after 今日.",
                            "wrong",
                            feedback="Never add に after relative time words like 今日・明日!",
                        ),
                    ],
                ),
                "t8": chat_turn(
                    [
                        chat_msg("ありがとうございます！あ、来週も勉強しますか。", "Thank you! Oh, will we study next week too?"),
                    ],
                    prompt="Confirm next week's day:",
                    options=[
                        chat_opt(
                            "o1",
                            "はい、来週の水曜日も勉強します。",
                            "Yes, let's study next Wednesday too.",
                            "correct",
                            "t9",
                            feedback="No に after 来週; clean additive も.",
                        ),
                        chat_opt(
                            "o2",
                            "はい、毎週木曜日に勉強しますか。",
                            "Yes, shall we study every Thursday?",
                            "correct",
                            "t9",
                            feedback="Clean 毎週 + weekday に.",
                        ),
                        chat_opt(
                            "o3",
                            "はい、来週に水曜日を勉強します。",
                            "Adds に after 来週 and uses を.",
                            "wrong",
                            feedback="Drop に after 来週, and don't put を on a day of the week.",
                        ),
                    ],
                ),
                "t9": chat_turn(
                    [
                        chat_msg("いいですね！明日は、何で図書館へ行きますか。", "Nice! How will you go to the library next time?"),
                    ],
                    prompt="Tell Maria your transit mode and travel time:",
                    options=[
                        chat_opt(
                            "o1",
                            "自転車で行きます。十五分かかります。",
                            "I'll go by bicycle. It takes 15 minutes.",
                            "correct",
                            "t10_bike",
                            branch_label="Bicycle",
                            feedback="Vehicle で + duration + かかります.",
                        ),
                        chat_opt(
                            "o2",
                            "電車で駅まで行きます。それから歩いて行きます。",
                            "I'll go to the station by train. Then I'll walk.",
                            "correct",
                            "t10_train",
                            branch_label="Train & walk",
                            feedback="Vehicle で + まで + 歩いて (no で).",
                        ),
                        chat_opt(
                            "o3",
                            "歩いてで行きます。",
                            "Adds で after 歩いて.",
                            "wrong",
                            feedback="Never add で after 歩いて!",
                        ),
                    ],
                ),
                "t10_bike": chat_turn(
                    [
                        chat_msg("自転車ですか！本と辞書も図書館にありますか。", "By bike! Are there books and dictionaries at the library too?"),
                    ],
                    prompt="Confirm what study items you use at the library:",
                    options=[
                        chat_opt(
                            "o1",
                            "はい、ノートとペンと辞書があります。",
                            "Yes, I have a notebook, pen, and dictionary.",
                            "correct",
                            "t11",
                            feedback="Clean と list + あります.",
                        ),
                        chat_opt(
                            "o2",
                            "はい、図書館で日本語の辞書を読みます。メモも書きます。",
                            "Yes, I'll read a Japanese dictionary at the library and write memos too.",
                            "correct",
                            "t11",
                            feedback="Action location で + を + additive も.",
                        ),
                        chat_opt(
                            "o3",
                            "はい、図書館にノートを勉強します。",
                            "Wrong particle and verb.",
                            "wrong",
                            feedback="Use で for the study location (図書館で) and 読みます/書きます for notebooks.",
                        ),
                    ],
                ),
                "t10_train": chat_turn(
                    [
                        chat_msg("駅から図書館まで、どのくらいかかりますか。", "How long does it take from the station to the library?"),
                    ],
                    prompt="Tell Maria the walking time from the station:",
                    options=[
                        chat_opt(
                            "o1",
                            "駅から図書館まで歩いて十分かかります。",
                            "It takes 10 minutes walking from the station to the library.",
                            "correct",
                            "t11",
                            feedback="Full から〜まで + 歩いて + かかります.",
                        ),
                        chat_opt(
                            "o2",
                            "五分くらいかかります。十分はかかりません。",
                            "It takes about 5 minutes. It doesn't take 10 minutes.",
                            "correct",
                            "t11",
                            feedback="Clean affirmative/negative duration contrast.",
                        ),
                        chat_opt(
                            "o3",
                            "駅まで図書館から歩いて十分です。",
                            "Swapped から and まで.",
                            "wrong",
                            feedback="Origin takes から (駅から) and terminus takes まで (図書館まで).",
                        ),
                    ],
                ),
                "t11": chat_turn(
                    [
                        chat_msg("今、何時ですか。あ、二時ですね！メモに書きます。ありがとうございます！", "I'll write the schedule in my memo! Thank you!"),
                    ],
                    prompt="Confirm the appointment and say goodbye:",
                    options=[
                        chat_opt(
                            "o1",
                            "はい、また今週、図書館でマリアさんに会います！",
                            "Yes, I'll meet you at the library this week, Maria!",
                            "correct",
                            "end_a",
                            branch_label="Confirm meetup",
                            feedback="No に after 今週; action site で + person に + 会います.",
                        ),
                        chat_opt(
                            "o2",
                            "こちらこそ！午後二時に図書館の前ですね！",
                            "Likewise! 2:00 PM in front of the library!",
                            "correct",
                            "end_b",
                            branch_label="Confirm time",
                            feedback="Exact 午後 + に + の前.",
                        ),
                        chat_opt(
                            "o3",
                            "午後二時で図書館に会います。",
                            "Swapped に and で.",
                            "wrong",
                            feedback="Use に for time (二時に) and で for location (図書館で).",
                        ),
                    ],
                ),
                "end_a": chat_turn(
                    [
                        chat_msg("はい！図書館の前で会います！", "Yes! See you in front of the library!"),
                    ],
                    is_end=True,
                    end_summary="You scheduled a complete library study session with weekday に, 今週/来週 (no に), 午前/午後, and から〜まで.",
                ),
                "end_b": chat_turn(
                    [
                        chat_msg("はい！ありがとうございます！", "Yes! Thank you!"),
                    ],
                    is_end=True,
                    end_summary="Clean appointment wrap-up combining exact times, transit durations, and に会います.",
                ),
            },
        ),
        # ------------------------------------------------------------------
        # CHAT-N5-30-03: Checking Shop & Bank Opening Hours and Closed Days
        # ------------------------------------------------------------------
        _chat(
            "CHAT-N5-30-03",
            "Checking Shop & Bank Opening Hours and Closed Days",
            "Your friend Yuki needs to visit the bank, a cafe, and the neighborhood shop, and asks you about their hours and closed days.",
            "Yuki",
            "Y",
            "Friend",
            {
                "t1": chat_turn(
                    [
                        chat_msg("こんにちは！駅の近くの銀行は、何時から何時までですか。", "Hello! What are the hours for the bank near the station?"),
                    ],
                    prompt="Tell Yuki the bank's opening hours:",
                    options=[
                        chat_opt(
                            "o1",
                            "午前九時から午後三時までです。",
                            "From 9:00 AM to 3:00 PM.",
                            "correct",
                            "t2_am",
                            branch_label="9 AM - 3 PM",
                            feedback="Exact 午前/午後 + から〜まで range.",
                        ),
                        chat_opt(
                            "o2",
                            "九時から三時半までです。",
                            "From 9:00 to 3:30.",
                            "correct",
                            "t2_half",
                            branch_label="9:00 - 3:30",
                            feedback="Clean 半 + から〜まで range.",
                        ),
                        chat_opt(
                            "o3",
                            "午前九時まで午後三時からですよ。",
                            "Swapped から and まで.",
                            "wrong",
                            feedback="Put から on the opening time and まで on the closing time.",
                        ),
                    ],
                ),
                "t2_am": chat_turn(
                    [
                        chat_msg("午前九時からですね！今、何時ですか。", "From 9:00 AM! What time is it now?"),
                    ],
                    prompt="Tell Yuki the current time:",
                    options=[
                        chat_opt(
                            "o1",
                            "今、午前八時四十五分です。",
                            "It's 8:45 AM right now.",
                            "correct",
                            "t3",
                            feedback="Accurate 午前 + minute readout with 今.",
                        ),
                        chat_opt(
                            "o2",
                            "今、午後二時五十分です。",
                            "It's 2:50 PM right now.",
                            "correct",
                            "t3",
                            feedback="Clean 午後 + minute readout with 今.",
                        ),
                        chat_opt(
                            "o3",
                            "今、八時四十五分にです。",
                            "Inserts に before です.",
                            "wrong",
                            feedback="Do not add に before です when stating the current time.",
                        ),
                    ],
                ),
                "t2_half": chat_turn(
                    [
                        chat_msg("三時半までですね！銀行は、昼休みがありますか。", "Until 3:30! Does the bank have a lunch break?"),
                    ],
                    prompt="Answer whether there is a lunch break:",
                    options=[
                        chat_opt(
                            "o1",
                            "はい、昼の十二時から一時まで休みです。",
                            "Yes, it's closed for break from 12:00 to 1:00 noon.",
                            "correct",
                            "t3",
                            feedback="Clean 昼の + から〜まで + 休みです.",
                        ),
                        chat_opt(
                            "o2",
                            "いいえ、昼休みはありません。三時半までです。",
                            "No, there's no lunch break. It's open until 3:30.",
                            "correct",
                            "t3",
                            feedback="Clean negative ありません + までです.",
                        ),
                        chat_opt(
                            "o3",
                            "いいえ、昼休みはいません。",
                            "Uses いません for a lunch break.",
                            "wrong",
                            feedback="昼休み (lunch break) is inanimate — use ありません, not いません.",
                        ),
                    ],
                ),
                "t3": chat_turn(
                    [
                        chat_msg("なるほど。銀行は、何曜日が休みですか。", "I see. What days is the bank closed?"),
                    ],
                    prompt="Tell Yuki the bank's closed days:",
                    options=[
                        chat_opt(
                            "o1",
                            "土曜日と日曜日が休みです。",
                            "It's closed on Saturday and Sunday.",
                            "correct",
                            "t4",
                            feedback="Clean と pairing + が + 休みです.",
                        ),
                        chat_opt(
                            "o2",
                            "月曜日から金曜日までです。土曜日と日曜日は休みです。",
                            "From Monday to Friday. Saturday and Sunday are off.",
                            "correct",
                            "t4",
                            feedback="Great pairing of から〜まで and contrastive は休みです.",
                        ),
                        chat_opt(
                            "o3",
                            "土曜日と日曜日で休みです。",
                            "Uses で instead of が/は before 休みです.",
                            "wrong",
                            feedback="Use が or は before 休みです: 土曜日と日曜日は休みです.",
                        ),
                    ],
                ),
                "t4": chat_turn(
                    [
                        chat_msg("そうですか！隣のカフェは、毎日何時からですか。", "I see! What time does the cafe next door open every day?"),
                    ],
                    prompt="Tell Yuki the cafe's daily hours:",
                    options=[
                        chat_opt(
                            "o1",
                            "毎朝、七時から夜の九時までです。",
                            "Every morning, from 7:00 until 9:00 at night.",
                            "correct",
                            "t5",
                            feedback="No に after 毎朝; clean から〜まで.",
                        ),
                        chat_opt(
                            "o2",
                            "午前八時から午後八時までです。",
                            "From 8:00 AM until 8:00 PM.",
                            "correct",
                            "t5",
                            feedback="Clear 午前/午後 contrast with から〜まで.",
                        ),
                        chat_opt(
                            "o3",
                            "毎朝に、七時から九時までです。",
                            "Adds に after 毎朝.",
                            "wrong",
                            feedback="Relative time words like 毎朝・毎日 take NO に!",
                        ),
                    ],
                ),
                "t5": chat_turn(
                    [
                        chat_msg("カフェは、水曜日が休みですか。", "Is the cafe closed on Wednesday?"),
                    ],
                    prompt="Tell Yuki whether the cafe is closed on Wednesday or Tuesday:",
                    options=[
                        chat_opt(
                            "o1",
                            "いいえ、水曜日ではありません。火曜日が休みです。",
                            "No, not Wednesday. It's closed on Tuesday.",
                            "correct",
                            "t6_tue",
                            branch_label="Closed Tuesday",
                            feedback="Clean denial + right weekday.",
                        ),
                        chat_opt(
                            "o2",
                            "はい、毎週水曜日が休みです。",
                            "Yes, it's closed every Wednesday.",
                            "correct",
                            "t6_wed",
                            branch_label="Closed Wednesday",
                            feedback="Clean 毎週 + weekday.",
                        ),
                        chat_opt(
                            "o3",
                            "いいえ、水曜日は休みです。",
                            "Contradicts いいえ with affirmative 休みです.",
                            "wrong",
                            feedback="Match いいえ with a denial (休みではありません) or a different day.",
                        ),
                    ],
                ),
                "t6_tue": chat_turn(
                    [
                        chat_msg("火曜日が休みですか！今日は火曜日じゃありませんね。", "Closed Tuesday! Today isn't Tuesday."),
                        chat_msg("明日の水曜日は、カフェでコーヒーを飲みますか。", "Will we drink coffee at the cafe tomorrow, Wednesday?"),
                    ],
                    prompt="Agree or suggest a time tomorrow:",
                    options=[
                        chat_opt(
                            "o1",
                            "はい、明日、午後三時にカフェへ行きます。",
                            "Yes, let's go to the cafe at 3:00 PM tomorrow.",
                            "correct",
                            "t7",
                            feedback="No に after 明日; clock time に + へ.",
                        ),
                        chat_opt(
                            "o2",
                            "はい、午後の二時半に会います。",
                            "Yes, let's meet at 2:30 in the afternoon.",
                            "correct",
                            "t7",
                            feedback="Exact 午後 + clock time に + 会います.",
                        ),
                        chat_opt(
                            "o3",
                            "はい、明日に、三時でカフェへ行きます。",
                            "Wrong particles on both time words.",
                            "wrong",
                            feedback="Drop に after 明日 and use に (not で) on 三時.",
                        ),
                    ],
                ),
                "t6_wed": chat_turn(
                    [
                        chat_msg("水曜日が休みですか！じゃあ、木曜日はどうですか。", "Closed Wednesday! Then how about Thursday?"),
                    ],
                    prompt="Confirm Thursday at the cafe:",
                    options=[
                        chat_opt(
                            "o1",
                            "はい、木曜日は休みではありません。行きます！",
                            "Yes, it's not closed Thursday. Let's go!",
                            "correct",
                            "t7",
                            feedback="Clean negative ではありません + affirmative 行きます.",
                        ),
                        chat_opt(
                            "o2",
                            "はい、木曜日の午前十時に会いますか。",
                            "Yes, shall we meet at 10:00 AM Thursday?",
                            "correct",
                            "t7",
                            feedback="Clean possessive の + 午前十時に + 会います.",
                        ),
                        chat_opt(
                            "o3",
                            "はい、木曜日の午前十時で会います。",
                            "Uses で instead of に on clock time.",
                            "wrong",
                            feedback="Clock times take に (十時に), never で.",
                        ),
                    ],
                ),
                "t7": chat_turn(
                    [
                        chat_msg("あ、コンビニも休みがありますか。", "Oh, does the convenience store also have a closed day?"),
                    ],
                    prompt="Tell Yuki that the convenience store is open every day:",
                    options=[
                        chat_opt(
                            "o1",
                            "いいえ、休みはありません。毎日です。",
                            "No, there's no closed day. It's every day.",
                            "correct",
                            "t8",
                            feedback="Inanimate negation ありません + relative 毎日.",
                        ),
                        chat_opt(
                            "o2",
                            "いいえ、月曜日から日曜日まで休みはありません。",
                            "No, from Monday to Sunday there's no closed day.",
                            "correct",
                            "t8",
                            feedback="Clean から〜まで span across the whole week.",
                        ),
                        chat_opt(
                            "o3",
                            "いいえ、毎日に休みはありません。",
                            "Adds に after 毎日.",
                            "wrong",
                            feedback="Relative time word 毎日 takes NO に!",
                        ),
                    ],
                ),
                "t8": chat_turn(
                    [
                        chat_msg("すごい！パンの店は何時までですか。", "Nice! Until what time is the bread shop?"),
                    ],
                    prompt="Give the bread shop's closing time:",
                    options=[
                        chat_opt(
                            "o1",
                            "午後六時までです。夜は休みです。",
                            "Until 6:00 PM. It's closed at night.",
                            "correct",
                            "t9",
                            feedback="Clean 午後 + まで + 夜は休みです.",
                        ),
                        chat_opt(
                            "o2",
                            "午前十時から午後七時までです。",
                            "From 10:00 AM until 7:00 PM.",
                            "correct",
                            "t9",
                            feedback="Clear から〜まで window.",
                        ),
                        chat_opt(
                            "o3",
                            "午後六時から夜にです。",
                            "Uses から instead of まで and に before です.",
                            "wrong",
                            feedback="Use まで for 'until' and drop に before です: 午後六時までです.",
                        ),
                    ],
                ),
                "t9": chat_turn(
                    [
                        chat_msg("じゃあ、ユキは銀行の後、パンの店へ行きます。何時ごろがいいですか。", "Okay, after the bank I'll go to the bread shop. What time is good?"),
                    ],
                    prompt="Suggest a time to stop by the bread shop:",
                    options=[
                        chat_opt(
                            "o1",
                            "午後四時にパンを買います。",
                            "Buy bread at 4:00 PM.",
                            "correct",
                            "t10_four",
                            branch_label="4:00 PM",
                            feedback="Clock time に + object を + 買います.",
                        ),
                        chat_opt(
                            "o2",
                            "午後二時ごろに行きます。",
                            "Go around 2:00 PM.",
                            "correct",
                            "t10_two",
                            branch_label="2:00 PM",
                            feedback="Natural 午後 + ごろ + 行きます.",
                        ),
                        chat_opt(
                            "o3",
                            "夜の十時にパンを買います。",
                            "Suggests 10:00 PM after closing.",
                            "wrong",
                            feedback="The bread shop closes at 6:00 or 7:00 PM! Suggest an afternoon time.",
                        ),
                    ],
                ),
                "t10_four": chat_turn(
                    [
                        chat_msg("午後四時ですね！銀行は三時半までですね。", "4:00 PM! Right, the bank is until 3:30."),
                        chat_msg("銀行からパンの店まで、どのくらいかかりますか。", "How long does it take from the bank to the bread shop?"),
                    ],
                    prompt="Give the short walking time between them:",
                    options=[
                        chat_opt(
                            "o1",
                            "歩いて五分かかりません。隣です。",
                            "It takes less than 5 minutes on foot. It's next door.",
                            "correct",
                            "t11",
                            feedback="歩いて (no で) + negative かかりません.",
                        ),
                        chat_opt(
                            "o2",
                            "銀行の隣にあります。歩いて二分です。",
                            "It's next to the bank. It's 2 minutes on foot.",
                            "correct",
                            "t11",
                            feedback="Clean の隣に + 歩いて.",
                        ),
                        chat_opt(
                            "o3",
                            "歩いてで五分です。",
                            "Adds で after 歩いて.",
                            "wrong",
                            feedback="Never add で after 歩いて!",
                        ),
                    ],
                ),
                "t10_two": chat_turn(
                    [
                        chat_msg("午後二時ごろですね！銀行もパンの店も休みではありません。", "Around 2:00 PM! Neither the bank nor the bread shop is closed."),
                        chat_msg("駅から銀行までバスですか。", "Is it a bus from the station to the bank?"),
                    ],
                    prompt="Tell Yuki how to reach the bank from the station:",
                    options=[
                        chat_opt(
                            "o1",
                            "いいえ、歩いて行きます。駅の前にあります。",
                            "No, walk there. It's in front of the station.",
                            "correct",
                            "t11",
                            feedback="歩いて (no で) + 駅の前にあります.",
                        ),
                        chat_opt(
                            "o2",
                            "いいえ、五分です。バスで行きません。",
                            "No, it's 5 minutes. Don't take the bus.",
                            "correct",
                            "t11",
                            feedback="Clean negative vehicle で.",
                        ),
                        chat_opt(
                            "o3",
                            "いいえ、駅の前にバスであります。",
                            "Uses で with あります.",
                            "wrong",
                            feedback="Existence あります always takes に, not で.",
                        ),
                    ],
                ),
                "t11": chat_turn(
                    [
                        chat_msg("メモに書きます！本当にありがとうございます！", "I'll write it in a memo! Thank you so much!"),
                    ],
                    prompt="Wrap up the hours check warmly:",
                    options=[
                        chat_opt(
                            "o1",
                            "どういたしまして！またカフェで話します！",
                            "You're welcome! We'll talk at the cafe again!",
                            "correct",
                            "end_a",
                            branch_label="See you at cafe",
                            feedback="Clean action location で + 話します.",
                        ),
                        chat_opt(
                            "o2",
                            "こちらこそ！銀行と店の時間、メモですね！",
                            "Likewise! Glad you have the bank and shop hours noted!",
                            "correct",
                            "end_b",
                            branch_label="Confirm memo",
                            feedback="Ties neatly back to the conversation topic.",
                        ),
                        chat_opt(
                            "o3",
                            "銀行は毎日休みです。",
                            "Contradicts everything you told Yuki.",
                            "wrong",
                            feedback="Close politely and consistently with the schedule you shared!",
                        ),
                    ],
                ),
                "end_a": chat_turn(
                    [
                        chat_msg("はい！またね！", "Yes! See you!"),
                    ],
                    is_end=True,
                    end_summary="You checked bank, cafe, and shop opening hours and closed days using から〜まで, 午前/午後, and weekdays.",
                ),
                "end_b": chat_turn(
                    [
                        chat_msg("はい！ありがとうございます！", "Yes! Thank you!"),
                    ],
                    is_end=True,
                    end_summary="Natural wrap-up contrasting 休みです, ありません, and relative time words without に.",
                ),
            },
        ),
        # ------------------------------------------------------------------
        # CHAT-N5-30-04: Sorting Out a Calendar Mix-Up Across the Week
        # ------------------------------------------------------------------
        _chat(
            "CHAT-N5-30-04",
            "Sorting Out a Calendar Mix-Up Across the Week",
            "Colleague Tom thinks you are meeting on the wrong day and week. Sort out 先週, 今週, 来週, 昨日, 今日, 明日, and weekdays together.",
            "Tom",
            "T",
            "Colleague",
            {
                "t1": chat_turn(
                    [
                        chat_msg("こんにちは！スミスさん、今日は水曜日ですね。", "Hello! Smith, today is Wednesday, right?"),
                    ],
                    prompt="Correct Tom politely about what day today is:",
                    options=[
                        chat_opt(
                            "o1",
                            "いいえ、違います。今日は木曜日です。",
                            "No, that's wrong. Today is Thursday.",
                            "correct",
                            "t2_thu",
                            branch_label="Thursday",
                            feedback="Clean 違います + relative 今日 (no に).",
                        ),
                        chat_opt(
                            "o2",
                            "いいえ、水曜日ではありません。今日は火曜日です。",
                            "No, it's not Wednesday. Today is Tuesday.",
                            "correct",
                            "t2_tue",
                            branch_label="Tuesday",
                            feedback="Clear negative denial + right day.",
                        ),
                        chat_opt(
                            "o3",
                            "いいえ、今日に水曜日ではありません。",
                            "Adds に after 今日.",
                            "wrong",
                            feedback="Relative time words like 今日 never take に!",
                        ),
                    ],
                ),
                "t2_thu": chat_turn(
                    [
                        chat_msg("えっ、本当ですか！じゃあ、昨日は水曜日ですか。", "Oh, really! Then yesterday was Wednesday?"),
                    ],
                    prompt="Confirm yesterday and tomorrow:",
                    options=[
                        chat_opt(
                            "o1",
                            "はい、昨日は水曜日、明日は金曜日です。",
                            "Yes, yesterday is Wednesday and tomorrow is Friday.",
                            "correct",
                            "t3",
                            feedback="Clean relative time words 昨日・明日 with no に.",
                        ),
                        chat_opt(
                            "o2",
                            "はい、そうです。水曜日です。",
                            "Yes, that's right. Wednesday.",
                            "correct",
                            "t3",
                            feedback="Short, natural confirmation.",
                        ),
                        chat_opt(
                            "o3",
                            "いいえ、昨日は月曜日です。",
                            "Math mismatch for Thursday.",
                            "wrong",
                            feedback="If today is Thursday (木曜日), yesterday is Wednesday (水曜日)!",
                        ),
                    ],
                ),
                "t2_tue": chat_turn(
                    [
                        chat_msg("本当ですか！じゃあ、明日は水曜日ですね。", "Really! Then tomorrow is Wednesday."),
                    ],
                    prompt="Confirm tomorrow and yesterday:",
                    options=[
                        chat_opt(
                            "o1",
                            "はい、明日は水曜日です。昨日は月曜日です。",
                            "Yes, tomorrow is Wednesday. Yesterday is Monday.",
                            "correct",
                            "t3",
                            feedback="Clean calendar alignment with 昨日/明日 (no に).",
                        ),
                        chat_opt(
                            "o2",
                            "はい、そうです！明日は水曜日です。",
                            "Yes, that's right! Tomorrow is Wednesday.",
                            "correct",
                            "t3",
                            feedback="Concise confirmation.",
                        ),
                        chat_opt(
                            "o3",
                            "はい、明日に水曜日です。",
                            "Adds に after 明日.",
                            "wrong",
                            feedback="Drop に after 明日!",
                        ),
                    ],
                ),
                "t3": chat_turn(
                    [
                        chat_msg("ああ、すみません！田中さんに会います。", "Oh, sorry! I'm meeting Tanaka-san."),
                        chat_msg("田中さんに会うのは、今週の金曜日ですか。来週の金曜日ですか。", "Is the meeting with Tanaka this Friday or next Friday?"),
                    ],
                    prompt="Clarify whether the meeting is this week or next week:",
                    options=[
                        chat_opt(
                            "o1",
                            "今週の金曜日ではありません。来週の金曜日です。",
                            "Not this Friday. It's next Friday.",
                            "correct",
                            "t4",
                            feedback="Sharp contrast between 今週の and 来週の.",
                        ),
                        chat_opt(
                            "o2",
                            "いいえ、来週の金曜日です。",
                            "No, it's next Friday.",
                            "correct",
                            "t4",
                            feedback="Concise correction using 来週の.",
                        ),
                        chat_opt(
                            "o3",
                            "来週に金曜日で会います。",
                            "Adds に after 来週 and uses で on weekday.",
                            "wrong",
                            feedback="来週 takes NO に, and weekdays take に (not で).",
                        ),
                    ],
                ),
                "t4": chat_turn(
                    [
                        chat_msg("来週ですか！先週のメモは、間違いですね。", "Next week! My memo from last week is a mistake."),
                        chat_msg("来週の金曜日、午前ですか。午後ですか。", "Next Friday, AM or PM?"),
                    ],
                    prompt="Confirm AM or PM and the hour:",
                    options=[
                        chat_opt(
                            "o1",
                            "午後三時です。午前ではありません。",
                            "It's 3:00 PM. Not AM.",
                            "correct",
                            "t5",
                            feedback="Clear 午後/午前 contrast.",
                        ),
                        chat_opt(
                            "o2",
                            "午前十時半です。",
                            "It's 10:30 AM.",
                            "correct",
                            "t5",
                            feedback="Accurate 午前 + 半.",
                        ),
                        chat_opt(
                            "o3",
                            "午前午後三時です。",
                            "Puts both 午前 and 午後 together.",
                            "wrong",
                            feedback="Use either 午前 (AM) OR 午後 (PM), never both.",
                        ),
                    ],
                ),
                "t5": chat_turn(
                    [
                        chat_msg("ああ、ありがとうございます！どこで会いますか。", "Thank you! Where do we meet?"),
                    ],
                    prompt="Clarify whether it's at the company office or the station cafe:",
                    options=[
                        chat_opt(
                            "o1",
                            "会社ではありません。駅の前のカフェです。",
                            "Not the company. It's the cafe in front of the station.",
                            "correct",
                            "t6_cafe",
                            branch_label="Station cafe",
                            feedback="Clean denial + の前 + です.",
                        ),
                        chat_opt(
                            "o2",
                            "会社で会います。会社の部屋です。",
                            "We meet at the company. In the company room.",
                            "correct",
                            "t6_office",
                            branch_label="Company office",
                            feedback="Action location で + 会います.",
                        ),
                        chat_opt(
                            "o3",
                            "会社に会います。",
                            "Uses に instead of で for the meeting place.",
                            "wrong",
                            feedback="With 会います, mark the PLACE with で (会社で) and the PERSON with に.",
                        ),
                    ],
                ),
                "t6_cafe": chat_turn(
                    [
                        chat_msg("カフェですか！何時から何時までですか。", "The cafe! From what time until what time?"),
                    ],
                    prompt="Give the time window for the meeting:",
                    options=[
                        chat_opt(
                            "o1",
                            "三時から四時半までです。",
                            "From 3:00 until 4:30.",
                            "correct",
                            "t7",
                            feedback="Clean から〜まで span.",
                        ),
                        chat_opt(
                            "o2",
                            "十時半から十二時までです。",
                            "From 10:30 until 12:00.",
                            "correct",
                            "t7",
                            feedback="Exact 半 + から〜まで.",
                        ),
                        chat_opt(
                            "o3",
                            "三時まで四時半からです。",
                            "Swapped から and まで.",
                            "wrong",
                            feedback="Put から on the start time and まで on the end time.",
                        ),
                    ],
                ),
                "t6_office": chat_turn(
                    [
                        chat_msg("会社の部屋ですね！その部屋に机と椅子はありますか。", "The company room! Are there a desk and chairs in that room?"),
                    ],
                    prompt="Confirm what's in the meeting room:",
                    options=[
                        chat_opt(
                            "o1",
                            "はい、机と椅子があります。時計もあります。",
                            "Yes, there is a desk and chairs. There's a clock too.",
                            "correct",
                            "t7",
                            feedback="Clean と + が/も あります.",
                        ),
                        chat_opt(
                            "o2",
                            "はい、その部屋の中に机と椅子があります。",
                            "Yes, inside that room there are a desk and chairs.",
                            "correct",
                            "t7",
                            feedback="Accurate の中に + あります.",
                        ),
                        chat_opt(
                            "o3",
                            "はい、その部屋で机があります。",
                            "Uses で instead of に with あります.",
                            "wrong",
                            feedback="Existence あります always uses に, never で.",
                        ),
                    ],
                ),
                "t7": chat_turn(
                    [
                        chat_msg("なるほど。田中さんにもメールを書きますか。", "I see. Should I write an email to Tanaka-san too?"),
                    ],
                    prompt="Tell Tom whether to write an email or call by phone:",
                    options=[
                        chat_opt(
                            "o1",
                            "はい、日本語でメールを書きます。",
                            "Yes, write an email in Japanese.",
                            "correct",
                            "t8",
                            feedback="Language で + object を + 書きます.",
                        ),
                        chat_opt(
                            "o2",
                            "はい、メールを書きます。電話でも話します。",
                            "Yes, write an email. Talk by phone too.",
                            "correct",
                            "t8",
                            feedback="Clean pairing of を and medium で.",
                        ),
                        chat_opt(
                            "o3",
                            "はい、日本語をメールで書きます。",
                            "Swapped を and で.",
                            "wrong",
                            feedback="Mark the language with で and the object with を: 日本語でメールを書きます.",
                        ),
                    ],
                ),
                "t8": chat_turn(
                    [
                        chat_msg("トムのメモ、先週のメモに間違いがあります。", "Tom's memo from last week has a mistake."),
                        chat_msg("今、何曜日が会社は休みですか。", "What day is the company closed?"),
                    ],
                    prompt="Clarify the company's closed days:",
                    options=[
                        chat_opt(
                            "o1",
                            "土曜日と日曜日が休みです。月曜日から金曜日まで働きます。",
                            "Saturday and Sunday are off. We work Monday to Friday.",
                            "correct",
                            "t9",
                            feedback="Clean weekday range から〜まで + 働きます.",
                        ),
                        chat_opt(
                            "o2",
                            "日曜日は休みです。木曜日は休みではありません。",
                            "Sunday is off. Thursday is not off.",
                            "correct",
                            "t9",
                            feedback="Accurate contrast with ではありません.",
                        ),
                        chat_opt(
                            "o3",
                            "月曜日に金曜日まで働きます。",
                            "Uses に instead of から for start day.",
                            "wrong",
                            feedback="To give a range, use から (月曜日から) and まで (金曜日まで).",
                        ),
                    ],
                ),
                "t9": chat_turn(
                    [
                        chat_msg("ありがとうございます！あ、今週の土曜日、会社へ行きますか。", "Thank you! Oh, do you go to the company this Saturday?"),
                    ],
                    prompt="Clarify your plan for this Saturday:",
                    options=[
                        chat_opt(
                            "o1",
                            "いいえ、今週の土曜日は行きません。家にいます。",
                            "No, I won't go this Saturday. I'll be at home.",
                            "correct",
                            "t10_home",
                            branch_label="Stay home",
                            feedback="No に after 今週; clean negative + animate います.",
                        ),
                        chat_opt(
                            "o2",
                            "いいえ、友達と図書館へ行きます。休みです。",
                            "No, I'm going to the library with a friend. It's a day off.",
                            "correct",
                            "t10_lib",
                            branch_label="Library",
                            feedback="Accompaniment と + destination へ + 行きます.",
                        ),
                        chat_opt(
                            "o3",
                            "いいえ、今週の土曜日は会社へ行きます。",
                            "Contradicts いいえ with affirmative 行きます.",
                            "wrong",
                            feedback="Match いいえ with negative 行きません.",
                        ),
                    ],
                ),
                "t10_home": chat_turn(
                    [
                        chat_msg("そうですね！土曜日は休みですね。", "Right! Saturday is a day off."),
                        chat_msg("日曜日は家族と公園へ行きますか。", "Will you go to the park with your family on Sunday?"),
                    ],
                    prompt="Confirm your Sunday plan:",
                    options=[
                        chat_opt(
                            "o1",
                            "はい、日曜日に家族と行きます。",
                            "Yes, I'm going with my family on Sunday.",
                            "correct",
                            "t11",
                            feedback="Weekday に + accompaniment と + 行きます.",
                        ),
                        chat_opt(
                            "o2",
                            "いいえ、日曜日は家で本を読みます。",
                            "No, on Sunday I'll read books at home.",
                            "correct",
                            "t11",
                            feedback="Action location で + を + 読みます.",
                        ),
                        chat_opt(
                            "o3",
                            "はい、日曜日に家族で行きます。",
                            "Uses で instead of と for family.",
                            "wrong",
                            feedback="Accompaniment with people uses と (家族と), not で.",
                        ),
                    ],
                ),
                "t10_lib": chat_turn(
                    [
                        chat_msg("図書館ですか！日曜日は何時に起きますか。", "The library! What time do you wake up on Sunday?"),
                    ],
                    prompt="Tell Tom your Sunday wake-up time:",
                    options=[
                        chat_opt(
                            "o1",
                            "日曜日は八時半に起きます。",
                            "On Sunday I wake up at 8:30.",
                            "correct",
                            "t11",
                            feedback="Contrastive は + clock time に + 起きます.",
                        ),
                        chat_opt(
                            "o2",
                            "九時ごろに起きます。毎日は七時です。",
                            "I wake up around 9:00. Every day it's 7:00.",
                            "correct",
                            "t11",
                            feedback="Sharp contrast with 毎日 (no に).",
                        ),
                        chat_opt(
                            "o3",
                            "日曜日は八時半で起きます。",
                            "Uses で instead of に on clock time.",
                            "wrong",
                            feedback="Clock times take に (八時半に), never で.",
                        ),
                    ],
                ),
                "t11": chat_turn(
                    [
                        chat_msg("これで間違いはありませんね！来週の金曜日、ありがとうございます！", "No mistakes now! Thanks for clarifying next Friday!"),
                    ],
                    prompt="Close the chat with Tom politely:",
                    options=[
                        chat_opt(
                            "o1",
                            "はい、来週の金曜日に田中さんに会います！",
                            "Yes, next Friday we'll meet Tanaka-san!",
                            "correct",
                            "end_a",
                            branch_label="Confirm Tanaka",
                            feedback="Accurate weekday に + person に + 会います.",
                        ),
                        chat_opt(
                            "o2",
                            "どういたしまして！また来週、話します！",
                            "You're welcome! We'll talk again next week!",
                            "correct",
                            "end_b",
                            branch_label="See you next week",
                            feedback="No に after 来週 — clean polite closing.",
                        ),
                        chat_opt(
                            "o3",
                            "はい、来週に会社は休みです。",
                            "Adds に after 来週 and contradicts the plan.",
                            "wrong",
                            feedback="Drop に after 来週 and close cleanly!",
                        ),
                    ],
                ),
                "end_a": chat_turn(
                    [
                        chat_msg("はい！本当にありがとうございます！", "Yes! Thank you so much!"),
                    ],
                    is_end=True,
                    end_summary="You fixed a week-wide calendar mix-up using 先週/今週/来週, 昨日/今日/明日, and weekdays accurately.",
                ),
                "end_b": chat_turn(
                    [
                        chat_msg("はい！また来週！", "Yes! See you next week!"),
                    ],
                    is_end=True,
                    end_summary="Natural polite wrap-up separating relative time words (no に) from specific days and clock times (に).",
                ),
            },
        ),
        # ------------------------------------------------------------------
        # CHAT-N5-30-05: Planning a Full Weekly Schedule
        # ------------------------------------------------------------------
        _chat(
            "CHAT-N5-30-05",
            "Planning a Full Weekly Schedule",
            "Your friend Anna asks about your entire week: classes, part-time work days, study blocks, and days off from Monday to Sunday.",
            "Anna",
            "A",
            "Friend",
            {
                "t1": chat_turn(
                    [
                        chat_msg("こんにちは！毎週、何曜日に大学へ行きますか。", "Hello! Every week, which days do you go to university?"),
                    ],
                    prompt="Tell Anna which weekdays you have university:",
                    options=[
                        chat_opt(
                            "o1",
                            "月曜日と水曜日と金曜日に行きます。",
                            "I go on Monday, Wednesday, and Friday.",
                            "correct",
                            "t2_mwf",
                            branch_label="Mon / Wed / Fri",
                            feedback="Clean と list + に + 行きます.",
                        ),
                        chat_opt(
                            "o2",
                            "月曜日から木曜日まで毎日行きます。",
                            "I go every day from Monday to Thursday.",
                            "correct",
                            "t2_mt",
                            branch_label="Mon - Thu",
                            feedback="Exact から〜まで span + 毎日 (no に).",
                        ),
                        chat_opt(
                            "o3",
                            "毎週に月曜日で行きます。",
                            "Adds に after 毎週 and uses で after 月曜日.",
                            "wrong",
                            feedback="Drop に after 毎週, and use に (not で) on weekdays.",
                        ),
                    ],
                ),
                "t2_mwf": chat_turn(
                    [
                        chat_msg("なるほど！火曜日と木曜日は、何をしますか。", "I see! What do you do on Tuesday and Thursday?"),
                    ],
                    prompt="Tell Anna about your part-time job on Tuesday and Thursday:",
                    options=[
                        chat_opt(
                            "o1",
                            "火曜日と木曜日にカフェで働きます。",
                            "I work at a cafe on Tuesday and Thursday.",
                            "correct",
                            "t3",
                            feedback="Weekday に + action location で + 働きます.",
                        ),
                        chat_opt(
                            "o2",
                            "駅の近くのコンビニで働きます。",
                            "I work at the convenience store near the station.",
                            "correct",
                            "t3",
                            feedback="Action location で + 働きます.",
                        ),
                        chat_opt(
                            "o3",
                            "火曜日でカフェに働きます。",
                            "Swapped に and で.",
                            "wrong",
                            feedback="Weekday takes に (火曜日に) and workplace takes で (カフェで).",
                        ),
                    ],
                ),
                "t2_mt": chat_turn(
                    [
                        chat_msg("月曜日から木曜日までですか！金曜日は休みですか。", "Monday to Thursday! Is Friday off?"),
                    ],
                    prompt="Tell Anna whether you work or study on Friday:",
                    options=[
                        chat_opt(
                            "o1",
                            "いいえ、金曜日に店で働きます。",
                            "No, I work at the shop on Friday.",
                            "correct",
                            "t3",
                            feedback="Weekday に + workplace で + 働きます.",
                        ),
                        chat_opt(
                            "o2",
                            "はい、金曜日は大学がありません。図書館で勉強します。",
                            "Yes, I don't have university Friday. I study at the library.",
                            "correct",
                            "t3",
                            feedback="Clean negative ありません + location で.",
                        ),
                        chat_opt(
                            "o3",
                            "はい、金曜日は大学がいません。",
                            "Uses いません for university classes.",
                            "wrong",
                            feedback="大学 (university) is inanimate — use ありません, not いません.",
                        ),
                    ],
                ),
                "t3": chat_turn(
                    [
                        chat_msg("働きますね！何時から何時まで働きますか。", "You work! From what time until what time?"),
                    ],
                    prompt="Give your work shift hours:",
                    options=[
                        chat_opt(
                            "o1",
                            "午後一時から五時まで働きます。",
                            "I work from 1:00 PM to 5:00 PM.",
                            "correct",
                            "t4",
                            feedback="Clean 午後 + から〜まで + 働きます.",
                        ),
                        chat_opt(
                            "o2",
                            "午前九時から昼の一時までです。",
                            "From 9:00 AM to 1:00 PM.",
                            "correct",
                            "t4",
                            feedback="Exact 午前/昼 + から〜まで.",
                        ),
                        chat_opt(
                            "o3",
                            "午後一時まで五時から働きます。",
                            "Swapped から and まで.",
                            "wrong",
                            feedback="Start time takes から and end time takes まで.",
                        ),
                    ],
                ),
                "t4": chat_turn(
                    [
                        chat_msg("そうですか！何曜日に家で勉強しますか。", "I see! Which day do you study at home?"),
                    ],
                    prompt="Tell Anna when you study Japanese:",
                    options=[
                        chat_opt(
                            "o1",
                            "毎日、夜に日本語を勉強します。",
                            "I study Japanese at night every day.",
                            "correct",
                            "t5",
                            feedback="No に after 毎日; clean 夜に + を + 勉強します.",
                        ),
                        chat_opt(
                            "o2",
                            "水曜日の夜と土曜日の午前に勉強します。",
                            "I study Wednesday night and Saturday morning.",
                            "correct",
                            "t5",
                            feedback="Clean possessive の connecting weekday and time of day.",
                        ),
                        chat_opt(
                            "o3",
                            "毎日に、部屋で日本語を勉強します。",
                            "Adds に after 毎日.",
                            "wrong",
                            feedback="Drop に after 毎日!",
                        ),
                    ],
                ),
                "t5": chat_turn(
                    [
                        chat_msg("いいですね！何曜日が休みですか。", "Nice! Which day is your day off?"),
                    ],
                    prompt="Tell Anna which day(s) you take off:",
                    options=[
                        chat_opt(
                            "o1",
                            "日曜日が休みです。どこへも行きません。",
                            "Sunday is my day off. I don't go anywhere.",
                            "correct",
                            "t6_sun",
                            branch_label="Sunday rest",
                            feedback="Clean が + 休みです + どこへも行きません.",
                        ),
                        chat_opt(
                            "o2",
                            "土曜日と日曜日が休みです。",
                            "Saturday and Sunday are my days off.",
                            "correct",
                            "t6_we",
                            branch_label="Sat & Sun off",
                            feedback="Clean と pair + が + 休みです.",
                        ),
                        chat_opt(
                            "o3",
                            "日曜日はどこも行きます。",
                            "Pairs どこも with affirmative 行きます.",
                            "wrong",
                            feedback="どこへも pairs with NEGATIVE 行きません to mean 'nowhere'.",
                        ),
                    ],
                ),
                "t6_sun": chat_turn(
                    [
                        chat_msg("日曜日は家ですね！家で何をしますか。", "Sunday is at home! What do you do at home?"),
                    ],
                    prompt="Tell Anna your relaxing Sunday routine:",
                    options=[
                        chat_opt(
                            "o1",
                            "午前十時に起きます。それからテレビを見ます。",
                            "I wake up at 10:00 AM. Then I watch TV.",
                            "correct",
                            "t7",
                            feedback="Clock time に + 起きます + を + 見ます.",
                        ),
                        chat_opt(
                            "o2",
                            "ラジオを聞きます。日本語の雑誌も読みます。",
                            "I listen to the radio. I read a Japanese magazine too.",
                            "correct",
                            "t7",
                            feedback="Clean を + additive も.",
                        ),
                        chat_opt(
                            "o3",
                            "家の中にラジオを聞きます。",
                            "Uses に instead of で for action location.",
                            "wrong",
                            feedback="Action verbs like 聞きます take で (家で), not に.",
                        ),
                    ],
                ),
                "t6_we": chat_turn(
                    [
                        chat_msg("土曜日と日曜日ですか！土曜日は誰に会いますか。", "Saturday and Sunday! Who do you meet on Saturday?"),
                    ],
                    prompt="Tell Anna who you meet on Saturday:",
                    options=[
                        chat_opt(
                            "o1",
                            "午後に家族とレストランへ行きます。",
                            "In the afternoon I go to a restaurant with my family.",
                            "correct",
                            "t7",
                            feedback="Accompaniment と + destination へ + 行きます.",
                        ),
                        chat_opt(
                            "o2",
                            "駅で友達のケンさんに会います。",
                            "I meet my friend Ken at the station.",
                            "correct",
                            "t7",
                            feedback="Action site で + person に + 会います.",
                        ),
                        chat_opt(
                            "o3",
                            "駅で友達のケンさんを会います。",
                            "Uses を instead of に with 会います.",
                            "wrong",
                            feedback="会います ALWAYS takes に: ケンさんに会います.",
                        ),
                    ],
                ),
                "t7": chat_turn(
                    [
                        chat_msg("なるほど。アンナは月曜日から金曜日まで会社へ行きます。", "I see. I go to the company from Monday to Friday."),
                        chat_msg("私は午前八時に家から出ます。月曜日は何時に起きますか。", "I leave home at 8:00 AM. What time do you wake up on Monday?"),
                    ],
                    prompt="Answer when you wake up on weekdays:",
                    options=[
                        chat_opt(
                            "o1",
                            "月曜日の朝は六時半に起きます。",
                            "On Monday morning I wake up at 6:30.",
                            "correct",
                            "t8",
                            feedback="Clean の + は + clock time に + 起きます.",
                        ),
                        chat_opt(
                            "o2",
                            "毎朝、七時に起きます。",
                            "I wake up at 7:00 every morning.",
                            "correct",
                            "t8",
                            feedback="No に after 毎朝; clock time に before 起きます.",
                        ),
                        chat_opt(
                            "o3",
                            "毎朝に七時で起きます。",
                            "Adds に after 毎朝 and uses で on time.",
                            "wrong",
                            feedback="Drop に after 毎朝 and use に (not で) on 七時.",
                        ),
                    ],
                ),
                "t8": chat_turn(
                    [
                        chat_msg("今週は木曜日も金曜日も休みではありませんね。", "This week neither Thursday nor Friday is a day off."),
                        chat_msg("来週、カフェへ行きますか。", "Next week, shall we go to a cafe?"),
                    ],
                    prompt="Suggest a day and time next week:",
                    options=[
                        chat_opt(
                            "o1",
                            "はい！来週の土曜日の午後はどうですか。",
                            "Yes! How about next Saturday afternoon?",
                            "correct",
                            "t9",
                            feedback="No に after 来週; clean の chain.",
                        ),
                        chat_opt(
                            "o2",
                            "はい！来週の日曜日、午後二時に会いますか。",
                            "Yes! Shall we meet next Sunday at 2:00 PM?",
                            "correct",
                            "t9",
                            feedback="Clean 来週 + clock time に + 会います.",
                        ),
                        chat_opt(
                            "o3",
                            "はい！来週に日曜日で会います。",
                            "Adds に after 来週 and uses で on weekday.",
                            "wrong",
                            feedback="Drop に after 来週, and use に (not で) on 日曜日.",
                        ),
                    ],
                ),
                "t9": chat_turn(
                    [
                        chat_msg("いいですね！何でカフェへ行きますか。", "Nice! How will we go to the cafe?"),
                    ],
                    prompt="Choose your transport to the cafe:",
                    options=[
                        chat_opt(
                            "o1",
                            "電車かバスで行きます。",
                            "I'll go by train or bus.",
                            "correct",
                            "t10_bus",
                            branch_label="Train / bus",
                            feedback="Vehicle で + 行きます.",
                        ),
                        chat_opt(
                            "o2",
                            "家から歩いて行きます。",
                            "I'll walk from home.",
                            "correct",
                            "t10_walk",
                            branch_label="Walk",
                            feedback="Origin から + 歩いて (no で).",
                        ),
                        chat_opt(
                            "o3",
                            "電車に歩いてで行きます。",
                            "Mixes vehicle に and 歩いてで.",
                            "wrong",
                            feedback="Use either 電車で (by train) OR 歩いて (on foot, no で).",
                        ),
                    ],
                ),
                "t10_bus": chat_turn(
                    [
                        chat_msg("いいですね！カフェは何時から何時までですか。", "Nice! What are the cafe's hours?"),
                    ],
                    prompt="Reconfirm the cafe hours:",
                    options=[
                        chat_opt(
                            "o1",
                            "午前九時から午後八時までです。",
                            "From 9:00 AM to 8:00 PM.",
                            "correct",
                            "t11",
                            feedback="Clean 午前/午後 + から〜まで.",
                        ),
                        chat_opt(
                            "o2",
                            "夜の九時までです。",
                            "Until 9:00 at night.",
                            "correct",
                            "t11",
                            feedback="Exact 夜の九時までです.",
                        ),
                        chat_opt(
                            "o3",
                            "午前九時まで午後八時から。",
                            "Swapped から and まで.",
                            "wrong",
                            feedback="Use から on the opening time and まで on the closing time.",
                        ),
                    ],
                ),
                "t10_walk": chat_turn(
                    [
                        chat_msg("歩いてですか！何分かかりますか。", "On foot! How many minutes does it take?"),
                    ],
                    prompt="Give the walking time:",
                    options=[
                        chat_opt(
                            "o1",
                            "歩いて十分かかります。",
                            "It takes 10 minutes on foot.",
                            "correct",
                            "t11",
                            feedback="歩いて (no で) + duration + かかります.",
                        ),
                        chat_opt(
                            "o2",
                            "十五分くらいかかります。",
                            "It takes about 15 minutes.",
                            "correct",
                            "t11",
                            feedback="Clean estimate with くらい + かかります.",
                        ),
                        chat_opt(
                            "o3",
                            "歩いてで十分かかります。",
                            "Adds で after 歩いて.",
                            "wrong",
                            feedback="Never add で after 歩いて!",
                        ),
                    ],
                ),
                "t11": chat_turn(
                    [
                        chat_msg("今週も来週も、いいですね！ありがとうございます！", "Both this week and next week sound great! Thank you!"),
                    ],
                    prompt="Wrap up the weekly planning chat:",
                    options=[
                        chat_opt(
                            "o1",
                            "こちらこそ！来週、カフェでアンナさんに会います！",
                            "Likewise! I'll meet you at the cafe next week, Anna!",
                            "correct",
                            "end_a",
                            branch_label="See you next week",
                            feedback="No に after 来週; place で + person に + 会います.",
                        ),
                        chat_opt(
                            "o2",
                            "ありがとうございます！また明日、話します！",
                            "Thank you! We'll talk again tomorrow!",
                            "correct",
                            "end_b",
                            branch_label="Talk tomorrow",
                            feedback="No に after 明日 — natural polite closing.",
                        ),
                        chat_opt(
                            "o3",
                            "来週にカフェへ行きません。",
                            "Adds に after 来週 and cancels the plan.",
                            "wrong",
                            feedback="Drop に after 来週 and close warmly matching the agreed plan!",
                        ),
                    ],
                ),
                "end_a": chat_turn(
                    [
                        chat_msg("はい！また来週！", "Yes! See you next week!"),
                    ],
                    is_end=True,
                    end_summary="You planned a complete weekly schedule across weekdays, work shifts, study blocks, and days off.",
                ),
                "end_b": chat_turn(
                    [
                        chat_msg("はい！また明日！", "Yes! See you tomorrow!"),
                    ],
                    is_end=True,
                    end_summary="Clean wrap-up reinforcing 来週/今週/明日 (no に) vs weekday/clock time に.",
                ),
            },
        ),
    ]

    return build_conversation_lab_node(
        node_id="N5-NODE-30",
        batch_number=6,
        slug="conversation-milestone-lab-06",
        title="Conversation Lab: Daily Schedules & Appointments",
        display_order=30,
        prerequisites=["N5-NODE-29"],
        pedagogical_focus="5 branching chats synthesizing Nodes 01-29: clock time に, relative time (no に), 午前/午後, から〜まで, and weekdays.",
        grammar_summary={
            "rule_id": "GR-N5-30",
            "name": "Conversation Lab: Daily Schedules & Appointments",
            "syntax_pattern": "[Clock/Day] に [Verb] / 今日・明日・毎日 (zero に) / [T1] から [T2] まで",
            "explanation": "Zero new vocabulary or kanji. 5 branching chats strictly limited to Nodes 01-29.",
            "particle_mechanics": "Reinforces when に is required (specific times & days) vs forbidden (今日, 明日, 昨日, 毎日, 今週).",
        },
        chats=chats,
    )
