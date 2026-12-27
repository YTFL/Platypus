#!/usr/bin/env python3
"""
Extended branching text-message Conversation Labs: N5-NODE-35, 40, and 45.
Each lab has 5 cohesive, single-topic conversations, each 11-12 user turns long
on every valid path, with 3-4 multi-correct branching turns and >=2 endings.
Strictly scoped to kanji, katakana, and grammar unlocked before each lab.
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


def build_lab_35() -> Dict[str, Any]:
    """N5-NODE-35: Shopping, Quantities & Frequency (strictly Nodes 01-34)."""
    chats = [
        # ------------------------------------------------------------------
        # CHAT-N5-35-01: At the Bakery & Cafe (11 user turns, 4 branches, 2 endings)
        # ------------------------------------------------------------------
        _chat(
            "CHAT-N5-35-01",
            "At the Bakery & Cafe",
            "You are ordering bread, sandwiches, and drinks at the bakery counter and checking out.",
            "Shop Clerk",
            "S",
            "Bakery staff",
            {
                "t1": chat_turn(
                    [
                        chat_msg("いらっしゃいませ。", "Welcome."),
                        chat_msg("パンをいくつ買いますか。", "How many pieces of bread are you buying?"),
                    ],
                    prompt="Order two or three pieces of bread politely with ください:",
                    options=[
                        chat_opt("o1", "パンを二つください。", "Two pieces of bread, please.", "correct", "t2a", branch_label="Two", feedback="Native counter 二つ + をください fits bread perfectly."),
                        chat_opt("o2", "パンを三つください。", "Three pieces of bread, please.", "correct", "t2b", branch_label="Three", feedback="Native counter 三つ + をください."),
                        chat_opt("o3", "パンを二人ください。", "Uses people counter 人 for bread.", "wrong", feedback="人 only counts people; use つ counters (一つ・二つ・三つ) for bread."),
                    ],
                ),
                "t2a": chat_turn(
                    [chat_msg("はい、パンが二つですね。六百円です。", "Yes, two pieces of bread. That is 600 yen."), chat_msg("サンドイッチはいかがですか。", "How about a sandwich?")],
                    prompt="Order one sandwich with ください:",
                    options=[
                        chat_opt("o1", "はい、サンドイッチを一つください。", "Yes, one sandwich, please.", "correct", "t3", branch_label="Add sandwich", feedback="Generic counter 一つ works smoothly with をください."),
                        chat_opt("o2", "いいえ、パンだけください。", "No, just the bread, please.", "correct", "t3", branch_label="Only bread", feedback="だけ cleanly expresses 'only' after a noun."),
                        chat_opt("o3", "はい、サンドイッチを一冊ください。", "Uses book counter 冊 for a sandwich.", "wrong", feedback="冊 is for bound books and notebooks; use 一つ for a sandwich."),
                    ],
                ),
                "t2b": chat_turn(
                    [chat_msg("はい、パンが三つですね。九百円です。", "Yes, three pieces of bread. That is 900 yen."), chat_msg("ケーキもいかがですか。", "How about cake too?")],
                    prompt="Say you want one cake, or politely say no thank you:",
                    options=[
                        chat_opt("o1", "はい、ケーキを一つください。", "Yes, one cake, please.", "correct", "t3", branch_label="Add cake", feedback="一つ + をください is natural for cakes."),
                        chat_opt("o2", "いいえ、ケーキはいいです。ありがとうございます。", "No, no cake for me. Thank you.", "correct", "t3", branch_label="Decline politely", feedback="Polite everyday way to decline an add-on at a counter."),
                        chat_opt("o3", "はい、ケーキを一本ください。", "Uses cylindrical counter 本 for cake.", "wrong", feedback="本 counts long cylindrical items like pens; use 一つ for cake."),
                    ],
                ),
                "t3": chat_turn(
                    [chat_msg("わかりました。飲み物は買いますか。", "Got it. Will you buy drinks?")],
                    prompt="Ask how much the coffee is:",
                    options=[
                        chat_opt("o1", "コーヒーはいくらですか。", "How much is the coffee?", "correct", "t4", branch_label="Ask price", feedback="Exact price question pattern: [Item] は いくらですか."),
                        chat_opt("o2", "コーヒーはいくつですか。", "Asks quantity instead of price.", "wrong", feedback="いくつ asks 'how many'; use いくら for money/price."),
                        chat_opt("o3", "コーヒーは何人ですか。", "Asks how many people.", "wrong", feedback="何人 asks for headcount; use いくら to ask the price."),
                    ],
                ),
                "t4": chat_turn(
                    [chat_msg("コーヒーは三百円です。冷たいコーヒーもあります。", "Coffee is 300 yen. We have iced coffee too."), chat_msg("いくつ買いますか。", "How many will you buy?")],
                    prompt="Order two coffees, or one coffee and one juice:",
                    options=[
                        chat_opt("o1", "コーヒーを二つください。", "Two coffees, please.", "correct", "t5a", branch_label="Two coffees", feedback="Clear native counter 二つ + をください."),
                        chat_opt("o2", "コーヒーを一つとジュースを一つください。", "One coffee and one juice, please.", "correct", "t5b", branch_label="Coffee & juice", feedback="Clean exhaustive と joining two counted items."),
                        chat_opt("o3", "コーヒーを二冊ください。", "Uses 冊 for coffee.", "wrong", feedback="冊 is for books; use つ counters here."),
                    ],
                ),
                "t5a": chat_turn(
                    [chat_msg("はい、コーヒーが二つですね。六百円です。", "Yes, two coffees. That is 600 yen."), chat_msg("ミルクはいくついりますか。", "How many milks do you need?")],
                    prompt="Say you only need one (or two):",
                    options=[
                        chat_opt("o1", "一つだけください。", "Only one, please.", "correct", "t6", branch_label="Only one", feedback="だけ attaches directly after the counter 一つ."),
                        chat_opt("o2", "二つください。", "Two, please.", "correct", "t6", branch_label="Two", feedback="Short, polite counter reply."),
                        chat_opt("o3", "一人だけください。", "Uses 人 for milk.", "wrong", feedback="Use 一つ (not 一人) for small items."),
                    ],
                ),
                "t5b": chat_turn(
                    [chat_msg("はい、コーヒー一つとジュース一つですね。", "Yes, one coffee and one juice."), chat_msg("ジュースは三百円です。スプーンやフォークはいりますか。", "Juice is 300 yen. Do you need spoons or forks?")],
                    prompt="Ask for two forks (or say you don't need any):",
                    options=[
                        chat_opt("o1", "フォークを二本ください。", "Two forks, please.", "correct", "t6", branch_label="Counter 本", feedback="Long slender utensils like forks take the counter 本."),
                        chat_opt("o2", "いいえ、だいじょうぶです。", "No, I'm fine.", "correct", "t6", branch_label="No need", feedback="Natural polite refusal at a shop."),
                        chat_opt("o3", "フォークを二枚ください。", "Uses flat counter 枚 for forks.", "wrong", feedback="枚 is for flat thin items like paper or shirts; forks use 本 or つ."),
                    ],
                ),
                "t6": chat_turn(
                    [chat_msg("かみぶくろは一枚二十円です。何枚買いますか。", "A paper bag is 20 yen each. How many sheets/bags?")],
                    prompt="Ask for one paper bag using the flat counter 枚:",
                    options=[
                        chat_opt("o1", "一枚ください。", "One bag, please.", "correct", "t7", branch_label="Counter 枚", feedback="Bags and paper are flat, so 一枚 is exact."),
                        chat_opt("o2", "一冊ください。", "Uses book counter 冊.", "wrong", feedback="Use 枚 for bags and paper, not 冊."),
                        chat_opt("o3", "一台ください。", "Uses machine counter 台.", "wrong", feedback="台 counts machines and vehicles, not bags."),
                    ],
                ),
                "t7": chat_turn(
                    [chat_msg("はい、一枚ですね。ここで食べますか。家で食べますか。", "Yes, one. Will you eat here? Or at home?")],
                    prompt="Tell the clerk you will eat in the cafe OR take it home:",
                    options=[
                        chat_opt("o1", "このカフェで食べます。", "I will eat at this cafe.", "correct", "t8a", branch_label="Eat in cafe", feedback="Location of an action takes で (カフェで食べます)."),
                        chat_opt("o2", "家で食べます。", "I will eat at home.", "correct", "t8b", branch_label="Take home", feedback="Action site で + 食べます."),
                        chat_opt("o3", "このカフェに食べます。", "Uses に instead of で.", "wrong", feedback="Use で (not に) for the place where you eat."),
                    ],
                ),
                "t8a": chat_turn(
                    [chat_msg("わかりました。つくえは三つあります。", "Got it. There are three tables."), chat_msg("おいくつですか。お一人ですか。", "How many people? Just one?")],
                    prompt="Confirm one person (or two people):",
                    options=[
                        chat_opt("o1", "はい、一人です。", "Yes, just one person.", "correct", "t9", branch_label="One person", feedback="一人 (hitori) is the irregular reading for 1 person."),
                        chat_opt("o2", "いいえ、二人です。", "No, two people.", "correct", "t9", branch_label="Two people", feedback="二人 (futari) is the irregular reading for 2 people."),
                        chat_opt("o3", "はい、一つです。", "Uses object counter つ for a person.", "wrong", feedback="Always count people with 人, never つ."),
                    ],
                ),
                "t8b": chat_turn(
                    [chat_msg("わかりました。家までどのくらいかかりますか。", "Got it. How long does it take to your home?")],
                    prompt="Say it takes ten or twenty minutes (no に after duration!):",
                    options=[
                        chat_opt("o1", "十分かかります。", "It takes 10 minutes.", "correct", "t9", branch_label="10 min", feedback="Bare duration takes zero に before かかります."),
                        chat_opt("o2", "二十分かかります。", "It takes 20 minutes.", "correct", "t9", branch_label="20 min", feedback="Clean duration expression with no に."),
                        chat_opt("o3", "十分に歩きます。", "Adds に after duration.", "wrong", feedback="Never add に after a duration like 十分 or 二十分."),
                    ],
                ),
                "t9": chat_turn(
                    [chat_msg("おかいけいは千五百円です。", "Your total is 1,500 yen.")],
                    prompt="Confirm the price of 1,500 yen accurately:",
                    options=[
                        chat_opt("o1", "はい、千五百円ですね。", "Yes, 1,500 yen, right?", "correct", "t10", branch_label="1,500 yen", feedback="Accurate 百/千 number reading with confirmation ね."),
                        chat_opt("o2", "はい、百五十円ですね。", "Says 150 yen instead of 1,500.", "wrong", feedback="千 is 1,000 and 百 is 100 — 千五百円 is 1,500 yen."),
                        chat_opt("o3", "はい、一万五千円ですね。", "Says 15,000 yen.", "wrong", feedback="万 is 10,000; 1,500 yen is 千五百円."),
                    ],
                ),
                "t10": chat_turn(
                    [chat_msg("この店は毎日午前八時から午後七時までです。", "This shop is open every day from 8:00 AM to 7:00 PM."), chat_msg("一週間に何回パンを買いますか。", "How many times a week do you buy bread?")],
                    prompt="Answer how often you buy bread:",
                    options=[
                        chat_opt("o1", "一週間に二回買います。", "I buy bread twice a week.", "correct", "t11a", branch_label="Twice a week", feedback="Exact frequency pattern: [Period] に [N] 回."),
                        chat_opt("o2", "一週間に四回買います。", "I buy bread four times a week.", "correct", "t11b", branch_label="Four times", feedback="Clean frequency pattern with に."),
                        chat_opt("o3", "一週間二回で買います。", "Missing に and wrong で.", "wrong", feedback="Use [Period] に [N] 回 before the verb."),
                    ],
                ),
                "t11a": chat_turn(
                    [chat_msg("ありがとうございます。また来てください。", "Thank you. Please come again."), chat_msg("おねがいします、二千円です。おつりは五百円です。", "Here is your change: 500 yen from 2,000 yen.")],
                    prompt="Thank the clerk for your order and change:",
                    options=[
                        chat_opt("o1", "ありがとうございます。五百円ですね。", "Thank you. 500 yen, got it.", "correct", "end_a", branch_label="Confirm change", feedback="Polite confirmation of the 500-yen change."),
                        chat_opt("o2", "ありがとうございます。また来ます。", "Thank you. I'll come again.", "correct", "end_a", branch_label="Friendly close", feedback="Natural everyday closing to a shop clerk."),
                        chat_opt("o3", "ありがとうございます。五百人ですね。", "Uses 人 instead of 円.", "wrong", feedback="Currency always uses 円 (en), never 人."),
                    ],
                ),
                "t11b": chat_turn(
                    [chat_msg("たくさんありがとうございます！おつりは五百円です。", "Thank you for coming so often! Your change is 500 yen.")],
                    prompt="Thank the clerk warmly to wrap up:",
                    options=[
                        chat_opt("o1", "はい、ありがとうございます。いいお店ですね。", "Yes, thank you. Nice shop!", "correct", "end_b", branch_label="Compliment shop", feedback="Warm, polite closing phrase."),
                        chat_opt("o2", "ありがとうございます。さようなら。", "Thank you. Goodbye.", "correct", "end_b", branch_label="Polite bye", feedback="Simple, respectful checkout goodbye."),
                        chat_opt("o3", "はい、五百円をください。", "Asks the clerk to give 500 yen oddly.", "wrong", feedback="The clerk is already giving your change — just thank them politely!"),
                    ],
                ),
                "end_a": chat_turn(
                    [chat_msg("ありがとうございます！ゆっくりどうぞ。", "Thank you! Please enjoy.")],
                    is_end=True,
                    end_summary="Smooth bakery checkout — you handled native counters, 枚/本, いくら/円, and frequency!",
                ),
                "end_b": chat_turn(
                    [chat_msg("いつもありがとうございます！またどうぞ。", "Thank you as always! See you next time.")],
                    is_end=True,
                    end_summary="Regular customer status unlocked — counters, prices, and frequency mastered!",
                ),
            },
        ),
        # ------------------------------------------------------------------
        # CHAT-N5-35-02: Restaurant Group Reservation (11 user turns, 4 branches, 2 endings)
        # ------------------------------------------------------------------
        _chat(
            "CHAT-N5-35-02",
            "Restaurant Group Reservation",
            "A restaurant staff member texts you to confirm your group's table, arrival, and pre-order.",
            "Staff",
            "R",
            "Restaurant staff",
            {
                "t1": chat_turn(
                    [
                        chat_msg("こんにちは。レストランです。", "Hello. This is the restaurant."),
                        chat_msg("今週の土曜日に来ますか。日曜日に来ますか。", "Are you coming this Saturday or Sunday?"),
                    ],
                    prompt="Confirm the day you are coming:",
                    options=[
                        chat_opt("o1", "土曜日に行きます。", "We are going on Saturday.", "correct", "t2a", branch_label="Saturday", feedback="Specific weekday takes に before 行きます."),
                        chat_opt("o2", "日曜日に行きます。", "We are going on Sunday.", "correct", "t2b", branch_label="Sunday", feedback="Specific weekday takes に before 行きます."),
                        chat_opt("o3", "今週に土曜日で行きます。", "Adds に to 今週 and で to day.", "wrong", feedback="Drop に after 今週 and use に after 土曜日."),
                    ],
                ),
                "t2a": chat_turn(
                    [chat_msg("土曜日ですね。ありがとうございます。", "Saturday, got it. Thank you."), chat_msg("何人ですか。", "How many people?")],
                    prompt="Give the headcount with the people counter 人:",
                    options=[
                        chat_opt("o1", "二人です。", "Two people.", "correct", "t3", branch_label="Two (futari)", feedback="Remember 二人 is read irregularly as 'futari'."),
                        chat_opt("o2", "四人です。", "Four people.", "correct", "t3", branch_label="Four (yonin)", feedback="Four people is 四人 ('yonin')."),
                        chat_opt("o3", "二つです。", "Uses object counter for people.", "wrong", feedback="Always use 人 for counting people."),
                    ],
                ),
                "t2b": chat_turn(
                    [chat_msg("日曜日ですね。ありがとうございます。", "Sunday, got it. Thank you."), chat_msg("何人ですか。", "How many people?")],
                    prompt="Tell the staff how many people are in your group:",
                    options=[
                        chat_opt("o1", "四人です。", "Four people.", "correct", "t3", branch_label="Four (yonin)", feedback="Accurate people counter 四人."),
                        chat_opt("o2", "六人です。", "Six people.", "correct", "t3", branch_label="Six (rokunin)", feedback="Accurate people counter 六人."),
                        chat_opt("o3", "六つです。", "Uses generic counter つ for people.", "wrong", feedback="People always take the counter 人."),
                    ],
                ),
                "t3": chat_turn(
                    [chat_msg("わかりました。子供もいますか。", "Understood. Are there children too?")],
                    prompt="Clarify whether there are children:",
                    options=[
                        chat_opt("o1", "いいえ、子供はいません。おとなだけです。", "No, there are no children. Only adults.", "correct", "t4", branch_label="No children", feedback="Animate existence uses いません, paired with だけ."),
                        chat_opt("o2", "はい、子供が一人います。", "Yes, there is one child.", "correct", "t4", branch_label="One child", feedback="Animate existence います + counter 一人."),
                        chat_opt("o3", "いいえ、子供はありません。", "Uses inanimate ありません for people.", "wrong", feedback="Use いません (not ありません) for children and people!"),
                    ],
                ),
                "t4": chat_turn(
                    [chat_msg("何時に来ますか。", "What time are you coming?")],
                    prompt="Confirm an evening arrival time:",
                    options=[
                        chat_opt("o1", "午後七時に行きます。", "We will go at 7:00 PM.", "correct", "t5a", branch_label="7:00 PM", feedback="Specific clock time takes に."),
                        chat_opt("o2", "午後六時半に行きます。", "We will go at 6:30 PM.", "correct", "t5b", branch_label="6:30 PM", feedback="半 marks half past, followed by に."),
                        chat_opt("o3", "午後七時で行きます。", "Uses で instead of に.", "wrong", feedback="Specific clock times always take に, never で."),
                    ],
                ),
                "t5a": chat_turn(
                    [chat_msg("七時ですね。駅から何で来ますか。", "7:00, got it. How will you come from the station?")],
                    prompt="Say how you'll travel from the station:",
                    options=[
                        chat_opt("o1", "歩いて行きます。", "We will walk.", "correct", "t6", branch_label="Walk", feedback="歩いて naturally means 'on foot' (no で needed!)."),
                        chat_opt("o2", "タクシーで行きます。", "We will go by taxi.", "correct", "t6", branch_label="Taxi", feedback="Means of transport takes で."),
                        chat_opt("o3", "歩いてで行きます。", "Adds で after 歩いて.", "wrong", feedback="Never add で after 歩いて."),
                    ],
                ),
                "t5b": chat_turn(
                    [chat_msg("六時半ですね。バスで来ますか。", "6:30, got it. Are you coming by bus?")],
                    prompt="Confirm bus or train from the station:",
                    options=[
                        chat_opt("o1", "はい、バスで行きます。", "Yes, we'll go by bus.", "correct", "t6", branch_label="Bus", feedback="Vehicle + で + motion verb."),
                        chat_opt("o2", "いいえ、電車で行きます。", "No, we'll go by train.", "correct", "t6", branch_label="Train", feedback="Clear correction with いいえ and 電車で."),
                        chat_opt("o3", "はい、バスに行きます。", "Uses に instead of で.", "wrong", feedback="Transport takes で, not に."),
                    ],
                ),
                "t6": chat_turn(
                    [chat_msg("駅から十分かかります。椅子をいくついりますか。", "It takes 10 minutes from the station. How many chairs do you need?")],
                    prompt="Match the chair count naturally:",
                    options=[
                        chat_opt("o1", "椅子を四つください。", "Four chairs, please.", "correct", "t7", branch_label="Four chairs", feedback="Furniture like chairs takes native つ counters."),
                        chat_opt("o2", "椅子を二つだけください。", "Only two chairs, please.", "correct", "t7", branch_label="Two chairs", feedback="Clean combo of 二つ + だけ + ください."),
                        chat_opt("o3", "椅子を四枚ください。", "Uses flat counter 枚 for chairs.", "wrong", feedback="枚 is for flat thin objects; use つ counters for chairs."),
                    ],
                ),
                "t7": chat_turn(
                    [chat_msg("わかりました。どのくらいレストランにいますか。", "Got it. How long will you stay at the restaurant?")],
                    prompt="Say you will stay for two hours or ninety minutes (no に!):",
                    options=[
                        chat_opt("o1", "二時間います。", "We will stay for two hours.", "correct", "t8a", branch_label="Two hours", feedback="Duration 二時間 takes zero に."),
                        chat_opt("o2", "一時間半います。", "We will stay for one and a half hours.", "correct", "t8b", branch_label="1.5 hours", feedback="一時間半 neatly means 1.5 hours with zero に."),
                        chat_opt("o3", "二時間にいます。", "Adds に after duration.", "wrong", feedback="Duration words never take に!"),
                    ],
                ),
                "t8a": chat_turn(
                    [chat_msg("二時間ですね。ラーメンはいくらですかとよく聞かれます。", "Two hours, got it. People often ask how much the ramen is."), chat_msg("ラーメンは九百円です。いくつにしますか。", "Ramen is 900 yen. How many would you like?")],
                    prompt="Tell them how many bowls of ramen:",
                    options=[
                        chat_opt("o1", "ラーメンを二つください。", "Two ramens, please.", "correct", "t9", branch_label="Two ramens", feedback="Native counter 二つ works cleanly for dishes."),
                        chat_opt("o2", "ラーメンを一つとカレーを一つください。", "One ramen and one curry, please.", "correct", "t9", branch_label="Ramen & curry", feedback="Clear compound order with と."),
                        chat_opt("o3", "ラーメンを二冊ください。", "Uses 冊 for ramen.", "wrong", feedback="冊 is strictly for bound books and notebooks."),
                    ],
                ),
                "t8b": chat_turn(
                    [chat_msg("一時間半ですね。カレーは八百円です。サラダは四百円です。", "One and a half hours, got it. Curry is 800 yen. Salad is 400 yen.")],
                    prompt="Order salads or curries with ください:",
                    options=[
                        chat_opt("o1", "サラダを二つください。", "Two salads, please.", "correct", "t9", branch_label="Two salads", feedback="Clean native counter order."),
                        chat_opt("o2", "カレーを二つとサラダを一つください。", "Two curries and one salad, please.", "correct", "t9", branch_label="Curry & salad", feedback="Natural multi-item order."),
                        chat_opt("o3", "サラダを二台ください。", "Uses 台 for salad.", "wrong", feedback="台 counts machines and vehicles, not food."),
                    ],
                ),
                "t9": chat_turn(
                    [chat_msg("一人三千円くらいです。いいですか。", "It's about 3,000 yen per person. Is that okay?")],
                    prompt="Confirm the price per person:",
                    options=[
                        chat_opt("o1", "はい、三千円ですね。だいじょうぶです。", "Yes, 3,000 yen. That's fine.", "correct", "t10", branch_label="Confirm", feedback="Notice the voicing in 三千 (sanzen)!"),
                        chat_opt("o2", "はい、三百円ですね。", "Says 300 yen instead of 3,000.", "wrong", feedback="百 is 100; 千 is 1,000."),
                        chat_opt("o3", "はい、三万円ですね。", "Says 30,000 yen.", "wrong", feedback="万 is 10,000; 3,000 yen is 三千円."),
                    ],
                ),
                "t10": chat_turn(
                    [chat_msg("このレストランは月曜日が休みです。", "This restaurant is closed on Mondays."), chat_msg("お名前をおしえてください。田中さんですか。", "Please tell me your name. Is it Tanaka?")],
                    prompt="Confirm or clarify your name:",
                    options=[
                        chat_opt("o1", "はい、田中です。", "Yes, I am Tanaka.", "correct", "t11a", branch_label="Confirm Tanaka", feedback="Simple, polite confirmation."),
                        chat_opt("o2", "いいえ、違います。スミスです。", "No, that's wrong. I'm Smith.", "correct", "t11b", branch_label="Correct name", feedback="Clean polite correction using 違います."),
                        chat_opt("o3", "はい、スミスです。", "Uses はい while giving a different name.", "wrong", feedback="Start with いいえ when correcting the name."),
                    ],
                ),
                "t11a": chat_turn(
                    [chat_msg("田中さん、ありがとうございます。電話でまたれんらくしますか。", "Thank you, Tanaka. Shall we contact you again by phone?")],
                    prompt="Ask them to send an email (medium takes で!):",
                    options=[
                        chat_opt("o1", "メールでおねがいします。", "By email, please.", "correct", "end_a", branch_label="By email", feedback="Communication medium takes で (メールで)."),
                        chat_opt("o2", "電話でおねがいします。", "By phone, please.", "correct", "end_a", branch_label="By phone", feedback="Instrumental で marks the communication tool."),
                        chat_opt("o3", "メールをおねがいします。", "Uses を awkwardly here.", "wrong", feedback="Use で (メールで) to indicate the channel/medium."),
                    ],
                ),
                "t11b": chat_turn(
                    [chat_msg("スミスさんですね。しつれいします。あとでメールします。", "Smith, got it. Excuse me. I'll email you later.")],
                    prompt="Thank the staff to finish confirming:",
                    options=[
                        chat_opt("o1", "はい、ありがとうございます。では、その日に会います。", "Yes, thank you. See you that day.", "correct", "end_b", branch_label="See you then", feedback="Polite closing confirming the reservation day."),
                        chat_opt("o2", "わかりました。ありがとうございます。", "Got it. Thank you very much.", "correct", "end_b", branch_label="Simple thanks", feedback="Crisp polite closing."),
                        chat_opt("o3", "いいえ、ありがとうございます。", "Unnecessary いいえ.", "wrong", feedback="Use はい (not いいえ) to acknowledge their email message."),
                    ],
                ),
                "end_a": chat_turn(
                    [chat_msg("田中さん、ありがとうございます！おまちしています。", "Thank you, Tanaka! We'll be expecting you.")],
                    is_end=True,
                    end_summary="Reservation confirmed — you nailed people counters, time に, duration, and prices!",
                ),
                "end_b": chat_turn(
                    [chat_msg("スミスさん、ありがとうございます！おまちしています。", "Thank you, Smith! We'll be expecting you.")],
                    is_end=True,
                    end_summary="Reservation confirmed under Smith — counters and polite corrections mastered!",
                ),
            },
        ),
        # ------------------------------------------------------------------
        # CHAT-N5-35-03: Stationery & Bookstore Haul (11 user turns, 4 branches, 2 endings)
        # ------------------------------------------------------------------
        _chat(
            "CHAT-N5-35-03",
            "Stationery & Bookstore Haul",
            "Ken texts asking what books, notebooks, pens, paper, and shirts you are buying today.",
            "Ken",
            "K",
            "Friend",
            {
                "t1": chat_turn(
                    [
                        chat_msg("今、本屋ですか。", "Are you at the bookstore right now?"),
                        chat_msg("本を何冊買いますか。", "How many books are you buying?"),
                    ],
                    prompt="Answer using the bound-book counter 冊:",
                    options=[
                        chat_opt("o1", "本を二冊買います。", "I'm buying two books.", "correct", "t2a", branch_label="Two books", feedback="冊 specifically counts bound books and magazines."),
                        chat_opt("o2", "本を四冊買います。", "I'm buying four books.", "correct", "t2b", branch_label="Four books", feedback="Clean [N] を [Num+冊] [Verb] word order."),
                        chat_opt("o3", "本を二枚買います。", "Uses flat counter 枚 for books.", "wrong", feedback="枚 is for flat thin items like paper; use 冊 for books."),
                    ],
                ),
                "t2a": chat_turn(
                    [chat_msg("二冊ですね。どんな本ですか。", "Two books, nice. What kind of books?")],
                    prompt="Say one Japanese book and one dictionary:",
                    options=[
                        chat_opt("o1", "日本語の本が一冊と辞書が一冊です。", "One Japanese book and one dictionary.", "correct", "t3", branch_label="Book + dict", feedback="Both bound items take 一冊 (issatsu)!"),
                        chat_opt("o2", "英語の本を二冊買います。", "I'm buying two English books.", "correct", "t3", branch_label="Two English", feedback="Accurate 冊 counter."),
                        chat_opt("o3", "辞書を二本買います。", "Uses 本 for dictionaries.", "wrong", feedback="Dictionaries are bound books, so use 冊, not 本."),
                    ],
                ),
                "t2b": chat_turn(
                    [chat_msg("四冊ですか！多いですね。ノートも買いますか。", "Four books! That's a lot. Are you buying notebooks too?")],
                    prompt="Confirm notebooks with the counter 冊:",
                    options=[
                        chat_opt("o1", "はい、ノートを三冊買います。", "Yes, I'm buying three notebooks.", "correct", "t3", branch_label="Three notebooks", feedback="Bound notebooks also take 冊!"),
                        chat_opt("o2", "いいえ、ノートは買いません。", "No, I'm not buying notebooks.", "correct", "t3", branch_label="No notebooks", feedback="Contrastive は works cleanly with negative verb."),
                        chat_opt("o3", "はい、ノートを三台買います。", "Uses 台 for notebooks.", "wrong", feedback="台 counts machines/vehicles; notebooks take 冊."),
                    ],
                ),
                "t3": chat_turn(
                    [chat_msg("ペンはいくつ買いますか。何本ですか。", "How many pens will you buy?")],
                    prompt="Answer using the cylindrical counter 本:",
                    options=[
                        chat_opt("o1", "ペンを三本買います。", "I'm buying three pens.", "correct", "t4", branch_label="Counter 本", feedback="Remember 三本 voices to 'sanbon'."),
                        chat_opt("o2", "ペンを一本だけ買います。", "I'm buying only one pen.", "correct", "t4", branch_label="Only one", feedback="一本 (ippon) + だけ ('only')."),
                        chat_opt("o3", "ペンを三冊買います。", "Uses 冊 for pens.", "wrong", feedback="Pens are long cylindrical objects — use 本."),
                    ],
                ),
                "t4": chat_turn(
                    [chat_msg("鉛筆も買いますか。", "Will you buy pencils too?")],
                    prompt="Say yes with 本, or no with ペンだけ:",
                    options=[
                        chat_opt("o1", "はい、鉛筆を五本買います。", "Yes, I'm buying five pencils.", "correct", "t5a", branch_label="Five pencils", feedback="Pencils take the cylindrical counter 本."),
                        chat_opt("o2", "いいえ、鉛筆は買いません。ペンだけです。", "No, I'm not buying pencils. Only pens.", "correct", "t5b", branch_label="Only pens", feedback="Clear contrast with だけ."),
                        chat_opt("o3", "はい、鉛筆を五枚買います。", "Uses 枚 for pencils.", "wrong", feedback="Use 本 for cylindrical items like pencils."),
                    ],
                ),
                "t5a": chat_turn(
                    [chat_msg("五本！たくさんですね。紙もいりますか。", "Five! That's a lot. Do you need paper too?")],
                    prompt="Order sheets of paper with the flat counter 枚:",
                    options=[
                        chat_opt("o1", "はい、紙を十枚買います。", "Yes, I'll buy ten sheets of paper.", "correct", "t6", branch_label="Ten sheets", feedback="Flat thin sheets take 枚!"),
                        chat_opt("o2", "はい、紙を二十枚買います。", "Yes, I'll buy twenty sheets of paper.", "correct", "t6", branch_label="Twenty sheets", feedback="Clean 枚 classifier placement."),
                        chat_opt("o3", "はい、紙を十本買います。", "Uses 本 for paper.", "wrong", feedback="Paper is flat — always use 枚, not 本."),
                    ],
                ),
                "t5b": chat_turn(
                    [chat_msg("ペンだけですね。メモの紙も買いますか。", "Just pens, got it. Will you buy memo paper too?")],
                    prompt="Ask for five sheets of paper or decline:",
                    options=[
                        chat_opt("o1", "はい、紙を五枚買います。", "Yes, I'll buy five sheets.", "correct", "t6", branch_label="Five sheets", feedback="Paper uses the flat counter 枚."),
                        chat_opt("o2", "いいえ、紙は家にたくさんあります。", "No, I have lots of paper at home.", "correct", "t6", branch_label="Have at home", feedback="Inanimate existence あります fits paper cleanly."),
                        chat_opt("o3", "はい、紙を五冊買います。", "Uses 冊 for loose sheets.", "wrong", feedback="Loose sheets of paper take 枚; bound notebooks take 冊."),
                    ],
                ),
                "t6": chat_turn(
                    [chat_msg("上の店でシャツも買いますか。", "Will you buy shirts at the shop upstairs too?")],
                    prompt="Answer using the flat counter 枚 (shirts take 枚!):",
                    options=[
                        chat_opt("o1", "はい、シャツを二枚買います。", "Yes, I'm buying two shirts.", "correct", "t7", branch_label="Two shirts", feedback="Flat garments like shirts take 枚!"),
                        chat_opt("o2", "いいえ、今日はシャツを買いません。", "No, I'm not buying shirts today.", "correct", "t7", branch_label="No shirts", feedback="No に after 今日, clean negative verb."),
                        chat_opt("o3", "はい、シャツを二台買います。", "Uses 台 for shirts.", "wrong", feedback="台 is for machines and vehicles; use 枚 for shirts."),
                    ],
                ),
                "t7": chat_turn(
                    [chat_msg("全部でいくらですか。", "How much is everything altogether?")],
                    prompt="Give the total price cleanly with 千/百/円:",
                    options=[
                        chat_opt("o1", "全部で四千八百円です。", "It is 4,800 yen altogether.", "correct", "t8a", branch_label="4,800 yen", feedback="Clean large-number price: 四千八百円."),
                        chat_opt("o2", "全部で二千三百円です。", "It is 2,300 yen altogether.", "correct", "t8b", branch_label="2,300 yen", feedback="Clean price reading with 全部で."),
                        chat_opt("o3", "全部で四百八十円です。", "Says 480 yen instead of 4,800.", "wrong", feedback="Check the units: 千 = 1,000, 百 = 100."),
                    ],
                ),
                "t8a": chat_turn(
                    [chat_msg("四千八百円ですね。バッグは一つありますか。", "4,800 yen. Do you have one bag?")],
                    prompt="Say you have one big bag (or buy one):",
                    options=[
                        chat_opt("o1", "はい、バッグが一つあります。", "Yes, I have one bag.", "correct", "t9", branch_label="Have a bag", feedback="Inanimate possession/existence uses があります."),
                        chat_opt("o2", "いいえ、バッグを一つ買います。", "No, I'll buy one bag.", "correct", "t9", branch_label="Buy a bag", feedback="Clear action with を + 一つ."),
                        chat_opt("o3", "はい、バッグが一人あります。", "Uses 人 for a bag.", "wrong", feedback="Bags take native counter 一つ, never 一人."),
                    ],
                ),
                "t8b": chat_turn(
                    [chat_msg("二千三百円ですね。少ないですね。", "2,300 yen. That's not very much.")],
                    prompt="Agree that you only bought a little:",
                    options=[
                        chat_opt("o1", "はい、少しだけ買います。", "Yes, I'm only buying a little.", "correct", "t9", branch_label="A little only", feedback="Combines 少し and だけ naturally."),
                        chat_opt("o2", "はい、少ないです。", "Yes, it's just a few items.", "correct", "t9", branch_label="Few items", feedback="Direct use of 少ない."),
                        chat_opt("o3", "はい、多いです。", "Contradicts Ken's 少ない.", "wrong", feedback="多い means 'many/a lot'; use 少ない or 少しだけ."),
                    ],
                ),
                "t9": chat_turn(
                    [chat_msg("買い物はどのくらいかかりますか。", "How long does the shopping take?")],
                    prompt="Give a duration without に:",
                    options=[
                        chat_opt("o1", "一時間かかります。", "It takes one hour.", "correct", "t10", branch_label="One hour", feedback="Duration takes zero に before かかります."),
                        chat_opt("o2", "三十分だけかかります。", "It only takes 30 minutes.", "correct", "t10", branch_label="30 min only", feedback="Clean duration + だけ with no に."),
                        chat_opt("o3", "一時間にかかります。", "Adds に after duration.", "wrong", feedback="Drop に after duration words like 一時間."),
                    ],
                ),
                "t10": chat_turn(
                    [chat_msg("一週間に何回この本屋へ行きますか。", "How many times a week do you go to this bookstore?")],
                    prompt="Reply using the frequency pattern [Period] に [N] 回:",
                    options=[
                        chat_opt("o1", "一週間に二回行きます。", "I go twice a week.", "correct", "t11a", branch_label="Twice", feedback="Exact frequency pattern with に."),
                        chat_opt("o2", "一週間に一回だけ行きます。", "I only go once a week.", "correct", "t11b", branch_label="Once only", feedback="Exact frequency pattern + だけ."),
                        chat_opt("o3", "一週間で二回に行きます。", "Swapped particles.", "wrong", feedback="Use [Period] に [N] 回 + verb (no extra に after 回)."),
                    ],
                ),
                "t11a": chat_turn(
                    [chat_msg("いいですね！何時に帰りますか。", "Nice! What time are you going home?")],
                    prompt="Tell Ken your return time with clock に:",
                    options=[
                        chat_opt("o1", "午後五時に帰ります。", "I'll go home at 5:00 PM.", "correct", "end_a", branch_label="5:00 PM", feedback="Specific clock time takes に."),
                        chat_opt("o2", "五時半にバスで帰ります。", "I'll go home by bus at 5:30.", "correct", "end_a", branch_label="By bus", feedback="Pairs clock に with transport で."),
                        chat_opt("o3", "午後五時で帰ります。", "Uses で instead of に.", "wrong", feedback="Always use に with specific clock times."),
                    ],
                ),
                "t11b": chat_turn(
                    [chat_msg("つぎに、私もいっしょに行きます！何曜日がいいですか。", "Next time, I'll go with you! What day works?")],
                    prompt="Suggest Saturday or Sunday with day に:",
                    options=[
                        chat_opt("o1", "土曜日にいっしょに行きます。", "Let's go together on Saturday.", "correct", "end_b", branch_label="Saturday", feedback="Specific weekday takes に."),
                        chat_opt("o2", "日曜日の午後に会います。", "Let's meet Sunday afternoon.", "correct", "end_b", branch_label="Sunday PM", feedback="Clean の + に time pairing."),
                        chat_opt("o3", "毎週に行きます。", "Adds に after 毎週.", "wrong", feedback="Relative time word 毎週 never takes に."),
                    ],
                ),
                "end_a": chat_turn(
                    [chat_msg("わかりました。またあとで！", "Got it. Talk to you later!")],
                    is_end=True,
                    end_summary="Heavy haul complete — you matched 冊 (books), 本 (pens), and 枚 (paper/shirts) cleanly!",
                ),
                "end_b": chat_turn(
                    [chat_msg("いいですね！来週、本屋で会います。", "Sounds great! See you at the bookstore next week!")],
                    is_end=True,
                    end_summary="Next bookstore trip planned — counters, prices, and frequency mastered!",
                ),
            },
        ),
        # ------------------------------------------------------------------
        # CHAT-N5-35-04: Study & Exercise Routine (11 user turns, 4 branches, 2 endings)
        # ------------------------------------------------------------------
        _chat(
            "CHAT-N5-35-04",
            "Study & Exercise Routine",
            "Anna checks in on how long and how often you study Japanese and exercise each week.",
            "Anna",
            "A",
            "Study buddy",
            {
                "t1": chat_turn(
                    [
                        chat_msg("こんにちは！一週間に何回勉強しますか。", "Hi! How many times a week do you study?"),
                    ],
                    prompt="Answer using the frequency pattern [Period] に [N] 回:",
                    options=[
                        chat_opt("o1", "一週間に五回勉強します。", "I study five times a week.", "correct", "t2a", branch_label="5x / week", feedback="Exact frequency pattern: [Period] に [N] 回."),
                        chat_opt("o2", "一週間に三回勉強します。", "I study three times a week.", "correct", "t2b", branch_label="3x / week", feedback="Natural weekly frequency with に."),
                        chat_opt("o3", "一週間五回に勉強します。", "Puts に after 回 instead of period.", "wrong", feedback="Place に after the period: 一週間に五回."),
                    ],
                ),
                "t2a": chat_turn(
                    [chat_msg("五回！多いですね。毎日どのくらい勉強しますか。", "Five times! That's a lot. How long do you study each day?")],
                    prompt="Give a daily study duration (remember: NO に!):",
                    options=[
                        chat_opt("o1", "二時間勉強します。", "I study for two hours.", "correct", "t3", branch_label="2 hours", feedback="Duration 二時間 takes zero に."),
                        chat_opt("o2", "一時間半勉強します。", "I study for 1.5 hours.", "correct", "t3", branch_label="1.5 hours", feedback="Clean duration with zero に."),
                        chat_opt("o3", "二時間に勉強します。", "Adds に after duration.", "wrong", feedback="Drop に! 二時 = 2:00 (に), 二時間 = 2 hours (no に)."),
                    ],
                ),
                "t2b": chat_turn(
                    [chat_msg("三回ですね。一日にどのくらい勉強しますか。", "Three times, nice. How long do you study in a day?")],
                    prompt="Answer with a duration and NO に:",
                    options=[
                        chat_opt("o1", "一時間勉強します。", "I study for one hour.", "correct", "t3", branch_label="1 hour", feedback="Zero に after duration 一時間."),
                        chat_opt("o2", "三十分だけ勉強します。", "I study for only 30 minutes.", "correct", "t3", branch_label="30 min only", feedback="Combines duration + だけ cleanly."),
                        chat_opt("o3", "一時間に勉強します。", "Adds に after duration.", "wrong", feedback="Duration words never take に."),
                    ],
                ),
                "t3": chat_turn(
                    [chat_msg("どこで勉強しますか。図書館ですか。", "Where do you study? At the library?")],
                    prompt="Answer with the action location particle で:",
                    options=[
                        chat_opt("o1", "はい、図書館で勉強します。", "Yes, I study at the library.", "correct", "t4", branch_label="Library", feedback="Action sites take で."),
                        chat_opt("o2", "いいえ、家で勉強します。", "No, I study at home.", "correct", "t4", branch_label="At home", feedback="Clear correction + location で."),
                        chat_opt("o3", "はい、図書館に勉強します。", "Uses に instead of で.", "wrong", feedback="Use で (not に) for the place where you study."),
                    ],
                ),
                "t4": chat_turn(
                    [chat_msg("何冊の本をつかいますか。", "How many books do you use?")],
                    prompt="Tell Anna how many books you read with 冊:",
                    options=[
                        chat_opt("o1", "本を二冊読みます。", "I read two books.", "correct", "t5a", branch_label="Two books", feedback="Bound books take the counter 冊."),
                        chat_opt("o2", "本を一冊だけ読みます。", "I read only one book.", "correct", "t5b", branch_label="One book only", feedback="一冊 (issatsu) + だけ."),
                        chat_opt("o3", "本を二本読みます。", "Uses 本 for books.", "wrong", feedback="Use 冊 for books, not 本."),
                    ],
                ),
                "t5a": chat_turn(
                    [chat_msg("二冊も！ノートも二冊ですか。", "Two books! Two notebooks too?")],
                    prompt="Confirm notebooks with 冊:",
                    options=[
                        chat_opt("o1", "はい、ノートも二冊です。", "Yes, two notebooks too.", "correct", "t6", branch_label="Also two", feedback="も cleanly pairs with 二冊."),
                        chat_opt("o2", "いいえ、ノートは一冊だけです。", "No, only one notebook.", "correct", "t6", branch_label="Just one", feedback="Contrastive は + だけ."),
                        chat_opt("o3", "はい、ノートも二枚です。", "Uses 枚 for notebooks.", "wrong", feedback="Bound notebooks take 冊, not 枚."),
                    ],
                ),
                "t5b": chat_turn(
                    [chat_msg("一冊だけですね。ペンは何本ですか。", "Just one book. How many pens?")],
                    prompt="Answer using the cylindrical counter 本:",
                    options=[
                        chat_opt("o1", "ペンは二本です。", "Two pens.", "correct", "t6", branch_label="Two pens", feedback="Pens take the cylindrical counter 本."),
                        chat_opt("o2", "ペンは三本だけです。", "Only three pens.", "correct", "t6", branch_label="Three pens", feedback="Notice voicing: 三本 = sanbon."),
                        chat_opt("o3", "ペンは二台です。", "Uses 台 for pens.", "wrong", feedback="台 counts machines/vehicles; pens take 本."),
                    ],
                ),
                "t6": chat_turn(
                    [chat_msg("うんどうはしますか。歩きますか。走りますか。", "Do you exercise? Do you walk or run?")],
                    prompt="Tell Anna you walk, run, or swim:",
                    options=[
                        chat_opt("o1", "はい、よく歩きます。走ります。", "Yes, I walk often and run.", "correct", "t7", branch_label="Walk & run", feedback="Natural everyday exercise reply."),
                        chat_opt("o2", "はい、泳ぎます。", "Yes, I swim.", "correct", "t7", branch_label="Swim", feedback="Clean verb usage."),
                        chat_opt("o3", "はい、歩きました。", "Uses past tense.", "wrong", feedback="Keep non-past polite ます to talk about regular routine."),
                    ],
                ),
                "t7": chat_turn(
                    [chat_msg("いいですね！一週間に何回うんどうしますか。", "Nice! How many times a week do you exercise?")],
                    prompt="Give your weekly exercise frequency:",
                    options=[
                        chat_opt("o1", "一週間に四回走ります。", "I run four times a week.", "correct", "t8a", branch_label="4x / week", feedback="Exact frequency pattern [Period] に [N] 回."),
                        chat_opt("o2", "一週間に二回泳ぎます。", "I swim twice a week.", "correct", "t8b", branch_label="2x / week", feedback="Exact frequency pattern [Period] に [N] 回."),
                        chat_opt("o3", "一週間に四時間走ります。", "Confuses duration with frequency.", "wrong", feedback="何回 asks how many times — use 回, not 時間."),
                    ],
                ),
                "t8a": chat_turn(
                    [chat_msg("四回！どのくらい走りますか。", "Four times! How long do you run?")],
                    prompt="Say 30 minutes or one hour (zero に!):",
                    options=[
                        chat_opt("o1", "三十分走ります。", "I run for 30 minutes.", "correct", "t9", branch_label="30 min", feedback="Bare duration takes no に."),
                        chat_opt("o2", "一時間走ります。", "I run for one hour.", "correct", "t9", branch_label="1 hour", feedback="Clean duration expression."),
                        chat_opt("o3", "三十分に走ります。", "Adds に after duration.", "wrong", feedback="Drop に after duration words."),
                    ],
                ),
                "t8b": chat_turn(
                    [chat_msg("二回ですね。どこで泳ぎますか。", "Twice a week. Where do you swim?")],
                    prompt="Tell Anna where (action site takes で!):",
                    options=[
                        chat_opt("o1", "大学の近くで泳ぎます。", "I swim near the university.", "correct", "t9", branch_label="Near uni", feedback="Location of action takes で."),
                        chat_opt("o2", "うみの近くで泳ぎます。", "Near the sea.", "wrong", feedback="Use a place you know — and check action particle で."),
                        chat_opt("o3", "大学に泳ぎます。", "Uses に instead of で.", "wrong", feedback="Swimming is an action, so the place takes で."),
                    ],
                ),
                "t9": chat_turn(
                    [chat_msg("日本語は何年勉強しますか。", "How many years have you been studying Japanese? / do you study?")],
                    prompt="Answer with 年 (years) or ヶ月 (months):",
                    options=[
                        chat_opt("o1", "二年勉強します。", "Two years.", "correct", "t10", branch_label="Two years", feedback="Clean duration with 年 (no に!)."),
                        chat_opt("o2", "一年だけ勉強します。", "Only one year.", "correct", "t10", branch_label="One year only", feedback="Duration + だけ works smoothly."),
                        chat_opt("o3", "二年に勉強します。", "Adds に after duration.", "wrong", feedback="Never add に after 年 durations."),
                    ],
                ),
                "t10": chat_turn(
                    [chat_msg("一ヶ月に何回、私と勉強しますか。", "How many times a month do you study with me?")],
                    prompt="Reply with monthly frequency:",
                    options=[
                        chat_opt("o1", "一ヶ月に四回勉強します。", "Four times a month.", "correct", "t11a", branch_label="4x / month", feedback="Exact pattern: [Period] に [N] 回."),
                        chat_opt("o2", "一ヶ月に二回だけ勉強します。", "Only twice a month.", "correct", "t11b", branch_label="2x / month", feedback="Clean frequency + だけ."),
                        chat_opt("o3", "一ヶ月四回で勉強します。", "Wrong particle placement.", "wrong", feedback="Use 一ヶ月に [N] 回."),
                    ],
                ),
                "t11a": chat_turn(
                    [chat_msg("いいですね！明日は午後三時に会いますか。", "Nice! Shall we meet tomorrow at 3:00 PM?")],
                    prompt="Confirm tomorrow's time (zero に on 明日, に on 三時!):",
                    options=[
                        chat_opt("o1", "はい、明日、午後三時に会います。", "Yes, let's meet tomorrow at 3:00 PM.", "correct", "end_a", branch_label="Confirm", feedback="Notice 明日 takes no に, while 三時 takes に!"),
                        chat_opt("o2", "はい、三時に図書館で会います。", "Yes, let's meet at 3:00 at the library.", "correct", "end_a", branch_label="Time + place", feedback="Combines clock に and action site で."),
                        chat_opt("o3", "はい、明日に三時で会います。", "Wrong particles on both.", "wrong", feedback="Drop に after 明日 and use に after 三時."),
                    ],
                ),
                "t11b": chat_turn(
                    [chat_msg("わかりました。つぎの日曜日、少し勉強しますか。", "Got it. Want to study a little this Sunday?")],
                    prompt="Confirm Sunday at 10:00 AM:",
                    options=[
                        chat_opt("o1", "はい、日曜日の午前十時に会います。", "Yes, let's meet Sunday at 10:00 AM.", "correct", "end_b", branch_label="Sunday AM", feedback="Clean weekday + clock time に."),
                        chat_opt("o2", "はい、日曜日に二時間勉強します。", "Yes, let's study for two hours on Sunday.", "correct", "end_b", branch_label="Day に + dur", feedback="Weekday takes に; duration 二時間 takes NO に!"),
                        chat_opt("o3", "はい、日曜日に二時間に勉強します。", "Adds に after duration.", "wrong", feedback="Only the weekday gets に, never the duration 二時間."),
                    ],
                ),
                "end_a": chat_turn(
                    [chat_msg("ありがとうございます！明日会います！", "Thanks! See you tomorrow!")],
                    is_end=True,
                    end_summary="Balanced routine! You kept duration (no に) distinct from frequency (に N 回).",
                ),
                "end_b": chat_turn(
                    [chat_msg("ありがとうございます！日曜日会います。", "Thanks! See you Sunday!")],
                    is_end=True,
                    end_summary="Focused study plan! Counters, duration, and frequency are locked in.",
                ),
            },
        ),
        # ------------------------------------------------------------------
        # CHAT-N5-35-05: Electronics & Bike Shopping (11 user turns, 4 branches, 2 endings)
        # ------------------------------------------------------------------
        _chat(
            "CHAT-N5-35-05",
            "Electronics & Bike Shopping",
            "John texts while comparing laptops, phones, TVs, and bicycles with big prices and the counter 台.",
            "John",
            "J",
            "Friend",
            {
                "t1": chat_turn(
                    [
                        chat_msg("今、でんきやにいます。", "I'm at the electronics shop right now."),
                        chat_msg("このパソコンはいくらですか。", "How much is this laptop?"),
                    ],
                    prompt="Tell John the price in tens of thousands (万):",
                    options=[
                        chat_opt("o1", "八万円です。", "It is 80,000 yen.", "correct", "t2a", branch_label="80,000 yen", feedback="Japanese groups large numbers by 万 (10,000): 8 × 10,000 = 八万."),
                        chat_opt("o2", "五万円です。", "It is 50,000 yen.", "correct", "t2b", branch_label="50,000 yen", feedback="5 × 10,000 = 五万円."),
                        chat_opt("o3", "八千円です。", "Says 8,000 yen instead of 80,000.", "wrong", feedback="千 is 1,000; 万 is 10,000!"),
                    ],
                ),
                "t2a": chat_turn(
                    [chat_msg("八万円！高いですね。何台買いますか。", "80,000 yen! That's expensive. How many will you buy?")],
                    prompt="Answer using the machine counter 台:",
                    options=[
                        chat_opt("o1", "一台だけ買います。", "I'll buy only one.", "correct", "t3", branch_label="One only", feedback="Machines and electronics take the counter 台!"),
                        chat_opt("o2", "二台買います。", "I'll buy two.", "correct", "t3", branch_label="Two laptops", feedback="Accurate machine counter 台."),
                        chat_opt("o3", "一本買います。", "Uses 本 for a laptop.", "wrong", feedback="Use 台 (not 本) for laptops and electronics."),
                    ],
                ),
                "t2b": chat_turn(
                    [chat_msg("五万円ですか！やすいですね。何台ありますか。", "50,000 yen! Nice. How many do they have?")],
                    prompt="Tell John how many are in the shop with 台:",
                    options=[
                        chat_opt("o1", "三台あります。", "They have three.", "correct", "t3", branch_label="Three in stock", feedback="Inanimate count + あります with 台."),
                        chat_opt("o2", "五台あります。", "They have five.", "correct", "t3", branch_label="Five in stock", feedback="Clean machine counter 台."),
                        chat_opt("o3", "三冊あります。", "Uses 冊 for laptops.", "wrong", feedback="冊 is for books; use 台 for laptops."),
                    ],
                ),
                "t3": chat_turn(
                    [chat_msg("スマホも買いますか。あそこにスマホがあります。", "Will you buy a smartphone too? There are phones over there.")],
                    prompt="Ask how much the smartphone is:",
                    options=[
                        chat_opt("o1", "あのスマホはいくらですか。", "How much is that smartphone over there?", "correct", "t4", branch_label="Ask with あの", feedback="Prenominal あの matches John's あそこ!"),
                        chat_opt("o2", "あのスマホはいくつですか。", "Asks count instead of price.", "wrong", feedback="Use いくら for price, not いくつ."),
                        chat_opt("o3", "あのスマホは何台ですか。", "Asks how many units.", "wrong", feedback="Use いくら when asking the price."),
                    ],
                ),
                "t4": chat_turn(
                    [chat_msg("七万円です。買いますか。", "It is 70,000 yen. Will you buy it?")],
                    prompt="Decide whether to buy a smartphone too:",
                    options=[
                        chat_opt("o1", "いいえ、買いません。パソコンだけです。", "No, I won't buy it. Just the laptop.", "correct", "t5a", branch_label="Laptop only", feedback="Clear negative + だけ ('only')."),
                        chat_opt("o2", "はい、スマホも一台買います。", "Yes, I'll buy one smartphone too.", "correct", "t5b", branch_label="Add phone", feedback="Additive も + 台 counter."),
                        chat_opt("o3", "はい、スマホも一冊買います。", "Uses 冊 for a phone.", "wrong", feedback="Smartphones are machines — use 台, not 冊."),
                    ],
                ),
                "t5a": chat_turn(
                    [chat_msg("わかりました。テレビは見ますか。", "Got it. Will you look at the TVs?")],
                    prompt="Ask how much the TV is or decline:",
                    options=[
                        chat_opt("o1", "テレビはいくらですか。", "How much is the TV?", "correct", "t6", branch_label="Ask TV price", feedback="Exact price query pattern."),
                        chat_opt("o2", "いいえ、テレビは家に一台あります。", "No, I have one TV at home.", "correct", "t6", branch_label="Have one", feedback="Clean location に + 台 + あります."),
                        chat_opt("o3", "いいえ、テレビは家に一台います。", "Uses animate います for a TV.", "wrong", feedback="TVs are inanimate — always use あります, never います."),
                    ],
                ),
                "t5b": chat_turn(
                    [chat_msg("パソコン一台とスマホ一台ですね。", "One laptop and one smartphone."), chat_msg("テレビもいりますか。", "Do you need a TV too?")],
                    prompt="Politely say no, you don't need a TV:",
                    options=[
                        chat_opt("o1", "いいえ、テレビはいりません。家に一台あります。", "No, I don't need a TV. I have one at home.", "correct", "t6", branch_label="Have one", feedback="Accurate inanimate あります + 台."),
                        chat_opt("o2", "いいえ、テレビは買いません。", "No, I won't buy a TV.", "correct", "t6", branch_label="Won't buy", feedback="Clear polite negative."),
                        chat_opt("o3", "はい、テレビは買いません。", "はい contradicts negative.", "wrong", feedback="Use いいえ when saying no."),
                    ],
                ),
                "t6": chat_turn(
                    [chat_msg("自転車も見ますか。ここにもあります。", "Let's check the bicycles too — there are some here!"), chat_msg("何台ありますか。", "How many bikes are there?")],
                    prompt="Remember bicycles ALSO take 台!",
                    options=[
                        chat_opt("o1", "自転車が四台あります。", "There are four bicycles.", "correct", "t7", branch_label="Counter 台", feedback="Vehicles like bicycles and cars take 台!"),
                        chat_opt("o2", "自転車が二台あります。", "There are two bicycles.", "correct", "t7", branch_label="Two bikes", feedback="Clean vehicle counter 台."),
                        chat_opt("o3", "自転車が四本あります。", "Uses 本 for bicycles.", "wrong", feedback="Vehicles take 台, never 本."),
                    ],
                ),
                "t7": chat_turn(
                    [chat_msg("自転車はいくらですか。二万五千円ですか。", "How much is the bike? Is it 25,000 yen?")],
                    prompt="Confirm 25,000 yen or correct to 35,000 yen:",
                    options=[
                        chat_opt("o1", "はい、二万五千円です。", "Yes, it is 25,000 yen.", "correct", "t8a", branch_label="25,000 yen", feedback="Clean combo of 万 and 千."),
                        chat_opt("o2", "いいえ、三万五千円です。", "No, it is 35,000 yen.", "correct", "t8b", branch_label="35,000 yen", feedback="Polite correction with いいえ and 万/千."),
                        chat_opt("o3", "はい、二千五百円です。", "Says 2,500 yen.", "wrong", feedback="二万五千 is 25,000, not 2,500!"),
                    ],
                ),
                "t8a": chat_turn(
                    [chat_msg("二万五千円ですね。バッグも買いますか。", "25,000 yen. Will you buy a bag too?")],
                    prompt="Say you'll buy one bag for 3,000 yen (check 三千 voicing!):",
                    options=[
                        chat_opt("o1", "はい、三千円のバッグを一つ買います。", "Yes, I'll buy one 3,000-yen bag.", "correct", "t9", branch_label="3,000-yen bag", feedback="Note the voicing: 三千 = sanzen, joined by の."),
                        chat_opt("o2", "いいえ、バッグは買いません。", "No, I won't buy a bag.", "correct", "t9", branch_label="No bag", feedback="Clean polite negative."),
                        chat_opt("o3", "はい、三百円のバッグを一つ買います。", "Says 300 yen.", "wrong", feedback="3,000 yen is 三千円, not 三百円."),
                    ],
                ),
                "t8b": chat_turn(
                    [chat_msg("三万五千円ですね。自転車も一台買いますか。", "35,000 yen. Will you buy a bicycle too?")],
                    prompt="Confirm buying one bicycle or only the laptop:",
                    options=[
                        chat_opt("o1", "はい、自転車も一台買います。", "Yes, I'll buy one bicycle too.", "correct", "t9", branch_label="Buy bike", feedback="Additive も + vehicle counter 台."),
                        chat_opt("o2", "いいえ、自転車は買いません。", "No, I won't buy a bicycle.", "correct", "t9", branch_label="Skip bike", feedback="Clear negative with contrastive は."),
                        chat_opt("o3", "はい、自転車を一枚買います。", "Uses 枚 for a bike.", "wrong", feedback="Bikes are vehicles — always use 台."),
                    ],
                ),
                "t9": chat_turn(
                    [chat_msg("全部で十万円くらいですか。", "Is it around 100,000 yen in total?")],
                    prompt="Confirm 100,000 yen (十万円) or correct to 80,000 yen:",
                    options=[
                        chat_opt("o1", "はい、十万円です。", "Yes, it is 100,000 yen.", "correct", "t10", branch_label="100,000 yen", feedback="10 × 10,000 = 十万! Never say 百千."),
                        chat_opt("o2", "いいえ、八万円です。", "No, it is 80,000 yen.", "correct", "t10", branch_label="80,000 yen", feedback="Clean correction using 万."),
                        chat_opt("o3", "はい、百万円です。", "Says 1,000,000 yen.", "wrong", feedback="百万 is 1,000,000; 100,000 yen is 十万円."),
                    ],
                ),
                "t10": chat_turn(
                    [chat_msg("何で家へ帰りますか。", "How will you go back home?")],
                    prompt="Answer with a transport method or on foot:",
                    options=[
                        chat_opt("o1", "タクシーで帰ります。", "I'll go home by taxi.", "correct", "t11a", branch_label="By taxi", feedback="Transport takes で before 帰ります."),
                        chat_opt("o2", "自転車で帰ります。", "I'll ride the bicycle home.", "correct", "t11b", branch_label="By bike", feedback="Bicycle + で + 帰ります!"),
                        chat_opt("o3", "タクシーに帰ります。", "Uses に instead of で.", "wrong", feedback="Means of transport takes で, not に."),
                    ],
                ),
                "t11a": chat_turn(
                    [chat_msg("いいですね！家までどのくらいかかりますか。", "Nice! How long does it take to your home?")],
                    prompt="Say 20 minutes with zero に:",
                    options=[
                        chat_opt("o1", "二十分かかります。", "It takes 20 minutes.", "correct", "end_a", branch_label="20 min", feedback="Bare duration takes no に."),
                        chat_opt("o2", "十五分かかります。", "It takes 15 minutes.", "correct", "end_a", branch_label="15 min", feedback="Clean duration reply."),
                        chat_opt("o3", "二十分にかかります。", "Adds に after duration.", "wrong", feedback="Drop に after duration words."),
                    ],
                ),
                "t11b": chat_turn(
                    [chat_msg("新しい自転車、いいですね！毎日どのくらい自転車で走りますか。", "Nice new bike! How long will you ride each day?")],
                    prompt="Say 30 minutes or one hour (zero に!):",
                    options=[
                        chat_opt("o1", "毎日三十分走ります。", "I'll ride 30 minutes every day.", "correct", "end_b", branch_label="30 min/day", feedback="Neither 毎日 nor 三十分 takes に!"),
                        chat_opt("o2", "一週間に五回、自転車で駅へ行きます。", "Five times a week I'll bike to the station.", "correct", "end_b", branch_label="5x / week", feedback="Great combo of frequency に and transport で!"),
                        chat_opt("o3", "毎日に三十分走ります。", "Adds に after 毎日.", "wrong", feedback="Relative time word 毎日 never takes に."),
                    ],
                ),
                "end_a": chat_turn(
                    [chat_msg("ありがとうございます！きをつけて帰ってください。", "Thanks! Have a safe trip home.")],
                    is_end=True,
                    end_summary="Smart shopping! You mastered 百・千・万 prices and machine/vehicle counter 台.",
                ),
                "end_b": chat_turn(
                    [chat_msg("ありがとうございます！自転車、いいですね！", "Thanks! Enjoy the bicycle!")],
                    is_end=True,
                    end_summary="All Batch 07 shopping, counters, and frequency rules mastered!",
                ),
            },
        ),
    ]
    return build_conversation_lab_node(
        node_id="N5-NODE-35",
        batch_number=7,
        slug="conversation-milestone-lab-07",
        title="Conversation Lab: Shopping, Quantities & Frequency",
        display_order=35,
        prerequisites=["N5-NODE-34"],
        pedagogical_focus="5 extended single-topic branching chats (11 turns each) synthesizing Nodes 01-34: prices (百・千・万・円), native counters, classifier counters (人・枚・本・台・冊), duration, and frequency.",
        grammar_summary={
            "rule_id": "GR-N5-35",
            "name": "Conversation Lab: Shopping, Quantities & Frequency",
            "syntax_pattern": "[N] は いくらですか / [N] を [Num+Counter] ください / [Period] に [N] 回",
            "explanation": "Zero new vocabulary or kanji. 5 extended 11-turn branching chats strictly limited to Nodes 01-34.",
            "particle_mechanics": "Keeps bare duration (no に) distinct from frequency ([Period] に [N] 回) and reinforces classifier selection.",
        },
        chats=chats,
    )


def build_lab_40() -> Dict[str, Any]:
    """N5-NODE-40: Weekend Recaps & Past Events (strictly Nodes 01-39)."""
    chats = [
        # ------------------------------------------------------------------
        # CHAT-N5-40-01: Last Night's Movie & Dinner (11 user turns, 4 branches, 2 endings)
        # ------------------------------------------------------------------
        _chat(
            "CHAT-N5-40-01",
            "Last Night's Movie & Dinner",
            "Tanaka texts asking you to walk through last night's movie and dinner from evening to bedtime.",
            "Tanaka",
            "T",
            "Friend",
            {
                "t1": chat_turn(
                    [
                        chat_msg("おはようございます。", "Good morning."),
                        chat_msg("昨日、何をしましたか。", "What did you do yesterday evening?"),
                    ],
                    prompt="Tell Tanaka you watched a movie or met a friend (past tense!):",
                    options=[
                        chat_opt("o1", "映画を見ました。", "I watched a movie.", "correct", "t2a", branch_label="Movie", feedback="Past affirmative converts 見ます → 見ました."),
                        chat_opt("o2", "友達に会いました。", "I met a friend.", "correct", "t2b", branch_label="Met friend", feedback="会います takes に for the person met, plus past ました."),
                        chat_opt("o3", "映画を見ます。", "Uses non-past for yesterday.", "wrong", feedback="昨日 requires past tense 〜ました!"),
                    ],
                ),
                "t2a": chat_turn(
                    [chat_msg("いいですね！どこで映画を見ましたか。", "Nice! Where did you watch the movie?")],
                    prompt="Answer where you watched it (action site takes で!):",
                    options=[
                        chat_opt("o1", "家で映画を見ました。", "I watched the movie at home.", "correct", "t3", branch_label="At home", feedback="Location of an action takes で."),
                        chat_opt("o2", "駅の近くで見ました。", "I watched it near the station.", "correct", "t3", branch_label="Near station", feedback="Clean location で + past 見ました."),
                        chat_opt("o3", "家に見ました。", "Uses に instead of で.", "wrong", feedback="Action sites take で, never に."),
                    ],
                ),
                "t2b": chat_turn(
                    [chat_msg("誰に会いましたか。映画も見ましたか。", "Who did you meet? Did you watch a movie too?")],
                    prompt="Say you met a friend and watched a movie together:",
                    options=[
                        chat_opt("o1", "ケンさんに会いました。映画も見ました。", "I met Ken. We watched a movie too.", "correct", "t3", branch_label="Met Ken", feedback="Great combo of に会いました and additive も."),
                        chat_opt("o2", "友達と映画を見ました。", "I watched a movie with a friend.", "correct", "t3", branch_label="With friend", feedback="Companion particle と + past 見ました."),
                        chat_opt("o3", "友達に映画を見ます。", "Wrong particle and tense.", "wrong", feedback="Use と (with) and past tense 見ました."),
                    ],
                ),
                "t3": chat_turn(
                    [chat_msg("何時に見ましたか。", "What time did you watch it?")],
                    prompt="Answer with a clock time に + past tense:",
                    options=[
                        chat_opt("o1", "午後七時に見ました。", "I watched it at 7:00 PM.", "correct", "t4", branch_label="7:00 PM", feedback="Specific clock time takes に + past 見ました."),
                        chat_opt("o2", "夜の八時に見ました。", "I watched it at 8:00 at night.", "correct", "t4", branch_label="8:00 PM", feedback="Natural evening time expression."),
                        chat_opt("o3", "午後七時で見ました。", "Uses で instead of に.", "wrong", feedback="Clock times always take に."),
                    ],
                ),
                "t4": chat_turn(
                    [chat_msg("そのあと、晩ごはんを食べましたか。", "After that, did you eat dinner?")],
                    prompt="Answer whether you ate out or at home:",
                    options=[
                        chat_opt("o1", "はい、レストランで食べました。", "Yes, I ate at a restaurant.", "correct", "t5a", branch_label="Restaurant", feedback="Action site で + past 食べました."),
                        chat_opt("o2", "はい、家で食べました。", "Yes, I ate at home.", "correct", "t5b", branch_label="At home", feedback="Simple, accurate past reply."),
                        chat_opt("o3", "はい、食べます。", "Non-past tense.", "wrong", feedback="Keep last night's recap in past tense: 食べました."),
                    ],
                ),
                "t5a": chat_turn(
                    [chat_msg("何を食べましたか。", "What did you eat?")],
                    prompt="Give a partial list using や〜など or an exhaustive list with と:",
                    options=[
                        chat_opt("o1", "肉やサラダなどを食べました。", "I ate meat, salad, and so on.", "correct", "t6", branch_label="Partial や〜など", feedback="や〜など shows these are examples among other dishes."),
                        chat_opt("o2", "魚と野菜を食べました。", "I ate fish and vegetables.", "correct", "t6", branch_label="Exhaustive と", feedback="と indicates the complete list of what you ate."),
                        chat_opt("o3", "肉やサラダを食べます。", "Non-past tense.", "wrong", feedback="Use past tense 食べました for last night."),
                    ],
                ),
                "t5b": chat_turn(
                    [chat_msg("何を食べましたか。", "What did you eat?")],
                    prompt="Tell Tanaka what you ate using や〜など or と:",
                    options=[
                        chat_opt("o1", "カレーとサラダを食べました。", "I ate curry and salad.", "correct", "t6", branch_label="Exhaustive と", feedback="Exact exhaustive pairing with と."),
                        chat_opt("o2", "パンや果物などを食べました。", "I ate bread, fruit, and so on.", "correct", "t6", branch_label="Partial や〜など", feedback="Partial example list with や〜など."),
                        chat_opt("o3", "カレーとサラダを食べませんでした。", "Contradicts saying you ate at home.", "wrong", feedback="Use affirmative 食べました."),
                    ],
                ),
                "t6": chat_turn(
                    [chat_msg("コーヒーやジュースも飲みましたか。", "Did you drink coffee or juice too?")],
                    prompt="Answer yes or no using past tense:",
                    options=[
                        chat_opt("o1", "はい、コーヒーを飲みました。", "Yes, I drank coffee.", "correct", "t7", branch_label="Drank coffee", feedback="Clear past tense 飲みました."),
                        chat_opt("o2", "いいえ、何も飲みませんでした。", "No, I didn't drink anything.", "correct", "t7", branch_label="Nothing", feedback="何も pairs cleanly with past negative 〜ませんでした!"),
                        chat_opt("o3", "いいえ、飲みません。", "Non-past negative.", "wrong", feedback="Use past negative 飲みませんでした for last night."),
                    ],
                ),
                "t7": chat_turn(
                    [chat_msg("晩ごはんはいくらでしたか。", "How much was dinner?")],
                    prompt="Say the price with past copula でした:",
                    options=[
                        chat_opt("o1", "千二百円でした。", "It was 1,200 yen.", "correct", "t8a", branch_label="1,200 yen", feedback="Nouns and prices shift to past tense with でした!"),
                        chat_opt("o2", "二千円でした。", "It was 2,000 yen.", "correct", "t8b", branch_label="2,000 yen", feedback="Clean past copula でした."),
                        chat_opt("o3", "千二百円です。", "Uses non-past です.", "wrong", feedback="For last night's bill, use past copula でした."),
                    ],
                ),
                "t8a": chat_turn(
                    [chat_msg("千二百円でしたか！いいですね。", "It was 1,200 yen! Nice."), chat_msg("あとで、本も読みましたか。", "Later, did you read a book too?")],
                    prompt="Say you didn't read anything:",
                    options=[
                        chat_opt("o1", "いいえ、何も読みませんでした。", "No, I didn't read anything.", "correct", "t9", branch_label="何も + neg", feedback="Exact idiom 何も + past negative ませんでした."),
                        chat_opt("o2", "いいえ、本は読みませんでした。", "No, I didn't read a book.", "correct", "t9", branch_label="Contrast は", feedback="Contrastive は works smoothly with negative past."),
                        chat_opt("o3", "いいえ、何も読みました。", "何も requires a negative verb.", "wrong", feedback="Always pair 何も with negative 読みませんでした."),
                    ],
                ),
                "t8b": chat_turn(
                    [chat_msg("二千円でしたか。写真を撮りませんでしたか。", "2,000 yen. Didn't you take photos?")],
                    prompt="Answer yes or no about taking photos:",
                    options=[
                        chat_opt("o1", "はい、少し撮りました。", "Yes, I took a few.", "correct", "t9", branch_label="Took some", feedback="Past affirmative 撮りました."),
                        chat_opt("o2", "いいえ、撮りませんでした。", "No, I didn't take any.", "correct", "t9", branch_label="None", feedback="Clean past negative 撮りませんでした."),
                        chat_opt("o3", "はい、写真を見ませんでした。", "Wrong verb.", "wrong", feedback="Use 撮りました (took) or 撮りませんでした."),
                    ],
                ),
                "t9": chat_turn(
                    [chat_msg("何時に寝ましたか。", "What time did you go to sleep?")],
                    prompt="Answer with clock time に + 寝ました:",
                    options=[
                        chat_opt("o1", "十一時半に寝ました。", "I went to sleep at 11:30.", "correct", "t10", branch_label="11:30", feedback="Specific clock time に + past 寝ました."),
                        chat_opt("o2", "十二時に寝ました。", "I went to sleep at 12:00.", "correct", "t10", branch_label="12:00", feedback="Clean past routine reply."),
                        chat_opt("o3", "十一時半に寝ます。", "Non-past tense.", "wrong", feedback="Use past tense 寝ました for last night."),
                    ],
                ),
                "t10": chat_turn(
                    [chat_msg("昨日は仕事でしたか。休みでしたか。", "Was yesterday work? Or a day off?")],
                    prompt="Answer using past copula でした / ではありませんでした:",
                    options=[
                        chat_opt("o1", "仕事ではありませんでした。休みでした。", "It wasn't work. It was a day off.", "correct", "t11a", branch_label="Day off", feedback="Great contrast of ではありませんでした and でした."),
                        chat_opt("o2", "仕事でした。", "It was work.", "correct", "t11b", branch_label="Work day", feedback="Simple, accurate past copula."),
                        chat_opt("o3", "仕事ではありません。", "Non-past negative.", "wrong", feedback="For yesterday, use ではありませんでした."),
                    ],
                ),
                "t11a": chat_turn(
                    [chat_msg("休みでしたか！いいですね。また映画を見ますか。", "A day off! Nice. Will you watch a movie again?")],
                    prompt="Reply about next weekend using non-past:",
                    options=[
                        chat_opt("o1", "はい、来週も友達と見ます。", "Yes, I'll watch one with a friend next week too.", "correct", "end_a", branch_label="Next week", feedback="Clean switch back to non-past for 来週 (no に!)."),
                        chat_opt("o2", "はい、日曜日に見ます。", "Yes, I'll watch one on Sunday.", "correct", "end_a", branch_label="Sunday", feedback="Specific weekday takes に."),
                        chat_opt("o3", "はい、来週に見ました。", "Past tense for next week.", "wrong", feedback="Use non-past 見ます and drop に after 来週."),
                    ],
                ),
                "t11b": chat_turn(
                    [chat_msg("仕事のあと、映画と晩ごはん！よかったですね。", "Movie and dinner after work! Sounds nice.")],
                    prompt="Agree and say thank you:",
                    options=[
                        chat_opt("o1", "はい、ありがとうございました。こんどいっしょに行きましょう。", "Yes, thank you. Let's go together next time (uses untaught 〜ましょう).", "wrong", feedback="Use known forms like いっしょに行きます / ありがとうございます."),
                        chat_opt("o2", "はい、ありがとうございます。田中さんはどうでしたか。", "Yes, thank you. How about you, Tanaka?", "correct", "end_b", branch_label="Ask back", feedback="Natural past-tense check-in back to Tanaka!"),
                        chat_opt("o3", "はい、ありがとうございます。", "Yes, thank you!", "correct", "end_b", branch_label="Warm thanks", feedback="Clean, polite wrap-up."),
                    ],
                ),
                "end_a": chat_turn(
                    [chat_msg("いいですね！また話します。", "Nice! Let's talk again soon!")],
                    is_end=True,
                    end_summary="Great movie-night recap — 〜ました, 〜ませんでした, and でした/ではありませんでした mastered!",
                ),
                "end_b": chat_turn(
                    [chat_msg("私は家で音楽を聞きました。ありがとうございます！", "I listened to music at home. Thanks!")],
                    is_end=True,
                    end_summary="Natural evening recap switching smoothly between past tense and future plans!",
                ),
            },
        ),
        # ------------------------------------------------------------------
        # CHAT-N5-40-02: Rainy vs Clear Sunday (11 user turns, 4 branches, 2 endings)
        # ------------------------------------------------------------------
        _chat(
            "CHAT-N5-40-02",
            "Rainy vs Clear Sunday",
            "Lisa asks how the weather was on Sunday and walks through your rainy or sunny day.",
            "Lisa",
            "L",
            "Friend",
            {
                "t1": chat_turn(
                    [
                        chat_msg("おはようございます。", "Good morning."),
                        chat_msg("日曜日の天気はどうでしたか。", "How was the weather on Sunday?"),
                    ],
                    prompt="Answer using past copula でした or ではありませんでした:",
                    options=[
                        chat_opt("o1", "雨でした。", "It was rainy.", "correct", "t2a", branch_label="Rainy", feedback="Past affirmative copula for nouns is でした."),
                        chat_opt("o2", "雨ではありませんでした。はれでした。", "It wasn't rainy. It was sunny.", "correct", "t2b", branch_label="Sunny", feedback="Great pair of ではありませんでした and でした."),
                        chat_opt("o3", "雨です。", "Non-past tense for Sunday.", "wrong", feedback="Since Sunday has passed, use でした."),
                    ],
                ),
                "t2a": chat_turn(
                    [chat_msg("雨でしたか。どこへ行きましたか。", "Oh, it was rainy. Where did you go?")],
                    prompt="Say you didn't go anywhere (どこへも〜ませんでした):",
                    options=[
                        chat_opt("o1", "どこへも行きませんでした。", "I didn't go anywhere.", "correct", "t3", branch_label="どこへも + neg", feedback="Exact negative idiom: どこへも + past negative!"),
                        chat_opt("o2", "どこにも行きませんでした。", "I didn't go anywhere.", "correct", "t3", branch_label="どこにも + neg", feedback="どこにも works cleanly with past negatives too."),
                        chat_opt("o3", "どこへ行きました。", "Missing も and negative.", "wrong", feedback="To say 'nowhere', use どこへも + 行きませんでした."),
                    ],
                ),
                "t2b": chat_turn(
                    [chat_msg("はれでしたか！いいですね。どこへ行きましたか。", "Sunny! Nice. Where did you go?")],
                    prompt="Tell Lisa you went to the park with past 行きました:",
                    options=[
                        chat_opt("o1", "公園へ行きました。", "I went to the park.", "correct", "t3", branch_label="Park", feedback="Motion vector へ + past 行きました."),
                        chat_opt("o2", "友達と公園へ行きました。", "I went to the park with a friend.", "correct", "t3", branch_label="With friend", feedback="Combines companion と with past 行きました."),
                        chat_opt("o3", "公園へ行きます。", "Non-past tense.", "wrong", feedback="Use past tense 行きました for Sunday."),
                    ],
                ),
                "t3": chat_turn(
                    [chat_msg("午前はどうでしたか。はれでしたか。くもりでしたか。", "How was the morning? Sunny or cloudy?")],
                    prompt="Say whether the morning was cloudy or sunny:",
                    options=[
                        chat_opt("o1", "午前は曇りでした。", "The morning was cloudy.", "correct", "t4", branch_label="Cloudy", feedback="Past copula でした with 曇り."),
                        chat_opt("o2", "午前は雨ではありませんでした。", "It wasn't rainy in the morning.", "correct", "t4", branch_label="Not rainy", feedback="Accurate past negative copula."),
                        chat_opt("o3", "午前は曇りです。", "Non-past tense.", "wrong", feedback="Keep the Sunday recap in past tense: でした."),
                    ],
                ),
                "t4": chat_turn(
                    [chat_msg("午前、何をしましたか。", "What did you do in the morning?")],
                    prompt="Say what you did in the morning (past 〜ました):",
                    options=[
                        chat_opt("o1", "家で音楽を聞きました。", "I listened to music at home.", "correct", "t5a", branch_label="Music", feedback="Action site で + past 聞きました."),
                        chat_opt("o2", "公園で写真を撮りました。", "I took photos at the park.", "correct", "t5b", branch_label="Photos", feedback="Clean 写真を撮りました."),
                        chat_opt("o3", "家で音楽を見ました。", "Uses 見ました for music.", "wrong", feedback="Use 聞きました for listening to music."),
                    ],
                ),
                "t5a": chat_turn(
                    [chat_msg("音楽、いいですね！テレビも見ましたか。", "Music, nice! Did you watch TV too?")],
                    prompt="Answer yes or no in past tense:",
                    options=[
                        chat_opt("o1", "いいえ、見ませんでした。", "No, I didn't watch it.", "correct", "t6", branch_label="Didn't watch", feedback="Clean past negative 〜ませんでした."),
                        chat_opt("o2", "はい、一時間見ました。", "Yes, I watched for one hour.", "correct", "t6", branch_label="Watched 1 hr", feedback="Duration 一時間 (no に!) + past 見ました."),
                        chat_opt("o3", "いいえ、見ません。", "Non-past negative.", "wrong", feedback="Use past negative 見ませんでした."),
                    ],
                ),
                "t5b": chat_turn(
                    [chat_msg("何枚写真を撮りましたか。", "How many photos did you take?")],
                    prompt="Count photos with the flat counter 枚 + past 撮りました:",
                    options=[
                        chat_opt("o1", "十枚撮りました。", "I took ten photos.", "correct", "t6", branch_label="Ten photos", feedback="Flat photographs take the counter 枚!"),
                        chat_opt("o2", "二十枚くらい撮りました。", "I took about twenty photos.", "correct", "t6", branch_label="About 20", feedback="Clean counter 枚 + くらい + past verb."),
                        chat_opt("o3", "十本撮りました。", "Uses 本 for photos.", "wrong", feedback="Photographs are flat — use 枚, not 本."),
                    ],
                ),
                "t6": chat_turn(
                    [chat_msg("昼ごはんは何を食べましたか。", "What did you eat for lunch?")],
                    prompt="List lunch items using と or や〜など:",
                    options=[
                        chat_opt("o1", "パンとサラダを食べました。", "I ate bread and salad.", "correct", "t7", branch_label="With と", feedback="Clean exhaustive list using と + past verb 食べました."),
                        chat_opt("o2", "パンとサラダなどを食べました。", "I ate bread, salad, and so on.", "correct", "t7", branch_label="Partial や/など", feedback="Check particle: use や with など (パンやサラダなど)!"),
                        chat_opt("o3", "パンとサラダを食べませんでした。", "Oddly answers 'what did you eat?' with negative.", "wrong", feedback="Answer with affirmative 食べました."),
                    ],
                ),
                "t7": chat_turn(
                    [chat_msg("午後は誰かに会いましたか。", "Did you meet anyone in the afternoon?")],
                    prompt="Say you didn't meet anyone OR you met your brother:",
                    options=[
                        chat_opt("o1", "いいえ、誰にも会いませんでした。", "No, I didn't meet anyone.", "correct", "t8a", branch_label="Nobody", feedback="Full negative idiom 誰にも + ませんでした!"),
                        chat_opt("o2", "はい、兄に会いました。", "Yes, I met my older brother.", "correct", "t8b", branch_label="Met brother", feedback="会います always marks the person with に."),
                        chat_opt("o3", "いいえ、誰に会いました。", "Missing も and negative.", "wrong", feedback="To say 'nobody', use 誰にも + 会いませんでした."),
                    ],
                ),
                "t8a": chat_turn(
                    [chat_msg("しずかな日でしたね。勉強もしましたか。", "Sounds like a calm day. Did you study too?")],
                    prompt="Answer with past 勉強しました or 勉強しませんでした:",
                    options=[
                        chat_opt("o1", "はい、二時間勉強しました。", "Yes, I studied for two hours.", "correct", "t9", branch_label="Studied 2 hr", feedback="Duration 二時間 takes no に."),
                        chat_opt("o2", "いいえ、何も勉強しませんでした。", "No, I didn't study anything.", "correct", "t9", branch_label="Didn't study", feedback="何も + past negative ませんでした."),
                        chat_opt("o3", "はい、二時間に勉強しました。", "Adds に after duration.", "wrong", feedback="Never add に after a duration like 二時間."),
                    ],
                ),
                "t8b": chat_turn(
                    [chat_msg("お兄さんと何をしましたか。", "What did you do with your older brother?")],
                    prompt="Say you went to a cafe or ate dinner:",
                    options=[
                        chat_opt("o1", "カフェでコーヒーを飲みました。", "We drank coffee at a cafe.", "correct", "t9", branch_label="Cafe", feedback="Action site で + past 飲みました."),
                        chat_opt("o2", "レストランで晩ごはんを食べました。", "We ate dinner at a restaurant.", "correct", "t9", branch_label="Dinner", feedback="Clean location で + past verb."),
                        chat_opt("o3", "カフェにコーヒーを飲みました。", "Uses に instead of で.", "wrong", feedback="Action sites take で, never に."),
                    ],
                ),
                "t9": chat_turn(
                    [chat_msg("日曜日は何か買いましたか。", "Did you buy anything on Sunday?")],
                    prompt="Say you bought nothing OR bought cake/fruit:",
                    options=[
                        chat_opt("o1", "いいえ、何も買いませんでした。", "No, I didn't buy anything.", "correct", "t10", branch_label="Nothing", feedback="Exact negative idiom 何も + ませんでした."),
                        chat_opt("o2", "はい、果物やケーキなどを買いました。", "Yes, I bought fruit, cake, and so on.", "correct", "t10", branch_label="Partial や〜など", feedback="Non-exhaustive example list with や〜など."),
                        chat_opt("o3", "いいえ、何も買いました。", "何も requires negative.", "wrong", feedback="Always pair 何も with negative 買いませんでした."),
                    ],
                ),
                "t10": chat_turn(
                    [chat_msg("晩ごはんは肉と魚と、何を食べましたか。", "For dinner, did you eat meat, fish, or something else?")],
                    prompt="Answer with と (exhaustive) or や〜など (partial):",
                    options=[
                        chat_opt("o1", "魚と野菜を食べました。", "I ate fish and vegetables.", "correct", "t11a", branch_label="Fish & veg", feedback="Exhaustive list with と."),
                        chat_opt("o2", "肉や野菜などを食べました。", "I ate meat, vegetables, and so on.", "correct", "t11b", branch_label="Meat, veg, etc.", feedback="Non-exhaustive list with や〜など."),
                        chat_opt("o3", "魚と野菜を食べます。", "Non-past tense.", "wrong", feedback="Use past 食べました for Sunday's dinner."),
                    ],
                ),
                "t11a": chat_turn(
                    [chat_msg("いい日曜日でしたね！何時に寝ましたか。", "Sounds like a nice Sunday! What time did you sleep?")],
                    prompt="Tell Lisa your Sunday bedtime in past tense:",
                    options=[
                        chat_opt("o1", "十時に寝ました。", "I went to sleep at 10:00.", "correct", "end_a", branch_label="10:00", feedback="Specific clock time に + past 寝ました."),
                        chat_opt("o2", "十一時ごろ寝ました。", "I went to sleep around 11:00.", "correct", "end_a", branch_label="Around 11:00", feedback="ごろ naturally expresses 'around' a time."),
                        chat_opt("o3", "十時で寝ました。", "Uses で instead of に.", "wrong", feedback="Specific clock times take に, never で."),
                    ],
                ),
                "t11b": chat_turn(
                    [chat_msg("肉や野菜、いいですね！月曜日は仕事でしたか。", "Meat and veggies, nice! Was Monday work?")],
                    prompt="Answer using past copula でした / ではありませんでした:",
                    options=[
                        chat_opt("o1", "はい、仕事でした。", "Yes, it was work.", "correct", "end_b", branch_label="Work", feedback="Clean past copula でした."),
                        chat_opt("o2", "いいえ、休みでした。", "No, it was a day off.", "correct", "end_b", branch_label="Day off", feedback="Accurate past copula."),
                        chat_opt("o3", "はい、仕事です。", "Non-past tense.", "wrong", feedback="Use past copula でした."),
                    ],
                ),
                "end_a": chat_turn(
                    [chat_msg("ありがとうございます！また話します。", "Thanks! Talk to you again!")],
                    is_end=True,
                    end_summary="Complete Sunday recap — でした/ではありませんでした and どこへも/誰にも/何も nailed!",
                ),
                "end_b": chat_turn(
                    [chat_msg("わかりました。ありがとうございます！", "Got it. Thanks!")],
                    is_end=True,
                    end_summary="Sunny-day recap mastered with や〜など, 枚, and past copula!",
                ),
            },
        ),
        # ------------------------------------------------------------------
        # CHAT-N5-40-03: Supermarket Grocery Haul (11 user turns, 4 branches, 2 endings)
        # ------------------------------------------------------------------
        _chat(
            "CHAT-N5-40-03",
            "Supermarket Grocery Haul",
            "Your roommate Ken texts asking everything you bought at the supermarket or department store.",
            "Ken",
            "K",
            "Roommate",
            {
                "t1": chat_turn(
                    [
                        chat_msg("おかえりなさい！", "Welcome back!"),
                        chat_msg("今日、スーパーへ行きましたか。", "Did you go to the supermarket today?"),
                    ],
                    prompt="Confirm going to the supermarket or department store:",
                    options=[
                        chat_opt("o1", "はい、スーパーへ行きました。", "Yes, I went to the supermarket.", "correct", "t2a", branch_label="Supermarket", feedback="Past affirmative 行きました with へ."),
                        chat_opt("o2", "いいえ、デパートへ行きました。", "No, I went to the department store.", "correct", "t2b", branch_label="Dept store", feedback="Clear correction using デパート + へ + 行きました."),
                        chat_opt("o3", "はい、スーパーへ行きます。", "Non-past tense.", "wrong", feedback="Since shopping is finished, use past 行きました."),
                    ],
                ),
                "t2a": chat_turn(
                    [chat_msg("スーパーで何を買いましたか。", "What did you buy at the supermarket?")],
                    prompt="Give a partial list with や〜など or an exact list with と:",
                    options=[
                        chat_opt("o1", "果物や野菜などを買いました。", "I bought fruit, vegetables, and so on.", "correct", "t3", branch_label="Partial や〜など", feedback="や〜など flags representative items (non-exhaustive)."),
                        chat_opt("o2", "肉と魚を買いました。", "I bought meat and fish.", "correct", "t3", branch_label="Exhaustive と", feedback="と flags the complete list of items."),
                        chat_opt("o3", "果物や野菜を買います。", "Non-past tense.", "wrong", feedback="Use past 買いました."),
                    ],
                ),
                "t2b": chat_turn(
                    [chat_msg("デパートですか！食べ物も買いましたか。", "The department store! Did you buy food too?")],
                    prompt="Tell Ken what food you bought using や〜など or と:",
                    options=[
                        chat_opt("o1", "肉や果物などを買いました。", "I bought meat, fruit, and so on.", "correct", "t3", branch_label="Partial や〜など", feedback="Non-exhaustive example list."),
                        chat_opt("o2", "魚と果物を買いました。", "I bought fish and fruit.", "correct", "t3", branch_label="Exhaustive と", feedback="Exact exhaustive list with と."),
                        chat_opt("o3", "肉や果物を買いませんでした。", "Use affirmative to answer what you bought.", "wrong", feedback="Give the food items with 買いました."),
                    ],
                ),
                "t3": chat_turn(
                    [chat_msg("果物は何を買いましたか。", "What fruit did you buy?")],
                    prompt="Tell Ken you bought bananas (only katakana fruit unlocked!):",
                    options=[
                        chat_opt("o1", "バナナを買いました。", "I bought bananas.", "correct", "t4", branch_label="Bananas", feedback="Accurate past verb 買いました."),
                        chat_opt("o2", "バナナを五本買いました。", "I bought five bananas.", "correct", "t4", branch_label="Counter 本", feedback="Long curved items like bananas take 本!"),
                        chat_opt("o3", "バナナを五枚買いました。", "Uses 枚 for bananas.", "wrong", feedback="枚 is for flat objects; bananas take 本 or つ."),
                    ],
                ),
                "t4": chat_turn(
                    [chat_msg("魚も買いましたか。", "Did you buy fish too?")],
                    prompt="Say you didn't buy fish OR you bought fish:",
                    options=[
                        chat_opt("o1", "いいえ、魚は買いませんでした。", "No, I didn't buy fish.", "correct", "t5a", branch_label="No fish", feedback="Contrastive は + past negative ませんでした."),
                        chat_opt("o2", "はい、魚を二つ買いました。", "Yes, I bought two pieces of fish.", "correct", "t5b", branch_label="Bought fish", feedback="Clean native counter + past 買いました."),
                        chat_opt("o3", "はい、買いませんでした。", "はい contradicts negative.", "wrong", feedback="Use いいえ when answering 'no, I didn't.'"),
                    ],
                ),
                "t5a": chat_turn(
                    [chat_msg("わかりました。肉と野菜だけですね。", "Got it. Just meat and vegetables then."), chat_msg("飲み物も買いましたか。", "Did you buy drinks too?")],
                    prompt="Say what drinks you bought with と or や〜など:",
                    options=[
                        chat_opt("o1", "ミルクとジュースを買いました。", "I bought milk and juice.", "correct", "t6", branch_label="Exhaustive と", feedback="と indicates you bought exactly milk and juice."),
                        chat_opt("o2", "コーヒーやお茶などを買いました。", "I bought coffee, tea, and so on.", "correct", "t6", branch_label="Partial や〜など", feedback="や〜など marks examples among other drinks."),
                        chat_opt("o3", "ミルクとジュースを飲みました。", "Answers 'bought?' with 'drank'.", "wrong", feedback="Use 買いました (bought) to answer 買いましたか."),
                    ],
                ),
                "t5b": chat_turn(
                    [chat_msg("いいですね！野菜も買いましたか。", "Nice! Did you buy vegetables too?")],
                    prompt="Answer yes or no in past tense:",
                    options=[
                        chat_opt("o1", "はい、野菜も買いました。", "Yes, I bought vegetables too.", "correct", "t6", branch_label="Also veg", feedback="Additive も + past 買いました."),
                        chat_opt("o2", "いいえ、野菜は買いませんでした。", "No, I didn't buy vegetables.", "correct", "t6", branch_label="No veg", feedback="Contrastive は + past negative."),
                        chat_opt("o3", "はい、野菜も買いません。", "Contradicts はい and non-past.", "wrong", feedback="Use affirmative past 買いました."),
                    ],
                ),
                "t6": chat_turn(
                    [chat_msg("パンやケーキも買いましたか。", "Did you buy bread or cake too?")],
                    prompt="Answer using counters and past tense:",
                    options=[
                        chat_opt("o1", "パンを三つ買いました。ケーキは買いませんでした。", "I bought three breads. I didn't buy cake.", "correct", "t7", branch_label="Bread only", feedback="Great contrast of ました and は〜ませんでした!"),
                        chat_opt("o2", "いいえ、何も買いませんでした。", "No, I didn't buy anything.", "correct", "t7", branch_label="Neither", feedback="何も + past negative ませんでした."),
                        chat_opt("o3", "パンを三枚買いました。", "Uses 枚 for bread.", "wrong", feedback="Use native counter 三つ for bread pieces/loaves."),
                    ],
                ),
                "t7": chat_turn(
                    [chat_msg("全部でいくらでしたか。", "How much was it altogether?")],
                    prompt="Give the total using past copula でした:",
                    options=[
                        chat_opt("o1", "四千二百円でした。", "It was 4,200 yen.", "correct", "t8a", branch_label="4,200 yen", feedback="Clean large number + past copula でした."),
                        chat_opt("o2", "千八百円でした。", "It was 1,800 yen.", "correct", "t8b", branch_label="1,800 yen", feedback="Accurate 百/千 price + でした."),
                        chat_opt("o3", "四千二百円です。", "Uses non-past です.", "wrong", feedback="Match the past question でしたか with でした."),
                    ],
                ),
                "t8a": chat_turn(
                    [chat_msg("四千二百円！多いですね。バスで帰りましたか。", "4,200 yen! That's a lot. Did you come home by bus?")],
                    prompt="Answer how you got home (past tense!):",
                    options=[
                        chat_opt("o1", "はい、バスで帰りました。", "Yes, I came home by bus.", "correct", "t9", branch_label="By bus", feedback="Transport で + past 帰りました."),
                        chat_opt("o2", "いいえ、タクシーで帰りました。", "No, I came home by taxi.", "correct", "t9", branch_label="By taxi", feedback="Clear correction + transport で."),
                        chat_opt("o3", "はい、バスに帰りました。", "Uses に instead of で.", "wrong", feedback="Vehicles take で, not に."),
                    ],
                ),
                "t8b": chat_turn(
                    [chat_msg("千八百円！少しだけですね。歩いて帰りましたか。", "1,800 yen! Just a little. Did you walk home?")],
                    prompt="Confirm walking (no で after 歩いて!):",
                    options=[
                        chat_opt("o1", "はい、歩いて帰りました。", "Yes, I walked home.", "correct", "t9", branch_label="Walked", feedback="歩いて takes zero で before 帰りました."),
                        chat_opt("o2", "いいえ、自転車で帰りました。", "No, I biked home.", "correct", "t9", branch_label="By bike", feedback="Bicycle takes で before 帰りました."),
                        chat_opt("o3", "はい、歩いてで帰りました。", "Adds で after 歩いて.", "wrong", feedback="Never add で after 歩いて."),
                    ],
                ),
                "t9": chat_turn(
                    [chat_msg("一人で行きましたか。", "Did you go alone?")],
                    prompt="Answer 一人で or with a family member/friend:",
                    options=[
                        chat_opt("o1", "はい、一人で行きました。", "Yes, I went alone.", "correct", "t10", branch_label="Alone", feedback="一人 takes で to mean 'by oneself'."),
                        chat_opt("o2", "いいえ、母と行きました。", "No, I went with my mother.", "correct", "t10", branch_label="With mom", feedback="Companion takes と before 行きました."),
                        chat_opt("o3", "はい、一人と行きました。", "Uses と with 一人.", "wrong", feedback="Say 一人で (alone), never 一人と."),
                    ],
                ),
                "t10": chat_turn(
                    [chat_msg("昨日の買い物は雨でしたか。", "Was it raining during yesterday's shopping? / Earlier?")],
                    prompt="Answer with past copula でした / ではありませんでした:",
                    options=[
                        chat_opt("o1", "いいえ、雨ではありませんでした。", "No, it wasn't rainy.", "correct", "t11a", branch_label="Not rainy", feedback="Accurate past negative copula."),
                        chat_opt("o2", "はい、少し雨でした。", "Yes, it rained a little.", "correct", "t11b", branch_label="Light rain", feedback="Clean past copula でした."),
                        chat_opt("o3", "いいえ、雨ではありません。", "Non-past negative.", "wrong", feedback="Use past negative ではありませんでした."),
                    ],
                ),
                "t11a": chat_turn(
                    [chat_msg("よかったですね！今夜の晩ごはんは何を食べますか。", "Nice! What will we eat for dinner tonight?")],
                    prompt="Switch to non-past for tonight's dinner:",
                    options=[
                        chat_opt("o1", "肉と野菜を食べます。", "We'll eat meat and vegetables.", "correct", "end_a", branch_label="Meat & veg", feedback="Clean switch to non-past 食べます for tonight!"),
                        chat_opt("o2", "カレーやサラダなどを食べます。", "We'll eat curry, salad, and so on.", "correct", "end_a", branch_label="Curry & salad", feedback="Partial list with や〜など in non-past."),
                        chat_opt("o3", "肉と野菜を食べました。", "Uses past tense for tonight's plan.", "wrong", feedback="Since dinner is later tonight, use non-past 食べます."),
                    ],
                ),
                "t11b": chat_turn(
                    [chat_msg("雨でしたか。ありがとうございます！今夜は魚ですか。", "Oh, it rained. Thanks! Is tonight fish?")],
                    prompt="Confirm tonight's dinner menu:",
                    options=[
                        chat_opt("o1", "はい、魚と野菜です。", "Yes, fish and vegetables.", "correct", "end_b", branch_label="Fish & veg", feedback="Clean present nominal reply."),
                        chat_opt("o2", "いいえ、今日はカレーを食べます。", "No, we'll eat curry today.", "correct", "end_b", branch_label="Curry", feedback="Zero に after 今日, non-past 食べます."),
                        chat_opt("o3", "はい、魚と野菜でした。", "Uses past copula for tonight.", "wrong", feedback="Tonight hasn't happened yet — use です."),
                    ],
                ),
                "end_a": chat_turn(
                    [chat_msg("ありがとうございます！楽しみです。", "Thanks! Looking forward to it!")],
                    is_end=True,
                    end_summary="Full grocery haul recapped — exhaustive と vs partial や〜など mastered!",
                ),
                "end_b": chat_turn(
                    [chat_msg("わかりました！ありがとうございます。", "Got it! Thanks!")],
                    is_end=True,
                    end_summary="Smooth shopping check-in across past tense, counters, and food lists!",
                ),
            },
        ),
        # ------------------------------------------------------------------
        # CHAT-N5-40-04: Yesterday's Work vs Day Off (11 user turns, 4 branches, 2 endings)
        # ------------------------------------------------------------------
        _chat(
            "CHAT-N5-40-04",
            "Yesterday's Work vs Day Off",
            "Emma checks in on whether yesterday was a workday or a day off and recaps your whole day.",
            "Emma",
            "E",
            "Friend",
            {
                "t1": chat_turn(
                    [
                        chat_msg("こんにちは！", "Hi!"),
                        chat_msg("昨日は仕事でしたか。", "Was yesterday work?"),
                    ],
                    prompt="Answer using past copula でした or ではありませんでした:",
                    options=[
                        chat_opt("o1", "はい、仕事でした。", "Yes, it was work.", "correct", "t2a", branch_label="Work day", feedback="Clean past affirmative copula でした."),
                        chat_opt("o2", "いいえ、仕事ではありませんでした。休みでした。", "No, it wasn't work. It was a day off.", "correct", "t2b", branch_label="Day off", feedback="Great contrast of ではありませんでした and でした."),
                        chat_opt("o3", "いいえ、仕事ではありません。", "Uses present negative for yesterday.", "wrong", feedback="For yesterday, use ではありませんでした / じゃありませんでした."),
                    ],
                ),
                "t2a": chat_turn(
                    [chat_msg("仕事でしたか。何時に起きましたか。", "Work, got it. What time did you wake up?")],
                    prompt="Give an early morning wake-up time in past tense:",
                    options=[
                        chat_opt("o1", "午前六時半に起きました。", "I woke up at 6:30 AM.", "correct", "t3", branch_label="6:30 AM", feedback="Clock time に + past 起きました."),
                        chat_opt("o2", "七時に起きました。", "I woke up at 7:00.", "correct", "t3", branch_label="7:00", feedback="Specific time takes に."),
                        chat_opt("o3", "七時に起きます。", "Non-past tense.", "wrong", feedback="Use past 起きました for yesterday."),
                    ],
                ),
                "t2b": chat_turn(
                    [chat_msg("休みでしたか！いいですね。何時に起きましたか。", "A day off! Nice. What time did you wake up?")],
                    prompt="Give a relaxed wake-up time in past tense:",
                    options=[
                        chat_opt("o1", "九時に起きました。", "I woke up at 9:00.", "correct", "t3", branch_label="9:00", feedback="Clock time に + past 起きました."),
                        chat_opt("o2", "十時半に起きました。", "I woke up at 10:30.", "correct", "t3", branch_label="10:30", feedback="Natural past routine reply."),
                        chat_opt("o3", "九時で起きました。", "Uses で instead of に.", "wrong", feedback="Clock times always take に."),
                    ],
                ),
                "t3": chat_turn(
                    [chat_msg("朝、何を食べましたか。", "What did you eat in the morning?")],
                    prompt="Answer with past 食べました (or didn't eat):",
                    options=[
                        chat_opt("o1", "パンと果物を食べました。", "I ate bread and fruit.", "correct", "t4", branch_label="Bread & fruit", feedback="Exhaustive と + past 食べました."),
                        chat_opt("o2", "何も食べませんでした。", "I didn't eat anything.", "correct", "t4", branch_label="Skipped", feedback="何も + past negative ませんでした!"),
                        chat_opt("o3", "何も食べました。", "何も requires a negative verb.", "wrong", feedback="Always pair 何も with negative 食べませんでした."),
                    ],
                ),
                "t4": chat_turn(
                    [chat_msg("午前中、何をしましたか。", "What did you do during the morning?")],
                    prompt="Answer using past tense:",
                    options=[
                        chat_opt("o1", "九時から十二時まで働きました。", "I worked from 9:00 to 12:00.", "correct", "t5a", branch_label="Worked", feedback="Clean から〜まで span with past 働きました."),
                        chat_opt("o2", "音楽を聞きました。本も読みました。", "I listened to music. I read books too.", "correct", "t5b", branch_label="Relaxed", feedback="Natural past verbs joined with も."),
                        chat_opt("o3", "九時から十二時まで働きます。", "Non-past tense.", "wrong", feedback="Use past 働きました for yesterday."),
                    ],
                ),
                "t5a": chat_turn(
                    [chat_msg("メールもたくさん書きましたか。", "Did you write lots of emails too?")],
                    prompt="Answer with past 書きました or 書きませんでした:",
                    options=[
                        chat_opt("o1", "はい、メールをたくさん書きました。", "Yes, I wrote lots of emails.", "correct", "t6", branch_label="Lots of email", feedback="Clean past verb 書きました."),
                        chat_opt("o2", "いいえ、三つだけ書きました。", "No, I only wrote three.", "correct", "t6", branch_label="Only three", feedback="Combines native counter + だけ + past verb."),
                        chat_opt("o3", "はい、メールを書きます。", "Non-past tense.", "wrong", feedback="Keep past tense: 書きました."),
                    ],
                ),
                "t5b": chat_turn(
                    [chat_msg("いいですね！何時間本を読みましたか。", "Nice! How many hours did you read?")],
                    prompt="Give a duration with NO に:",
                    options=[
                        chat_opt("o1", "二時間読みました。", "I read for two hours.", "correct", "t6", branch_label="2 hours", feedback="Bare duration takes zero に."),
                        chat_opt("o2", "一時間だけ読みました。", "I read for only one hour.", "correct", "t6", branch_label="1 hour only", feedback="Duration + だけ with no に."),
                        chat_opt("o3", "二時間に読みました。", "Adds に after duration.", "wrong", feedback="Never add に after a duration like 二時間."),
                    ],
                ),
                "t6": chat_turn(
                    [chat_msg("昼ごはんはどこで食べましたか。", "Where did you eat lunch?")],
                    prompt="Answer using action location で + past verb:",
                    options=[
                        chat_opt("o1", "駅の近くのレストランで食べました。", "I ate at a restaurant near the station.", "correct", "t7", branch_label="Restaurant", feedback="Action site で + past 食べました."),
                        chat_opt("o2", "家で食べました。", "I ate at home.", "correct", "t7", branch_label="At home", feedback="Simple and natural past reply."),
                        chat_opt("o3", "家に食べました。", "Uses に instead of で.", "wrong", feedback="Eating is an action, so the place takes で."),
                    ],
                ),
                "t7": chat_turn(
                    [chat_msg("午後は誰かに会いましたか。", "Did you meet anyone in the afternoon?")],
                    prompt="Say you met someone OR met nobody:",
                    options=[
                        chat_opt("o1", "はい、友達に会いました。", "Yes, I met a friend.", "correct", "t8a", branch_label="Met friend", feedback="会います takes に for the person met."),
                        chat_opt("o2", "いいえ、誰にも会いませんでした。", "No, I didn't meet anyone.", "correct", "t8b", branch_label="Nobody", feedback="誰にも + past negative ませんでした!"),
                        chat_opt("o3", "はい、友達を会いました。", "Uses を instead of に.", "wrong", feedback="会う always takes に, never を."),
                    ],
                ),
                "t8a": chat_turn(
                    [chat_msg("友達とカフェへ行きましたか。", "Did you go to a cafe with your friend?")],
                    prompt="Confirm yes or no in past tense:",
                    options=[
                        chat_opt("o1", "はい、カフェでコーヒーを飲みました。", "Yes, we drank coffee at a cafe.", "correct", "t9", branch_label="Cafe coffee", feedback="Location で + past 飲みました."),
                        chat_opt("o2", "いいえ、カフェへは行きませんでした。", "No, we didn't go to a cafe.", "correct", "t9", branch_label="Didn't go", feedback="Clean past negative 行きませんでした."),
                        chat_opt("o3", "はい、カフェでコーヒーを飲みます。", "Non-past tense.", "wrong", feedback="Keep yesterday in past tense: 飲みました."),
                    ],
                ),
                "t8b": chat_turn(
                    [chat_msg("午後は映画を見ましたか。", "Did you watch a movie in the afternoon?")],
                    prompt="Answer yes or no in past tense:",
                    options=[
                        chat_opt("o1", "いいえ、見ませんでした。音楽を聞きました。", "No, I didn't watch one. I listened to music.", "correct", "t9", branch_label="Music instead", feedback="Great pair of ませんでした and ました."),
                        chat_opt("o2", "はい、映画を一つ見ました。", "Yes, I watched one movie.", "correct", "t9", branch_label="Watched one", feedback="Clean past affirmative 見ました."),
                        chat_opt("o3", "いいえ、映画を見ます。", "Contradicts いいえ.", "wrong", feedback="Use past negative 見ませんでした."),
                    ],
                ),
                "t9": chat_turn(
                    [chat_msg("昨日の晩は雨でしたか。", "Was it raining last night?")],
                    prompt="Answer using past copula でした / ではありませんでした:",
                    options=[
                        chat_opt("o1", "いいえ、雨ではありませんでした。", "No, it wasn't rainy.", "correct", "t10", branch_label="Clear night", feedback="Exact polite past negative copula."),
                        chat_opt("o2", "はい、雨でした。", "Yes, it was rainy.", "correct", "t10", branch_label="Rainy night", feedback="Exact past copula でした."),
                        chat_opt("o3", "いいえ、雨じゃありません。", "Non-past negative.", "wrong", feedback="Use じゃありませんでした or ではありませんでした."),
                    ],
                ),
                "t10": chat_turn(
                    [chat_msg("何時に家へ帰りましたか。／寝ましたか。", "What time did you go to sleep?")],
                    prompt="Give your bedtime with clock time に + past 寝ました:",
                    options=[
                        chat_opt("o1", "十一時に寝ました。", "I went to sleep at 11:00.", "correct", "t11a", branch_label="11:00", feedback="Clock time に + past 寝ました."),
                        chat_opt("o2", "十時半に寝ました。", "I went to sleep at 10:30.", "correct", "t11b", branch_label="10:30", feedback="Natural evening past reply."),
                        chat_opt("o3", "十一時で寝ました。", "Uses で instead of に.", "wrong", feedback="Clock times always take に."),
                    ],
                ),
                "t11a": chat_turn(
                    [chat_msg("今日は休みですか。仕事ですか。", "Is today a day off or work?")],
                    prompt="Shift cleanly back to non-past for today:",
                    options=[
                        chat_opt("o1", "今日は仕事です。", "Today is work.", "correct", "end_a", branch_label="Work today", feedback="Zero に after 今日 + present です."),
                        chat_opt("o2", "今日は休みです。", "Today is a day off.", "correct", "end_a", branch_label="Off today", feedback="Zero に after 今日 + present です."),
                        chat_opt("o3", "今日は仕事でした。", "Uses past tense for today.", "wrong", feedback="Use present です for today's status."),
                    ],
                ),
                "t11b": chat_turn(
                    [chat_msg("十時半！明日は何時に起きますか。", "10:30! What time will you wake up tomorrow?")],
                    prompt="Use non-past 起きます with zero に on 明日:",
                    options=[
                        chat_opt("o1", "明日、七時に起きます。", "I'll wake up at 7:00 tomorrow.", "correct", "end_b", branch_label="7:00 AM", feedback="Zero に after 明日; clock time takes に."),
                        chat_opt("o2", "明日、八時に起きます。", "I'll wake up at 8:00 tomorrow.", "correct", "end_b", branch_label="8:00 AM", feedback="Clean future routine reply."),
                        chat_opt("o3", "明日に七時に起きました。", "Wrong に and past tense.", "wrong", feedback="Drop に after 明日 and use non-past 起きます."),
                    ],
                ),
                "end_a": chat_turn(
                    [chat_msg("わかりました。ありがとうございます！", "Got it. Thanks!")],
                    is_end=True,
                    end_summary="Clean recap contrasting yesterday's past tense with today's present schedule!",
                ),
                "end_b": chat_turn(
                    [chat_msg("いいですね！ありがとうございます。", "Nice! Thanks!")],
                    is_end=True,
                    end_summary="Past copula でした / ではありませんでした and daily verbs mastered!",
                ),
            },
        ),
        # ------------------------------------------------------------------
        # CHAT-N5-40-05: Weekend Trip Recap (11 user turns, 4 branches, 2 endings)
        # ------------------------------------------------------------------
        _chat(
            "CHAT-N5-40-05",
            "Weekend Trip Recap",
            "John texts asking for a full recap of your weekend trip from Saturday morning through Sunday night.",
            "John",
            "J",
            "Friend",
            {
                "t1": chat_turn(
                    [
                        chat_msg("こんにちは！週末はどこへ行きましたか。", "Hi! Where did you go this weekend?"),
                    ],
                    prompt="Tell John you went to Kyoto or Osaka (past 行きました!):",
                    options=[
                        chat_opt("o1", "京都へ行きました。", "I went to Kyoto.", "correct", "t2a", branch_label="Kyoto", feedback="Motion vector へ + past 行きました."),
                        chat_opt("o2", "大阪へ行きました。", "I went to Osaka.", "correct", "t2b", branch_label="Osaka", feedback="Motion vector へ + past 行きました."),
                        chat_opt("o3", "京都へ行きます。", "Non-past tense.", "wrong", feedback="Use past tense 行きました for last weekend."),
                    ],
                ),
                "t2a": chat_turn(
                    [chat_msg("京都！いいですね。誰と行きましたか。", "Kyoto! Nice. Who did you go with?")],
                    prompt="Answer with companion particle と or 一人で:",
                    options=[
                        chat_opt("o1", "家族と行きました。", "I went with my family.", "correct", "t3", branch_label="Family", feedback="Companion と + past 行きました."),
                        chat_opt("o2", "友達と行きました。", "I went with a friend.", "correct", "t3", branch_label="Friend", feedback="Companion と + past 行きました."),
                        chat_opt("o3", "一人と行きました。", "Uses と with 一人.", "wrong", feedback="Say 一人で (alone), never 一人と."),
                    ],
                ),
                "t2b": chat_turn(
                    [chat_msg("大阪！いいですね。誰と行きましたか。", "Osaka! Nice. Who did you go with?")],
                    prompt="Answer with と or 一人で:",
                    options=[
                        chat_opt("o1", "友達と二人で行きました。", "I went with a friend — two of us.", "correct", "t3", branch_label="Two friends", feedback="Great combo of と and 二人で!"),
                        chat_opt("o2", "一人で行きました。", "I went alone.", "correct", "t3", branch_label="Alone", feedback="Natural use of 一人で."),
                        chat_opt("o3", "友達に行きました。", "Uses に instead of と.", "wrong", feedback="Use と (not に) for who you go with."),
                    ],
                ),
                "t3": chat_turn(
                    [chat_msg("土曜日の朝、何時に行きましたか。", "Saturday morning, what time did you go?")],
                    prompt="Give a departure time and transport method:",
                    options=[
                        chat_opt("o1", "午前八時に電車で行きました。", "I went by train at 8:00 AM.", "correct", "t4", branch_label="Train 8 AM", feedback="Clean clock に + vehicle で + past 行きました."),
                        chat_opt("o2", "九時にバスで行きました。", "I went by bus at 9:00.", "correct", "t4", branch_label="Bus 9 AM", feedback="Combines clock に and bus で."),
                        chat_opt("o3", "午前八時で電車に行きました。", "Swapped に and で.", "wrong", feedback="Clock time takes に; vehicles take で."),
                    ],
                ),
                "t4": chat_turn(
                    [chat_msg("土曜日の天気はどうでしたか。", "How was the weather on Saturday?")],
                    prompt="Answer using past copula でした / ではありませんでした:",
                    options=[
                        chat_opt("o1", "はれでした。", "It was sunny.", "correct", "t5a", branch_label="Sunny", feedback="Past affirmative copula でした."),
                        chat_opt("o2", "曇りでした。でも雨ではありませんでした。", "It was cloudy. But it wasn't rainy.", "correct", "t5b", branch_label="Cloudy/dry", feedback="Smooth contrast of でした and ではありませんでした."),
                        chat_opt("o3", "晴れです。", "Non-past tense.", "wrong", feedback="Use でした for Saturday's weather."),
                    ],
                ),
                "t5a": chat_turn(
                    [chat_msg("はれでしたか！写真をたくさん撮りましたか。", "Sunny! Did you take lots of photos?")],
                    prompt="Answer with 枚 + past 撮りました:",
                    options=[
                        chat_opt("o1", "はい、三十枚くらい撮りました。", "Yes, I took about 30 photos.", "correct", "t6", branch_label="30 photos", feedback="Flat photos take the counter 枚."),
                        chat_opt("o2", "はい、たくさん撮りました。", "Yes, I took a lot.", "correct", "t6", branch_label="Lots", feedback="Natural past reply."),
                        chat_opt("o3", "はい、三十冊撮りました。", "Uses 冊 for photos.", "wrong", feedback="Use 枚 for photos, not 冊."),
                    ],
                ),
                "t5b": chat_turn(
                    [chat_msg("雨ではありませんでしたか。よかったですね。", "Not rainy! Nice."), chat_msg("写真も撮りましたか。", "Did you take photos too?")],
                    prompt="Answer yes or no in past tense:",
                    options=[
                        chat_opt("o1", "はい、少し撮りました。", "Yes, I took a few.", "correct", "t6", branch_label="A few", feedback="Past affirmative 撮りました."),
                        chat_opt("o2", "いいえ、撮りませんでした。", "No, I didn't take any.", "correct", "t6", branch_label="None", feedback="Clean past negative 撮りませんでした."),
                        chat_opt("o3", "いいえ、撮ります。", "Contradicts いいえ.", "wrong", feedback="Use past negative 撮りませんでした."),
                    ],
                ),
                "t6": chat_turn(
                    [chat_msg("土曜日の昼は何を食べましたか。", "What did you eat for lunch on Saturday?")],
                    prompt="Use や〜など (partial) or と (exhaustive):",
                    options=[
                        chat_opt("o1", "魚や野菜などを食べました。", "I ate fish, vegetables, and so on.", "correct", "t7", branch_label="Partial や〜など", feedback="Non-exhaustive example list with や〜など."),
                        chat_opt("o2", "ラーメンを食べました。", "I ate ramen.", "correct", "t7", branch_label="Ramen", feedback="Clear past object + verb."),
                        chat_opt("o3", "魚や野菜を食べます。", "Non-past tense.", "wrong", feedback="Keep Saturday in past tense: 食べました."),
                    ],
                ),
                "t7": chat_turn(
                    [chat_msg("ホテルはどこでしたか。", "Where was your hotel?")],
                    prompt="Describe the hotel location with past copula でした:",
                    options=[
                        chat_opt("o1", "駅の近くでした。", "It was near the station.", "correct", "t8a", branch_label="Near station", feedback="Spatial noun 近く + past copula でした."),
                        chat_opt("o2", "公園の前でした。", "It was in front of the park.", "correct", "t8b", branch_label="By park", feedback="Spatial noun 前 + past copula でした."),
                        chat_opt("o3", "駅の近くです。", "Non-past tense.", "wrong", feedback="Match the past question でしたか with でした."),
                    ],
                ),
                "t8a": chat_turn(
                    [chat_msg("駅の近く！一晩いくらでしたか。", "Near the station! How much was one night?")],
                    prompt="Say the price with 万/千 and でした:",
                    options=[
                        chat_opt("o1", "一万円でした。", "It was 10,000 yen.", "correct", "t9", branch_label="10,000 yen", feedback="Note Japanese uses 一万 (not 万 alone) + でした."),
                        chat_opt("o2", "八千円でした。", "It was 8,000 yen.", "correct", "t9", branch_label="8,000 yen", feedback="Clean price + past copula."),
                        chat_opt("o3", "千円でした。", "Says 1,000 yen.", "wrong", feedback="Check scale: 千 is 1,000; 万 is 10,000."),
                    ],
                ),
                "t8b": chat_turn(
                    [chat_msg("公園の前、いいですね！ホテルで何時に寝ましたか。", "In front of the park, nice! What time did you sleep?")],
                    prompt="Give your bedtime with clock time に + 寝ました:",
                    options=[
                        chat_opt("o1", "十一時に寝ました。", "I slept at 11:00.", "correct", "t9", branch_label="11:00", feedback="Specific clock time takes に."),
                        chat_opt("o2", "十時半に寝ました。", "I slept at 10:30.", "correct", "t9", branch_label="10:30", feedback="Clean past verb 寝ました."),
                        chat_opt("o3", "十一時で寝ました。", "Uses で instead of に.", "wrong", feedback="Clock times always take に."),
                    ],
                ),
                "t9": chat_turn(
                    [chat_msg("日曜日の朝ごはんは何でしたか。", "What was breakfast on Sunday?")],
                    prompt="Answer with と (complete) or や〜など (partial):",
                    options=[
                        chat_opt("o1", "パンとコーヒーでした。", "It was bread and coffee.", "correct", "t10", branch_label="Exhaustive と", feedback="Exact list with と + past copula でした."),
                        chat_opt("o2", "果物やパンなどでした。", "It was fruit, bread, and so on.", "correct", "t10", branch_label="Partial や〜など", feedback="Non-exhaustive list + でした."),
                        chat_opt("o3", "パンとコーヒーです。", "Non-past copula.", "wrong", feedback="Use past copula でした for Sunday morning."),
                    ],
                ),
                "t10": chat_turn(
                    [chat_msg("日曜日にデパートで何か買いましたか。", "Did you buy anything at the department store on Sunday?")],
                    prompt="Say what you bought (with counter!) or that you bought nothing:",
                    options=[
                        chat_opt("o1", "シャツを二枚買いました。", "I bought two shirts.", "correct", "t11a", branch_label="Bought shirts", feedback="Flat garments take 枚 + past 買いました."),
                        chat_opt("o2", "いいえ、何も買いませんでした。", "No, I didn't buy anything.", "correct", "t11b", branch_label="Nothing", feedback="何も + past negative ませんでした!"),
                        chat_opt("o3", "シャツを二冊買いました。", "Uses 冊 for shirts.", "wrong", feedback="Shirts take 枚, never 冊."),
                    ],
                ),
                "t11a": chat_turn(
                    [chat_msg("シャツ、いいですね！何時に家へ帰りましたか。", "Shirts, nice! What time did you get home?")],
                    prompt="Give your Sunday return time in past tense:",
                    options=[
                        chat_opt("o1", "午後七時に帰りました。", "I returned home at 7:00 PM.", "correct", "end_a", branch_label="7:00 PM", feedback="Specific clock time に + past 帰りました."),
                        chat_opt("o2", "夜の九時に帰りました。", "I returned home at 9:00 at night.", "correct", "end_a", branch_label="9:00 PM", feedback="Natural evening past reply."),
                        chat_opt("o3", "午後七時に帰ります。", "Non-past tense.", "wrong", feedback="Use past 帰りました for Sunday night."),
                    ],
                ),
                "t11b": chat_turn(
                    [chat_msg("ゆっくりしたんですね！何時に家へ帰りましたか。", "You took it easy! What time did you get home?")],
                    prompt="Give your return time with clock に + past 帰りました:",
                    options=[
                        chat_opt("o1", "午後六時に帰りました。", "I returned home at 6:00 PM.", "correct", "end_b", branch_label="6:00 PM", feedback="Clock time に + past 帰りました."),
                        chat_opt("o2", "午後八時ごろ帰りました。", "I returned home around 8:00 PM.", "correct", "end_b", branch_label="Around 8 PM", feedback="ごろ naturally expresses approximate time."),
                        chat_opt("o3", "午後六時で帰りました。", "Uses で instead of に.", "wrong", feedback="Always use に with clock times."),
                    ],
                ),
                "end_a": chat_turn(
                    [chat_msg("いい旅行でしたね！ありがとうございます。", "What a nice trip! Thanks!")],
                    is_end=True,
                    end_summary="Full weekend trip recap mastered — 〜ました, 〜ませんでした, でした, と vs や〜など!",
                ),
                "end_b": chat_turn(
                    [chat_msg("またこんど、写真をみます！ありがとうございます。", "I'll check the photos next time! Thanks!")],
                    is_end=True,
                    end_summary="Batch 08 complete — natural weekend storytelling across all past forms!",
                ),
            },
        ),
    ]
    return build_conversation_lab_node(
        node_id="N5-NODE-40",
        batch_number=8,
        slug="conversation-milestone-lab-08",
        title="Conversation Lab: Weekend Recaps & Past Events",
        display_order=40,
        prerequisites=["N5-NODE-39"],
        pedagogical_focus="5 extended single-topic branching chats (11 turns each) synthesizing Nodes 01-39: 〜ました, 〜ませんでした, 〜でした/ではありませんでした, and lists with と vs や〜など.",
        grammar_summary={
            "rule_id": "GR-N5-40",
            "name": "Conversation Lab: Weekend Recaps & Past Events",
            "syntax_pattern": "[V-ました / ませんでした] / [N] でした・ではありませんでした / [A] や [B] など",
            "explanation": "Zero new vocabulary or kanji. 5 extended 11-turn branching chats strictly limited to Nodes 01-39.",
            "particle_mechanics": "Pairs 何も/どこへも/誰にも with past negatives and contrasts exhaustive と with partial や〜など.",
        },
        chats=chats,
    )


def build_lab_45() -> Dict[str, Any]:
    """N5-NODE-45: Reviews, Weather & Prices (strictly Nodes 01-44)."""
    chats = [
        # ------------------------------------------------------------------
        # CHAT-N5-45-01: New Restaurant Review (11 user turns, 4 branches, 2 endings)
        # ------------------------------------------------------------------
        _chat(
            "CHAT-N5-45-01",
            "New Restaurant Review",
            "Maria texts asking for a detailed review of the new restaurant you tried last night.",
            "Maria",
            "M",
            "Friend",
            {
                "t1": chat_turn(
                    [
                        chat_msg("おはよう！", "Morning!"),
                        chat_msg("昨日、新しいレストランへ行きましたか。", "Did you go to the new restaurant yesterday?"),
                    ],
                    prompt="Confirm and give a first impression using past い-adjectives:",
                    options=[
                        chat_opt("o1", "はい、美味しかったです。", "Yes, it was delicious.", "correct", "t2a", branch_label="Delicious", feedback="Past affirmative い-adj: drop い → かったです!"),
                        chat_opt("o2", "はい、でもあまり美味しくなかったです。", "Yes, but it wasn't very delicious.", "correct", "t2b", branch_label="Not very good", feedback="あまり pairs cleanly with past negative 〜くなかったです."),
                        chat_opt("o3", "はい、美味しいでした。", "Invalid past い-adj form.", "wrong", feedback="Never say 美味しいでした — always conjugate to 美味しかったです!"),
                    ],
                ),
                "t2a": chat_turn(
                    [chat_msg("よかったですね！肉や魚はどうでしたか。", "Nice! How were the meat and fish?")],
                    prompt="Review the meat or fish using past い-adjectives:",
                    options=[
                        chat_opt("o1", "肉はとても美味しかったです。", "The meat was very delicious.", "correct", "t3", branch_label="Very tasty", feedback="とても amplifies affirmative い-adjectives."),
                        chat_opt("o2", "魚はよかったです。", "The fish was good.", "correct", "t3", branch_label="Irregular よかった", feedback="いい always conjugates from the よ- stem: よかったです!"),
                        chat_opt("o3", "魚はいかったです。", "Invalid conjugation of いい.", "wrong", feedback="Never say いかったです — use よかったです!"),
                    ],
                ),
                "t2b": chat_turn(
                    [chat_msg("そうですか。スープやサラダはどうでしたか。", "Oh, really. How were the soup and salad?")],
                    prompt="Give an honest review using past い-adjective forms:",
                    options=[
                        chat_opt("o1", "スープはあまりよくなかったです。", "The soup wasn't very good.", "correct", "t3", branch_label="Not very good", feedback="Irregular past negative of いい is よくなかったです!"),
                        chat_opt("o2", "サラダはつめたくて美味しかったです。", "Wrong: invalid combined past form.", "wrong", feedback="Use two clean sentences (冷たかったです。美味しかったです。) since て-form is later."),
                        chat_opt("o3", "サラダは美味しかったです。", "The salad was delicious.", "correct", "t3", branch_label="Good salad", feedback="Clean past い-adjective."),
                    ],
                ),
                "t3": chat_turn(
                    [chat_msg("ねだんはどうでしたか。高かったですか。", "How was the price? Was it expensive?")],
                    prompt="Answer about the price with past い-adjective forms:",
                    options=[
                        chat_opt("o1", "いいえ、あまり高くなかったです。安かったです。", "No, it wasn't very expensive. It was cheap.", "correct", "t4", branch_label="Not pricey", feedback="Exact pairing of あまり + 高くなかった and 安かった."),
                        chat_opt("o2", "はい、少し高かったです。", "Yes, it was a little expensive.", "correct", "t4", branch_label="A bit pricey", feedback="Clean past affirmative い-adjective."),
                        chat_opt("o3", "いいえ、高くないでした。", "Invalid past negative.", "wrong", feedback="Drop い → くなかったです (高くなかったです)."),
                    ],
                ),
                "t4": chat_turn(
                    [chat_msg("一人いくらでしたか。", "How much was it per person?")],
                    prompt="Give the price using past copula でした:",
                    options=[
                        chat_opt("o1", "千五百円でした。", "It was 1,500 yen.", "correct", "t5a", branch_label="1,500 yen", feedback="Clean price + past copula でした."),
                        chat_opt("o2", "三千二百円でした。", "It was 3,200 yen.", "correct", "t5b", branch_label="3,200 yen", feedback="Notice voicing: 三千 = sanzen."),
                        chat_opt("o3", "千五百円かったです。", "Adds かった to a noun.", "wrong", feedback="Only い-adjectives take かった; nouns/prices take でした!"),
                    ],
                ),
                "t5a": chat_turn(
                    [chat_msg("安かったですね！店は広かったですか。", "That was cheap! Was the shop spacious?")],
                    prompt="Contrast 広い and 狭い in past tense:",
                    options=[
                        chat_opt("o1", "いいえ、広くなかったです。狭かったです。", "No, it wasn't spacious. It was cramped.", "correct", "t6", branch_label="Small/cozy", feedback="Great pair of 広くなかった and 狭かった."),
                        chat_opt("o2", "はい、とても広かったです。", "Yes, it was very spacious.", "correct", "t6", branch_label="Spacious", feedback="Clean とても + past affirmative."),
                        chat_opt("o3", "いいえ、あまり広かったです。", "あまり needs a negative.", "wrong", feedback="Always pair あまり with a negative ending."),
                    ],
                ),
                "t5b": chat_turn(
                    [chat_msg("少し高いですね。部屋は大きかったですか。", "A bit expensive. Was the room big?")],
                    prompt="Answer using past 大きい / 小さい:",
                    options=[
                        chat_opt("o1", "はい、大きかったです。広かったです。", "Yes, it was big and spacious.", "correct", "t6", branch_label="Big room", feedback="Accurate past affirmative forms."),
                        chat_opt("o2", "いいえ、大きくなかったです。小さかったです。", "No, it wasn't big. It was small.", "correct", "t6", branch_label="Small room", feedback="Clean past-negative + past-affirmative contrast."),
                        chat_opt("o3", "はい、大きないでした。", "Invalid form.", "wrong", feedback="Use 大きかったです (aff) or 大きくなかったです (neg)."),
                    ],
                ),
                "t6": chat_turn(
                    [chat_msg("駅から遠かったですか。", "Was it far from the station?")],
                    prompt="Answer with 遠い / 近い in past tense:",
                    options=[
                        chat_opt("o1", "いいえ、遠くなかったです。近かったです。", "No, it wasn't far. It was close.", "correct", "t7", branch_label="Close", feedback="Great pair of 遠くなかった and 近かった."),
                        chat_opt("o2", "はい、少し遠かったです。", "Yes, it was a little far.", "correct", "t7", branch_label="A bit far", feedback="Clean past affirmative い-adjective."),
                        chat_opt("o3", "はい、遠くなかったです。", "Contradicts はい.", "wrong", feedback="Pair いいえ with 遠くなかったです, or はい with 遠かったです."),
                    ],
                ),
                "t7": chat_turn(
                    [chat_msg("待ち時間は長かったですか。", "Was the wait time long?")],
                    prompt="Use 長い / 短い in past tense:",
                    options=[
                        chat_opt("o1", "いいえ、長くなかったです。短かったです。", "No, it wasn't long. It was short.", "correct", "t8a", branch_label="Short wait", feedback="Great contrast of 長くなかった and 短かった."),
                        chat_opt("o2", "はい、とても長かったです。", "Yes, it was very long.", "correct", "t8b", branch_label="Long wait", feedback="Clean とても + past affirmative."),
                        chat_opt("o3", "いいえ、長かったです。", "No, it was long (contradicts いいえ!).", "wrong", feedback="Pair いいえ with 長くなかったです / 短かったです, or はい with 長かったです."),
                    ],
                ),
                "t8a": chat_turn(
                    [chat_msg("短かったですか。よかったですね！", "Short wait! Nice!"), chat_msg("人は多かったですか。", "Were there many people?")],
                    prompt="Answer with 多い / 少ない in past tense:",
                    options=[
                        chat_opt("o1", "いいえ、多くなかったです。少なかったです。", "No, there weren't many. It was few.", "correct", "t9", branch_label="Quiet crowd", feedback="Accurate past forms of 多い and 少ない."),
                        chat_opt("o2", "はい、多かったです。", "Yes, there were a lot.", "correct", "t9", branch_label="Crowded", feedback="Clean past affirmative form."),
                        chat_opt("o3", "いいえ、多いでした。", "Invalid form.", "wrong", feedback="Use 多くなかったです or 多かったです."),
                    ],
                ),
                "t8b": chat_turn(
                    [chat_msg("長かったですか。人は多かったですか。", "Long wait! Were there many people?")],
                    prompt="Confirm there were lots of people in past tense:",
                    options=[
                        chat_opt("o1", "はい、とても多かったです。", "Yes, there were very many.", "correct", "t9", branch_label="Very busy", feedback="とても + past affirmative 多かったです."),
                        chat_opt("o2", "はい、多かったです。", "Yes, there were many.", "correct", "t9", branch_label="Crowded", feedback="Clean past い-adjective."),
                        chat_opt("o3", "はい、あまり多かったです。", "あまり needs negative.", "wrong", feedback="Use とても (not あまり) with affirmative adjectives."),
                    ],
                ),
                "t9": chat_turn(
                    [chat_msg("みせの人はどうでしたか。", "How was the restaurant staff?")],
                    prompt="Describe them as kind (優しい) in past tense:",
                    options=[
                        chat_opt("o1", "とても優しかったです。", "They were very kind.", "correct", "t10", branch_label="Very kind", feedback="Clean とても + 優しかったです."),
                        chat_opt("o2", "あまり優しくなかったです。", "They weren't very kind.", "correct", "t10", branch_label="Not very kind", feedback="あまり + past negative 〜くなかったです."),
                        chat_opt("o3", "とても優しいでした。", "Invalid form.", "wrong", feedback="Conjugate to 優しかったです, never 優しいでした."),
                    ],
                ),
                "t10": chat_turn(
                    [chat_msg("またあの店へ行きますか。", "Will you go to that shop again?")],
                    prompt="Decide whether you'll go again or not (use prenominal い-adj with NO の!):",
                    options=[
                        chat_opt("o1", "はい、いいレストランです。また行きます。", "Yes, it's a good restaurant. I'll go again.", "correct", "t11a", branch_label="Go again", feedback="Before a noun, use いい directly with NO の!"),
                        chat_opt("o2", "いいえ、あまりよくないレストランです。", "No, it's not a very good restaurant.", "correct", "t11b", branch_label="Won't return", feedback="Irregular negative よくない modifies nouns directly (no の!)."),
                        chat_opt("o3", "はい、いいのレストランです。", "Adds の after い-adj.", "wrong", feedback="Drop の! い-adjectives attach directly before nouns."),
                    ],
                ),
                "t11a": chat_turn(
                    [chat_msg("私も行きます！こんどの土曜日はどうですか。", "I'll go too! How about this Saturday?")],
                    prompt="Confirm Saturday with time に:",
                    options=[
                        chat_opt("o1", "いいですね！土曜日の午後六時に行きます。", "Sounds great! Let's go Saturday at 6:00 PM.", "correct", "end_a", branch_label="Sat 6 PM", feedback="Clean weekday + clock time に."),
                        chat_opt("o2", "はい、土曜日に会います。", "Yes, let's meet on Saturday.", "correct", "end_a", branch_label="Saturday", feedback="Specific weekday takes に."),
                        chat_opt("o3", "はい、土曜日に午後六時で行きます。", "Uses で on clock time.", "wrong", feedback="Clock times always take に, never で."),
                    ],
                ),
                "t11b": chat_turn(
                    [chat_msg("わかりました。新しいレストランはほかにありますか。", "Got it. Is there another new restaurant?")],
                    prompt="Suggest a cheap and delicious shop:",
                    options=[
                        chat_opt("o1", "駅の近くに安いレストランがあります。", "There's a cheap restaurant near the station.", "correct", "end_b", branch_label="Cheap spot", feedback="Direct prenominal 安い + noun + あります."),
                        chat_opt("o2", "いいカレーの店があります。", "There's a good curry shop.", "correct", "end_b", branch_label="Curry shop", feedback="Clean direct noun modification with いい."),
                        chat_opt("o3", "駅の近くに安いのレストランがあります。", "Adds の after 安い.", "wrong", feedback="Drop の before the noun: 安いレストラン."),
                    ],
                ),
                "end_a": chat_turn(
                    [chat_msg("ありがとうございます！土曜日、楽しみです。", "Thanks! Looking forward to Saturday!")],
                    is_end=True,
                    end_summary="Full restaurant review! You nailed all 4 い-adjective tenses and direct noun modification.",
                ),
                "end_b": chat_turn(
                    [chat_msg("ありがとうございます！その店に行きます。", "Thanks! I'll go to that shop.")],
                    is_end=True,
                    end_summary="Honest review with irregular いい (よかった / よくない / よくなかった) mastered!",
                ),
            },
        ),
        # ------------------------------------------------------------------
        # CHAT-N5-45-02: Today's vs Yesterday's Weather (11 user turns, 4 branches, 2 endings)
        # ------------------------------------------------------------------
        _chat(
            "CHAT-N5-45-02",
            "Today's vs Yesterday's Weather",
            "Ken asks about today's weather, yesterday's weather, seasons, and plans for the afternoon.",
            "Ken",
            "K",
            "Friend",
            {
                "t1": chat_turn(
                    [
                        chat_msg("おはようございます。", "Good morning."),
                        chat_msg("今日は暑いですか。", "Is it hot today?"),
                    ],
                    prompt="Answer about today's weather (non-past い-adj!):",
                    options=[
                        chat_opt("o1", "いいえ、あまり暑くないです。寒いです。", "No, it's not very hot. It's cold.", "correct", "t2a", branch_label="Cold today", feedback="Exact pairing of あまり + non-past negative 〜くないです."),
                        chat_opt("o2", "はい、とても暑いです。", "Yes, it's very hot.", "correct", "t2b", branch_label="Hot today", feedback="Clean とても + non-past affirmative."),
                        chat_opt("o3", "いいえ、あまり暑くなかったです。", "Past tense for today.", "wrong", feedback="For today right now, use non-past 暑くないです."),
                    ],
                ),
                "t2a": chat_turn(
                    [chat_msg("寒いですか。昨日の天気はどうでしたか。", "It's cold, huh. How was yesterday's weather?")],
                    prompt="Use irregular いい in past tense (よかった / よくなかった):",
                    options=[
                        chat_opt("o1", "昨日はよくなかったです。", "Yesterday wasn't good.", "correct", "t3", branch_label="よくなかった", feedback="Past negative of いい is always よくなかったです!"),
                        chat_opt("o2", "昨日は悪かったです。", "Yesterday was bad.", "correct", "t3", branch_label="悪かった", feedback="Clean past affirmative of 悪い."),
                        chat_opt("o3", "昨日はいくなかったです。", "Wrong stem for いい.", "wrong", feedback="Never use い- — always say よくなかったです."),
                    ],
                ),
                "t2b": chat_turn(
                    [chat_msg("とても暑いですか！昨日も暑かったですか。", "Very hot! Was it hot yesterday too?")],
                    prompt="Confirm or deny using past い-adjective forms:",
                    options=[
                        chat_opt("o1", "はい、昨日もとても暑かったです。", "Yes, it was very hot yesterday too.", "correct", "t3", branch_label="Hot yesterday", feedback="Clean past affirmative 暑かったです."),
                        chat_opt("o2", "いいえ、昨日はあまり暑くなかったです。", "No, it wasn't very hot yesterday.", "correct", "t3", branch_label="Not hot", feedback="あまり + past negative 〜くなかったです."),
                        chat_opt("o3", "いいえ、昨日は暑くないでした。", "Invalid form.", "wrong", feedback="Use 暑くなかったです (drop い → くなかったです)."),
                    ],
                ),
                "t3": chat_turn(
                    [chat_msg("昨日は雨でしたか。", "Was it rainy yesterday?")],
                    prompt="Answer using past copula でした / ではありませんでした:",
                    options=[
                        chat_opt("o1", "いいえ、雨ではありませんでした。", "No, it wasn't rainy.", "correct", "t4", branch_label="No rain", feedback="Nouns take ではありませんでした in past negative!"),
                        chat_opt("o2", "はい、午前は雨でした。", "Yes, it was rainy in the morning.", "correct", "t4", branch_label="Morning rain", feedback="Past copula でした."),
                        chat_opt("o3", "いいえ、雨くなかったです。", "Treats noun 雨 as an い-adj.", "wrong", feedback="雨 is a noun — use ではありませんでした, not くなかった!"),
                    ],
                ),
                "t4": chat_turn(
                    [chat_msg("今朝は寒かったですか。", "Was it cold this morning?")],
                    prompt="Answer with 寒かったです or 寒くなかったです:",
                    options=[
                        chat_opt("o1", "はい、寒かったです。", "Yes, it was cold.", "correct", "t5a", branch_label="Cold AM", feedback="Clean past affirmative form."),
                        chat_opt("o2", "いいえ、寒くなかったです。", "No, it wasn't cold.", "correct", "t5b", branch_label="Not cold AM", feedback="Clean past negative form."),
                        chat_opt("o3", "はい、寒いでした。", "Invalid past い-adj.", "wrong", feedback="Always conjugate to 寒かったです."),
                    ],
                ),
                "t5a": chat_turn(
                    [chat_msg("冬は本当に寒いですね。", "Winter really is cold, isn't it."), chat_msg("夏はどうですか。", "How about summer?")],
                    prompt="Describe summer with non-past い-adjectives:",
                    options=[
                        chat_opt("o1", "夏はとても暑いです。", "Summer is very hot.", "correct", "t6", branch_label="Very hot", feedback="Clean general truth in non-past とても暑いです."),
                        chat_opt("o2", "夏は長いです。暑いです。", "Summer is long and hot.", "correct", "t6", branch_label="Long & hot", feedback="Two crisp non-past い-adjectives."),
                        chat_opt("o3", "夏は暑かったです。", "Uses past for a general truth.", "wrong", feedback="Use non-past 暑いです for general seasonal facts."),
                    ],
                ),
                "t5b": chat_turn(
                    [chat_msg("よかったですね！夏と冬、夏は暑いですか。", "Nice! Is summer hot?")],
                    prompt="Confirm summer is hot (or say your room is cool):",
                    options=[
                        chat_opt("o1", "はい、夏はとても暑いです。", "Yes, summer is very hot.", "correct", "t6", branch_label="Hot summer", feedback="とても amplifies affirmative adjectives."),
                        chat_opt("o2", "はい、暑いですが、夜は寒くないです。", "Yes, it's hot, but nights aren't cold.", "correct", "t6", branch_label="Warm nights", feedback="Nice contrast with non-past negative."),
                        chat_opt("o3", "はい、あまり暑いです。", "あまり requires negative.", "wrong", feedback="Use とても (not あまり) with affirmative adjectives."),
                    ],
                ),
                "t6": chat_turn(
                    [chat_msg("今日はコートを買いますか。", "Will you buy a coat today?")],
                    prompt="Describe a coat directly with an い-adjective (NO の!):",
                    options=[
                        chat_opt("o1", "はい、新しいコートを買います。", "Yes, I'll buy a new coat.", "correct", "t7", branch_label="New coat", feedback="Direct prenominal modification: 新しいコート."),
                        chat_opt("o2", "いいえ、古いコートがあります。", "No, I have an old coat.", "correct", "t7", branch_label="Old coat", feedback="Direct prenominal 古い + noun."),
                        chat_opt("o3", "はい、新しいのコートを買います。", "Adds の after 新しい.", "wrong", feedback="Drop の! い-adjectives attach directly before nouns."),
                    ],
                ),
                "t7": chat_turn(
                    [chat_msg("今日の天気はいいですか。", "Is today's weather good?")],
                    prompt="Answer carefully using いい or よくないです:",
                    options=[
                        chat_opt("o1", "はい、とてもいいです。", "Yes, it's very good.", "correct", "t8a", branch_label="Very good", feedback="In non-past affirmative, always keep いい."),
                        chat_opt("o2", "いいえ、あまりよくないです。", "No, it's not very good.", "correct", "t8b", branch_label="Not very good", feedback="Irregular non-past negative of いい is よくないです!"),
                        chat_opt("o3", "いいえ、いくないです。", "Wrong stem for いい.", "wrong", feedback="Always say よくないです, never いくないです."),
                    ],
                ),
                "t8a": chat_turn(
                    [chat_msg("いいですね！外は遠いですか。駅まで歩きますか。", "Nice! Will you walk to the station?")],
                    prompt="Describe the walk as close/short or far/long:",
                    options=[
                        chat_opt("o1", "はい、駅は近いです。歩いて行きます。", "Yes, the station is close. I'll walk.", "correct", "t9", branch_label="Close walk", feedback="Clean non-past 近い + 歩いて (no で!)."),
                        chat_opt("o2", "いいえ、少し遠いです。バスで行きます。", "No, it's a little far. I'll take the bus.", "correct", "t9", branch_label="Take bus", feedback="Combines 遠い and vehicle で."),
                        chat_opt("o3", "はい、駅は近くないです。", "Yes, the station is not close (contradicts はい!).", "wrong", feedback="Use はい、近いです or いいえ、遠いです."),
                    ],
                ),
                "t8b": chat_turn(
                    [chat_msg("よくない天気ですね。家で何をしますか。", "Not good weather. What will you do at home?")],
                    prompt="Say you'll watch a good movie or drink something cold:",
                    options=[
                        chat_opt("o1", "いい映画を見ます。", "I'll watch a good movie.", "correct", "t9", branch_label="Good movie", feedback="Before a noun, always use いい (いい映画)!"),
                        chat_opt("o2", "家で冷たいジュースを飲みます。", "I'll drink cold juice at home.", "correct", "t9", branch_label="Cold juice", feedback="Clean direct noun modification 冷たいジュース."),
                        chat_opt("o3", "よく映画を見ます。", "Wrong form of いい before noun.", "wrong", feedback="Use いい (not よく) directly before a noun."),
                    ],
                ),
                "t9": chat_turn(
                    [chat_msg("明日の天気はどうですか。寒くないですか。", "What about tomorrow's weather? Won't it be cold?")],
                    prompt="Answer in non-past for tomorrow:",
                    options=[
                        chat_opt("o1", "明日は寒くないです。", "Tomorrow won't be cold.", "correct", "t10", branch_label="Not cold", feedback="Zero に after 明日 + non-past negative 〜くないです."),
                        chat_opt("o2", "明日は少し暑いです。", "Tomorrow will be a little hot.", "correct", "t10", branch_label="A bit hot", feedback="Zero に after 明日 + non-past affirmative."),
                        chat_opt("o3", "明日は寒くなかったです。", "Past tense for tomorrow.", "wrong", feedback="Use non-past 寒くないです for tomorrow."),
                    ],
                ),
                "t10": chat_turn(
                    [chat_msg("土曜日はいい天気ですね。公園へ行きますか。", "Saturday has good weather! Will you go to the park?")],
                    prompt="Confirm Saturday's plan with day に:",
                    options=[
                        chat_opt("o1", "はい、土曜日に行きます。", "Yes, I'll go on Saturday.", "correct", "t11a", branch_label="Go Sat", feedback="Specific weekday takes に."),
                        chat_opt("o2", "いいえ、土曜日は少し忙しいです。", "No, Saturday is a little busy.", "correct", "t11b", branch_label="Busy Sat", feedback="Natural non-past い-adjective reply."),
                        chat_opt("o3", "はい、土曜日にいきました。", "Past tense for upcoming Saturday.", "wrong", feedback="Use non-past 行きます."),
                    ],
                ),
                "t11a": chat_turn(
                    [chat_msg("いいですね！何時に会いますか。", "Nice! What time shall we meet?")],
                    prompt="Give a meeting time with clock に:",
                    options=[
                        chat_opt("o1", "午後二時に会います。", "Let's meet at 2:00 PM.", "correct", "end_a", branch_label="2:00 PM", feedback="Clock time takes に."),
                        chat_opt("o2", "午前十時に会います。", "Let's meet at 10:00 AM.", "correct", "end_a", branch_label="10:00 AM", feedback="Clock time takes に."),
                        chat_opt("o3", "午後二時で会います。", "Uses で instead of に.", "wrong", feedback="Always use に with clock times."),
                    ],
                ),
                "t11b": chat_turn(
                    [chat_msg("忙しいですか。日曜日も忙しいですか。", "Busy? Are you busy on Sunday too?")],
                    prompt="Say Sunday isn't busy:",
                    options=[
                        chat_opt("o1", "いいえ、日曜日は忙しくないです。", "No, Sunday isn't busy.", "correct", "end_b", branch_label="Free Sunday", feedback="Clean non-past negative 〜くないです."),
                        chat_opt("o2", "いいえ、日曜日はあまり忙しくないです。", "No, Sunday isn't very busy.", "correct", "end_b", branch_label="Soft neg", feedback="Natural pairing of あまり + 〜くないです."),
                        chat_opt("o3", "いいえ、日曜日は忙しくなかったです。", "Past tense for upcoming Sunday.", "wrong", feedback="Use non-past 忙しくないです."),
                    ],
                ),
                "end_a": chat_turn(
                    [chat_msg("ありがとうございます！土曜日、会います。", "Thanks! See you Saturday!")],
                    is_end=True,
                    end_summary="Weather chat complete — irregular いい (よくない/よかった/よくなかった) mastered!",
                ),
                "end_b": chat_turn(
                    [chat_msg("じゃあ、日曜日に会います！ありがとうございます。", "Then see you Sunday! Thanks!")],
                    is_end=True,
                    end_summary="Clean tense switching across today, yesterday, and the weekend!",
                ),
            },
        ),
        # ------------------------------------------------------------------
        # CHAT-N5-45-03: Comparing Two Hotels (11 user turns, 4 branches, 2 endings)
        # ------------------------------------------------------------------
        _chat(
            "CHAT-N5-45-03",
            "Comparing Two Hotels",
            "Lisa asks you to describe a new hotel near the station and an old hotel by the river so you can choose one.",
            "Lisa",
            "L",
            "Travel buddy",
            {
                "t1": chat_turn(
                    [
                        chat_msg("こんにちは！ホテルを二つ見ました。", "Hi! I looked at two hotels."),
                        chat_msg("駅の近くのホテルは新しいですか。", "Is the hotel near the station new?"),
                    ],
                    prompt="Describe the station hotel directly with い-adjectives:",
                    options=[
                        chat_opt("o1", "はい、新しいホテルです。", "Yes, it is a new hotel.", "correct", "t2a", branch_label="New hotel", feedback="Prenominal い-adj attaches directly before ホテル (no の!)."),
                        chat_opt("o2", "いいえ、あまり新しくないです。", "No, it's not very new.", "correct", "t2b", branch_label="Not very new", feedback="あまり pairs cleanly with 〜くないです."),
                        chat_opt("o3", "はい、新しいのホテルです。", "Adds の after 新しい.", "wrong", feedback="Drop の! い-adjectives modify nouns directly."),
                    ],
                ),
                "t2a": chat_turn(
                    [chat_msg("新しいホテルですね！部屋は広いですか。", "A new hotel! Is the room spacious?")],
                    prompt="Answer about room size using 広い / 狭い:",
                    options=[
                        chat_opt("o1", "はい、とても広いです。", "Yes, it is very spacious.", "correct", "t3", branch_label="Spacious", feedback="とても + non-past affirmative."),
                        chat_opt("o2", "いいえ、少し狭いです。", "No, it is a little cramped.", "correct", "t3", branch_label="A bit small", feedback="Clean non-past い-adjective."),
                        chat_opt("o3", "はい、広くないです。", "Contradicts はい.", "wrong", feedback="Match はい with affirmative 広いです."),
                    ],
                ),
                "t2b": chat_turn(
                    [chat_msg("あまり新しくないですか。部屋は小さいですか。", "Not very new, huh. Is the room small?")],
                    prompt="Contrast 小さい and 大きい:",
                    options=[
                        chat_opt("o1", "いいえ、小さくないです。大きいです。", "No, it's not small. It's big.", "correct", "t3", branch_label="Big room", feedback="Accurate negative + affirmative pair."),
                        chat_opt("o2", "はい、小さいです。", "Yes, it's small.", "correct", "t3", branch_label="Small room", feedback="Simple non-past い-adjective."),
                        chat_opt("o3", "いいえ、小さいではないです。", "Invalid negation.", "wrong", feedback="Say 小さくないです, never 小さいではない."),
                    ],
                ),
                "t3": chat_turn(
                    [chat_msg("駅から近いですか。遠いですか。", "Is it close to or far from the station?")],
                    prompt="Answer with 近い / 遠い:",
                    options=[
                        chat_opt("o1", "とても近いです。遠くないです。", "It is very close. It's not far.", "correct", "t4", branch_label="Very close", feedback="Clean affirmative + negative pair."),
                        chat_opt("o2", "少し遠いです。", "It is a little far.", "correct", "t4", branch_label="A bit far", feedback="Simple, natural reply."),
                        chat_opt("o3", "近いの遠くないです。", "Broken grammar.", "wrong", feedback="Use two clean predicates: 近いです。遠くないです。"),
                    ],
                ),
                "t4": chat_turn(
                    [chat_msg("一晩いくらですか。高いですか。", "How much is one night? Is it expensive?")],
                    prompt="Describe the station hotel's price:",
                    options=[
                        chat_opt("o1", "少し高いです。一万五千円です。", "It's a little expensive. 15,000 yen.", "correct", "t5a", branch_label="15,000 yen", feedback="Clean large number with 万 and 千."),
                        chat_opt("o2", "あまり高くないです。一万円です。", "It's not very expensive. 10,000 yen.", "correct", "t5b", branch_label="10,000 yen", feedback="あまり + 〜くないです + exact price."),
                        chat_opt("o3", "高くないで、千五百円です。", "Uses で instead of です and wrong price scale.", "wrong", feedback="Split cleanly: 高くないです。一万円です。"),
                    ],
                ),
                "t5a": chat_turn(
                    [chat_msg("一万五千円ですね。川の近くのホテルはどうですか。", "15,000 yen. How about the hotel near the river?")],
                    prompt="Describe the river hotel as old but cheap:",
                    options=[
                        chat_opt("o1", "古いホテルです。でも安いです。", "It's an old hotel. But it's cheap.", "correct", "t6", branch_label="Old & cheap", feedback="Direct prenominal 古い + noun, crisp contrast."),
                        chat_opt("o2", "あまり新しくないです。安いです。", "It's not very new. It's cheap.", "correct", "t6", branch_label="Budget", feedback="Natural あまり + negative."),
                        chat_opt("o3", "古いのホテルです。", "Adds の after 古い.", "wrong", feedback="Drop の before ホテル: 古いホテル."),
                    ],
                ),
                "t5b": chat_turn(
                    [chat_msg("一万円ですか！もう一つの、橋の近くのホテルはどうですか。", "10,000 yen! How about the other hotel near the bridge?")],
                    prompt="Describe the bridge hotel clearly:",
                    options=[
                        chat_opt("o1", "古いですが、安いです。", "It's old, but it's cheap.", "correct", "t6", branch_label="Old & cheap", feedback="Clean contrast using ですが."),
                        chat_opt("o2", "とても古いホテルです。", "It's a very old hotel.", "correct", "t6", branch_label="Very old", feedback="とても + prenominal 古いホテル."),
                        chat_opt("o3", "あまり古いホテルです。", "あまり needs negative.", "wrong", feedback="Use とても (not あまり) with affirmative 古い."),
                    ],
                ),
                "t6": chat_turn(
                    [chat_msg("そのホテルの部屋は広いですか。", "Is the room at that hotel spacious?")],
                    prompt="Answer honestly about the room size:",
                    options=[
                        chat_opt("o1", "いいえ、あまり広くないです。", "No, it's not very spacious.", "correct", "t7", branch_label="Not spacious", feedback="Soft polite negation with あまり."),
                        chat_opt("o2", "いいえ、狭いです。小さい部屋です。", "No, it's cramped. It's a small room.", "correct", "t7", branch_label="Small room", feedback="Direct prenominal 小さい部屋."),
                        chat_opt("o3", "いいえ、広くありませんでした。", "Uses past tense for a current hotel.", "wrong", feedback="Keep non-past: 広くないです / 広くありません."),
                    ],
                ),
                "t7": chat_turn(
                    [chat_msg("やすいですね。いくらですか。", "It's cheap, right. How much is it?")],
                    prompt="Give the lower price in 千/円:",
                    options=[
                        chat_opt("o1", "七千円です。", "It is 7,000 yen.", "correct", "t8a", branch_label="7,000 yen", feedback="Clean price reading with 千."),
                        chat_opt("o2", "八千五百円です。", "It is 8,500 yen.", "correct", "t8b", branch_label="8,500 yen", feedback="Clean combo of 千 and 百."),
                        chat_opt("o3", "七百円です。", "Says 700 yen.", "wrong", feedback="千 is 1,000; 百 is 100."),
                    ],
                ),
                "t8a": chat_turn(
                    [chat_msg("七千円！やすいですね。駅までは長いですか。", "7,000 yen! Cheap! Is the walk to the station long?")],
                    prompt="Use 長い / 短い cleanly:",
                    options=[
                        chat_opt("o1", "はい、少し長いです。二十分かかります。", "Yes, it's a little long. It takes 20 minutes.", "correct", "t9", branch_label="20 min walk", feedback="Combines い-adj and bare duration (no に!)."),
                        chat_opt("o2", "いいえ、長くないです。短いです。", "No, it's not long. It's short.", "correct", "t9", branch_label="Short walk", feedback="Clean negative + affirmative pair."),
                        chat_opt("o3", "はい、二十分にかかります。", "Adds に after duration.", "wrong", feedback="Drop に after 二十分."),
                    ],
                ),
                "t8b": chat_turn(
                    [chat_msg("八千五百円ですね。ばすていから近いですか。", "8,500 yen. Is it close to the bus stop?")],
                    prompt="Confirm distance from the bus stop:",
                    options=[
                        chat_opt("o1", "はい、とても近いです。", "Yes, it is very close.", "correct", "t9", branch_label="Very close", feedback="とても + affirmative 近い."),
                        chat_opt("o2", "いいえ、あまり近くないです。", "No, it's not very close.", "correct", "t9", branch_label="Not close", feedback="あまり + negative 近くないです."),
                        chat_opt("o3", "はい、あまり近いです。", "あまり needs negative.", "wrong", feedback="Use とても (not あまり) with affirmative adjectives."),
                    ],
                ),
                "t9": chat_turn(
                    [chat_msg("去年のホテルはよかったですか。", "Was last year's hotel good?")],
                    prompt="Answer using irregular いい in past tense:",
                    options=[
                        chat_opt("o1", "いいえ、あまりよくなかったです。", "No, it wasn't very good.", "correct", "t10", branch_label="よくなかった", feedback="Past negative of いい is よくなかったです!"),
                        chat_opt("o2", "はい、とてもよかったです。", "Yes, it was very good.", "correct", "t10", branch_label="よかった", feedback="Past affirmative of いい is よかったです!"),
                        chat_opt("o3", "はい、とてもいかったです。", "Invalid stem for いい.", "wrong", feedback="Always say よかったです, never いかったです."),
                    ],
                ),
                "t10": chat_turn(
                    [chat_msg("じゃあ、今回はどちらがいいですか。", "So which one is good this time?"), chat_msg("新しいホテルですか。安いホテルですか。", "The new hotel? Or the cheap hotel?")],
                    prompt="Choose one hotel using direct noun modification:",
                    options=[
                        chat_opt("o1", "新しいホテルがいいです。", "The new hotel is good.", "correct", "t11a", branch_label="New hotel", feedback="Direct prenominal 新しいホテル + がいいです."),
                        chat_opt("o2", "安いホテルがいいです。", "The cheap hotel is good.", "correct", "t11b", branch_label="Cheap hotel", feedback="Direct prenominal 安いホテル + がいいです."),
                        chat_opt("o3", "新しいのホテルがいいです。", "Adds の after 新しい.", "wrong", feedback="Drop の before ホテル!"),
                    ],
                ),
                "t11a": chat_turn(
                    [chat_msg("いいですね！広い部屋が二つありますね。", "Nice! Two spacious rooms are available."), chat_msg("何日いますか。", "How many days will you stay?")],
                    prompt="Say two or three days (or nights) using zero に:",
                    options=[
                        chat_opt("o1", "土曜日と日曜日、二日います。", "Saturday and Sunday — two days.", "correct", "end_a", branch_label="Two days", feedback="Bare duration takes no に."),
                        chat_opt("o2", "三日います。", "We'll stay three days.", "correct", "end_a", branch_label="Three days", feedback="Clean duration reply."),
                        chat_opt("o3", "二日にいます。", "Adds に after duration.", "wrong", feedback="Drop に after duration words."),
                    ],
                ),
                "t11b": chat_turn(
                    [chat_msg("安いホテルですね！いい旅行になります。", "The cheap hotel! Nice trip ahead.")],
                    prompt="Thank Lisa and confirm when you leave:",
                    options=[
                        chat_opt("o1", "ありがとうございます。金曜日の午後に行きます。", "Thanks. Let's go Friday afternoon.", "correct", "end_b", branch_label="Friday PM", feedback="Specific weekday takes に."),
                        chat_opt("o2", "はい、ありがとうございます。安くて、いいです。", "Watch out — avoid て-form!", "wrong", feedback="Split cleanly: 安いです。いいです。"),
                        chat_opt("o3", "ありがとうございます。いいホテルです。", "Thanks. It's a good hotel.", "correct", "end_b", branch_label="Good hotel", feedback="Clean direct noun modification いいホテル."),
                    ],
                ),
                "end_a": chat_turn(
                    [chat_msg("ありがとうございます！新しいホテル、楽しみです。", "Thanks! Looking forward to the new hotel!")],
                    is_end=True,
                    end_summary="Hotel picked! You mastered direct い-adj noun modification and 4-cell conjugations.",
                ),
                "end_b": chat_turn(
                    [chat_msg("ありがとうございます！お金もあまり高くないですね。", "Thanks! And it's not too expensive either!")],
                    is_end=True,
                    end_summary="Budget hotel locked in — irregular いい, あまり+neg, and prices nailed!",
                ),
            },
        ),
        # ------------------------------------------------------------------
        # CHAT-N5-45-04: Debriefing a Difficult Test (11 user turns, 4 branches, 2 endings)
        # ------------------------------------------------------------------
        _chat(
            "CHAT-N5-45-04",
            "Debriefing a Difficult Test",
            "Tom texts right after class to debrief today's Japanese test and talk about the teacher and next week.",
            "Tom",
            "T",
            "Classmate",
            {
                "t1": chat_turn(
                    [
                        chat_msg("おつかれさま！", "Good job today!"),
                        chat_msg("今日のテストは難しかったですか。", "Was today's test difficult?"),
                    ],
                    prompt="Answer using past い-adjective forms:",
                    options=[
                        chat_opt("o1", "はい、とても難しかったです。", "Yes, it was very difficult.", "correct", "t2a", branch_label="Very hard", feedback="とても + past affirmative 〜かったです."),
                        chat_opt("o2", "いいえ、あまり難しくなかったです。", "No, it wasn't very difficult.", "correct", "t2b", branch_label="Not very hard", feedback="あまり + past negative 〜くなかったです."),
                        chat_opt("o3", "いいえ、あまり難しかったです。", "あまり with affirmative.", "wrong", feedback="あまり always requires a negative ending."),
                    ],
                ),
                "t2a": chat_turn(
                    [chat_msg("本当に難しかったですね！長かったですか。", "It really was hard! Was it long?")],
                    prompt="Use 長い / 短い in past tense:",
                    options=[
                        chat_opt("o1", "はい、とても長かったです。", "Yes, it was very long.", "correct", "t3", branch_label="Very long", feedback="Clean past affirmative 長かったです."),
                        chat_opt("o2", "いいえ、長くなかったです。短かったです。", "No, it wasn't long. It was short.", "correct", "t3", branch_label="Short", feedback="Great pair of 長くなかった and 短かった."),
                        chat_opt("o3", "はい、長いでした。", "Invalid past い-adj.", "wrong", feedback="Conjugate to 長かったです, never 長いでした."),
                    ],
                ),
                "t2b": chat_turn(
                    [chat_msg("よかったですね！短かったですか。", "Nice! Was it short?")],
                    prompt="Confirm or deny with 短い / 長い in past tense:",
                    options=[
                        chat_opt("o1", "はい、短かったです。", "Yes, it was short.", "correct", "t3", branch_label="Short", feedback="Clean past affirmative 短かったです."),
                        chat_opt("o2", "いいえ、少し長かったです。", "No, it was a little long.", "correct", "t3", branch_label="A bit long", feedback="Clean past affirmative."),
                        chat_opt("o3", "はい、長かったです。", "Yes, it was long (doesn't match 'was it short?').", "wrong", feedback="Match はい with 短かったです, or いいえ with 長かったです."),
                    ],
                ),
                "t3": chat_turn(
                    [chat_msg("紙は何枚でしたか。", "How many sheets of paper was it?")],
                    prompt="Answer using flat counter 枚 + past copula でした:",
                    options=[
                        chat_opt("o1", "五枚でした。", "It was five sheets.", "correct", "t4", branch_label="5 sheets", feedback="Flat sheets take 枚 + noun past copula でした."),
                        chat_opt("o2", "八枚でした。", "It was eight sheets.", "correct", "t4", branch_label="8 sheets", feedback="Clean counter 枚 + でした."),
                        chat_opt("o3", "五冊でした。", "Uses 冊 for loose test sheets.", "wrong", feedback="Loose sheets of paper take 枚, not 冊."),
                    ],
                ),
                "t4": chat_turn(
                    [chat_msg("日本語を読むところは難しかったですか。", "Was the Japanese reading part difficult?")],
                    prompt="Review your reading part in past tense:",
                    options=[
                        chat_opt("o1", "はい、少し難しかったです。", "Yes, it was a little difficult.", "correct", "t5a", branch_label="Bit hard", feedback="Clean past affirmative い-adjective."),
                        chat_opt("o2", "いいえ、難しくないでした。", "Invalid past negative form of 難しい.", "wrong", feedback="Use いいえ、難しくなかったです (never 〜ないでした)."),
                        chat_opt("o3", "いいえ、難しくなかったです。", "No, it wasn't difficult.", "correct", "t5b", branch_label="Easy", feedback="Clean past negative 〜くなかったです."),
                    ],
                ),
                "t5a": chat_turn(
                    [chat_msg("私もです。昨日、長く勉強しましたか。", "Me too. Did you study long yesterday?")],
                    prompt="Answer with duration (no に!) + past verb:",
                    options=[
                        chat_opt("o1", "はい、三時間勉強しました。", "Yes, I studied for three hours.", "correct", "t6", branch_label="3 hours", feedback="Zero に after duration 三時間."),
                        chat_opt("o2", "いいえ、あまり勉強しませんでした。", "No, I didn't study very much.", "correct", "t6", branch_label="Not much", feedback="あまり + past negative ませんでした!"),
                        chat_opt("o3", "はい、三時間に勉強しました。", "Adds に after duration.", "wrong", feedback="Drop に after duration words."),
                    ],
                ),
                "t5b": chat_turn(
                    [chat_msg("すごいですね！昨日、どのくらい勉強しましたか。", "Amazing! How long did you study yesterday?")],
                    prompt="Give a study duration with NO に:",
                    options=[
                        chat_opt("o1", "二時間半勉強しました。", "I studied for 2.5 hours.", "correct", "t6", branch_label="2.5 hours", feedback="Zero に after duration 二時間半."),
                        chat_opt("o2", "一時間だけ勉強しました。", "I studied for only one hour.", "correct", "t6", branch_label="1 hour only", feedback="Clean duration + だけ."),
                        chat_opt("o3", "二時間半に勉強しました。", "Adds に after duration.", "wrong", feedback="Never add に after durations."),
                    ],
                ),
                "t6": chat_turn(
                    [chat_msg("教室はどうでしたか。寒かったですか。", "How was the classroom? Was it cold?")],
                    prompt="Describe the classroom temperature in past tense:",
                    options=[
                        chat_opt("o1", "はい、少し寒かったです。", "Yes, it was a little cold.", "correct", "t7", branch_label="Cold room", feedback="Clean past affirmative 寒かったです."),
                        chat_opt("o2", "いいえ、寒くなかったです。暑かったです。", "No, it wasn't cold. It was hot.", "correct", "t7", branch_label="Hot room", feedback="Great pair of 寒くなかった and 暑かった."),
                        chat_opt("o3", "いいえ、寒いじゃなかったです。", "Invalid negation.", "wrong", feedback="Use 寒くなかったです for い-adjectives."),
                    ],
                ),
                "t7": chat_turn(
                    [chat_msg("教室は広かったですか。", "Was the classroom spacious?")],
                    prompt="Contrast 広い and 狭い in past tense:",
                    options=[
                        chat_opt("o1", "いいえ、狭かったです。", "No, it was cramped.", "correct", "t8a", branch_label="Cramped", feedback="Clean past affirmative 狭かったです."),
                        chat_opt("o2", "はい、広かったです。", "Yes, it was spacious.", "correct", "t8b", branch_label="Spacious", feedback="Clean past affirmative 広かったです."),
                        chat_opt("o3", "いいえ、広いなかったです。", "Forgot to drop い.", "wrong", feedback="Drop い → 広くなかったです (or 狭かったです)."),
                    ],
                ),
                "t8a": chat_turn(
                    [chat_msg("狭い教室はたいへんですね。先生は優しかったですか。", "A cramped room is tough. Was the teacher kind?")],
                    prompt="Answer using 優しかったです or 優しくなかったです:",
                    options=[
                        chat_opt("o1", "はい、とても優しかったです。", "Yes, the teacher was very kind.", "correct", "t9", branch_label="Very kind", feedback="とても + past affirmative 優しかったです."),
                        chat_opt("o2", "はい、いい先生でした。", "Yes, a good teacher.", "correct", "t9", branch_label="Good teacher", feedback="Direct prenominal いい + noun + past copula でした!"),
                        chat_opt("o3", "はい、優しいでした。", "Invalid form.", "wrong", feedback="Conjugate to 優しかったです."),
                    ],
                ),
                "t8b": chat_turn(
                    [chat_msg("広い教室、いいですね！先生も優しかったですか。", "Spacious classroom, nice! Was the teacher kind too?")],
                    prompt="Confirm the teacher was kind:",
                    options=[
                        chat_opt("o1", "はい、とても優しかったです。", "Yes, very kind.", "correct", "t9", branch_label="Very kind", feedback="Accurate past affirmative form."),
                        chat_opt("o2", "はい、優しかったです。", "Yes, kind.", "correct", "t9", branch_label="Kind", feedback="Clean past い-adjective."),
                        chat_opt("o3", "はい、あまり優しかったです。", "あまり needs negative.", "wrong", feedback="Use とても (not あまり) with affirmative adjectives."),
                    ],
                ),
                "t9": chat_turn(
                    [chat_msg("今日のクラスは楽しかったですか。", "Was today's class fun?")],
                    prompt="Answer with 楽しかったです or 楽しくなかったです:",
                    options=[
                        chat_opt("o1", "はい、楽しかったです。", "Yes, it was fun.", "correct", "t10", branch_label="Fun", feedback="Clean past affirmative 楽しかったです."),
                        chat_opt("o2", "いいえ、あまり楽しくなかったです。", "No, it wasn't very fun.", "correct", "t10", branch_label="Not very fun", feedback="あまり + past negative 〜くなかったです."),
                        chat_opt("o3", "いいえ、楽しくないです。", "Non-past tense.", "wrong", feedback="Keep today's finished class in past tense: 楽しくなかったです."),
                    ],
                ),
                "t10": chat_turn(
                    [chat_msg("てすとのけっか、よかったですか。", "Was your test result good?")],
                    prompt="Answer using irregular いい in past tense:",
                    options=[
                        chat_opt("o1", "はい、よかったです。", "Yes, it was good.", "correct", "t11a", branch_label="よかった", feedback="Irregular past affirmative of いい is よかったです!"),
                        chat_opt("o2", "いいえ、あまりよくなかったです。", "No, it wasn't very good.", "correct", "t11b", branch_label="よくなかった", feedback="Irregular past negative of いい is よくなかったです!"),
                        chat_opt("o3", "いいえ、いくなかったです。", "Invalid stem for いい.", "wrong", feedback="Always use よくなかったです, never いくなかったです."),
                    ],
                ),
                "t11a": chat_turn(
                    [chat_msg("おめでとう！来週のテストも長いですか。", "Congrats! Is next week's test long too?")],
                    prompt="Shift cleanly back to non-past for next week:",
                    options=[
                        chat_opt("o1", "いいえ、短いです。", "No, it's short.", "correct", "end_a", branch_label="Short", feedback="Clean shift to non-past 短い for 来週."),
                        chat_opt("o2", "いいえ、あまり長くないです。", "No, it's not very long.", "correct", "end_a", branch_label="Not long", feedback="あまり + non-past negative 〜くないです."),
                        chat_opt("o3", "いいえ、長くなかったです。", "Past tense for next week.", "wrong", feedback="Use non-past 長くないです for next week."),
                    ],
                ),
                "t11b": chat_turn(
                    [chat_msg("だいじょうぶです！来週、図書館で勉強しますか。", "It's okay! Shall we study at the library next week?")],
                    prompt="Confirm studying together next week (zero に on 来週!):",
                    options=[
                        chat_opt("o1", "はい、来週、二時間勉強します。", "Yes, let's study for two hours next week.", "correct", "end_b", branch_label="Study 2 hr", feedback="Zero に on both 来週 and 二時間!"),
                        chat_opt("o2", "はい、月曜日の午後に会います。", "Yes, let's meet Monday afternoon.", "correct", "end_b", branch_label="Monday PM", feedback="Specific day + に."),
                        chat_opt("o3", "はい、来週に勉強しました。", "Wrong に and past tense.", "wrong", feedback="Drop に after 来週 and use non-past 勉強します."),
                    ],
                ),
                "end_a": chat_turn(
                    [chat_msg("よかったですね！おつかれさま！", "Nice! Good job today!")],
                    is_end=True,
                    end_summary="Great test debrief — all 4 い-adjective tenses and irregular いい nailed!",
                ),
                "end_b": chat_turn(
                    [chat_msg("ありがとうございます！また来週！", "Thanks! See you next week!")],
                    is_end=True,
                    end_summary="Next study session locked in — past & non-past adjectives mastered!",
                ),
            },
        ),
        # ------------------------------------------------------------------
        # CHAT-N5-45-05: Busy Week & Tomorrow's Schedule (11 user turns, 4 branches, 2 endings)
        # ------------------------------------------------------------------
        _chat(
            "CHAT-N5-45-05",
            "Busy Week & Tomorrow's Schedule",
            "Emma checks in on your busy week, its highlights, and how tomorrow's schedule looks.",
            "Emma",
            "E",
            "Friend",
            {
                "t1": chat_turn(
                    [
                        chat_msg("こんにちは！今週は忙しかったですか。", "Hi! Were you busy this week?"),
                    ],
                    prompt="Answer honestly using past い-adjective forms:",
                    options=[
                        chat_opt("o1", "はい、とても忙しかったです。", "Yes, I was very busy.", "correct", "t2a", branch_label="Very busy", feedback="とても + past affirmative 忙しかったです."),
                        chat_opt("o2", "いいえ、あまり忙しくなかったです。", "No, I wasn't very busy.", "correct", "t2b", branch_label="Not busy", feedback="あまり + past negative 〜くなかったです."),
                        chat_opt("o3", "はい、忙しいです。", "Non-past tense.", "wrong", feedback="Match the past question with 忙しかったです."),
                    ],
                ),
                "t2a": chat_turn(
                    [chat_msg("忙しかったですか！何曜日が忙しかったですか。", "So busy! Which day was busy?")],
                    prompt="Name a weekday and confirm with past tense:",
                    options=[
                        chat_opt("o1", "月曜日がとても忙しかったです。", "Monday was very busy.", "correct", "t3", branch_label="Monday", feedback="Focus が + とても + past affirmative."),
                        chat_opt("o2", "火曜日と水曜日が忙しかったです。", "Tuesday and Wednesday were busy.", "correct", "t3", branch_label="Tue & Wed", feedback="Exhaustive と + past affirmative."),
                        chat_opt("o3", "月曜日に忙しいでした。", "Wrong particle and invalid past い-adj.", "wrong", feedback="Use が and conjugate to 忙しかったです."),
                    ],
                ),
                "t2b": chat_turn(
                    [chat_msg("よかったですね！仕事は少なかったですか。", "Nice! Was there little work?")],
                    prompt="Confirm with 少ない / 多い in past tense:",
                    options=[
                        chat_opt("o1", "はい、仕事は少なかったです。", "Yes, there was little work.", "correct", "t3", branch_label="Little work", feedback="Clean past affirmative 少なかったです."),
                        chat_opt("o2", "はい、あまり多くなかったです。", "Yes, there wasn't very much.", "correct", "t3", branch_label="Not much", feedback="あまり + past negative 〜くなかったです."),
                        chat_opt("o3", "はい、少なかったでした。", "Redundant でした after かった.", "wrong", feedback="Use です (not でした) after 〜かった!"),
                    ],
                ),
                "t3": chat_turn(
                    [chat_msg("毎日、仕事や勉強は長かったですか。", "Were work or study long each day?")],
                    prompt="Use 長い / 短い in past tense:",
                    options=[
                        chat_opt("o1", "はい、長かったです。十時間でした。", "Yes, long. Ten hours.", "correct", "t4", branch_label="10 hours", feedback="Great pair: い-adj 〜かったです + noun でした!"),
                        chat_opt("o2", "いいえ、あまり長くなかったです。", "No, not very long.", "correct", "t4", branch_label="Not long", feedback="Soft polite past negative."),
                        chat_opt("o3", "はい、長かったでした。", "Redundant でした.", "wrong", feedback="Say 長かったです, never 長かったでした."),
                    ],
                ),
                "t4": chat_turn(
                    [chat_msg("今週の天気はどうでしたか。", "How was this week's weather?")],
                    prompt="Answer using irregular いい in past tense:",
                    options=[
                        chat_opt("o1", "とてもよかったです。", "It was very good.", "correct", "t5a", branch_label="よかった", feedback="Past affirmative of いい is よかったです!"),
                        chat_opt("o2", "あまりよくなかったです。", "It wasn't very good.", "correct", "t5b", branch_label="よくなかった", feedback="Past negative of いい is よくなかったです!"),
                        chat_opt("o3", "あまり悪かったです。", "あまり needs negative.", "wrong", feedback="Pair あまり with negative よくなかったです."),
                    ],
                ),
                "t5a": chat_turn(
                    [chat_msg("よかったですね！寒かったですか。", "Nice! Was it cold?")],
                    prompt="Contrast 寒い and 暑い in past tense:",
                    options=[
                        chat_opt("o1", "いいえ、寒くなかったです。", "No, it wasn't cold.", "correct", "t6", branch_label="Not cold", feedback="Clean past negative 〜くなかったです."),
                        chat_opt("o2", "はい、朝は寒かったです。", "Yes, the mornings were cold.", "correct", "t6", branch_label="Cold AM", feedback="Clean past affirmative 寒かったです."),
                        chat_opt("o3", "いいえ、寒いじゃありませんでした。", "Invalid い-adj negation.", "wrong", feedback="Always conjugate to 寒くなかったです."),
                    ],
                ),
                "t5b": chat_turn(
                    [chat_msg("よくなかったですか。雨の日が多かったですか。", "Not good, huh. Were there many rainy days?")],
                    prompt="Confirm with 多い / 少ない in past tense:",
                    options=[
                        chat_opt("o1", "はい、多かったです。", "Yes, there were many.", "correct", "t6", branch_label="Many", feedback="Clean past affirmative 多かったです."),
                        chat_opt("o2", "いいえ、多くなかったです。", "No, there weren't many.", "correct", "t6", branch_label="Not many", feedback="Clean past negative 多くなかったです."),
                        chat_opt("o3", "はい、多くないでした。", "Contradicts はい and invalid form.", "wrong", feedback="Use はい、多かったです or いいえ、多くなかったです."),
                    ],
                ),
                "t6": chat_turn(
                    [chat_msg("今週、楽しいこともありましたか。", "Did you have fun things this week too?")],
                    prompt="Share a fun movie or tasty dinner in past tense:",
                    options=[
                        chat_opt("o1", "はい、いい映画を見ました。楽しかったです。", "Yes, I watched a good movie. It was fun.", "correct", "t7", branch_label="Good movie", feedback="Direct prenominal いい映画 + past 楽しかったです."),
                        chat_opt("o2", "はい、美味しいレストランへ行きました。", "Yes, I went to a delicious restaurant.", "correct", "t7", branch_label="Tasty meal", feedback="Direct prenominal 美味しい + noun."),
                        chat_opt("o3", "はい、楽しいの映画を見ました。", "Adds の after 楽しい.", "wrong", feedback="Drop の! い-adjectives attach directly before nouns."),
                    ],
                ),
                "t7": chat_turn(
                    [chat_msg("今日はどうですか。忙しいですか。", "How about today? Are you busy?")],
                    prompt="Shift cleanly back to non-past for today:",
                    options=[
                        chat_opt("o1", "いいえ、今日は忙しくないです。", "No, I'm not busy today.", "correct", "t8a", branch_label="Not busy today", feedback="Zero に after 今日 + non-past negative 〜くないです."),
                        chat_opt("o2", "はい、今日も少し忙しいです。", "Yes, I'm a little busy today too.", "correct", "t8b", branch_label="Busy today", feedback="Natural additive も + non-past affirmative."),
                        chat_opt("o3", "いいえ、今日は忙しくなかったです。", "Past tense for today.", "wrong", feedback="Use non-past 忙しくないです for today."),
                    ],
                ),
                "t8a": chat_turn(
                    [chat_msg("よかったですね！明日はどうですか。", "Nice! How about tomorrow?")],
                    prompt="Answer about tomorrow in non-past:",
                    options=[
                        chat_opt("o1", "明日は休みです。忙しくないです。", "Tomorrow is a day off. I'm not busy.", "correct", "t9", branch_label="Free tomorrow", feedback="Zero に after 明日 + clean non-past."),
                        chat_opt("o2", "明日はあまり忙しくないです。", "Tomorrow isn't very busy.", "correct", "t9", branch_label="Light day", feedback="あまり + non-past negative 〜くないです."),
                        chat_opt("o3", "明日は忙しくなかったです。", "Past tense for tomorrow.", "wrong", feedback="Use non-past 忙しくないです for tomorrow."),
                    ],
                ),
                "t8b": chat_turn(
                    [chat_msg("おつかれさま。明日は休みですか。", "Good work. Is tomorrow a day off?")],
                    prompt="Confirm tomorrow is free or not very busy:",
                    options=[
                        chat_opt("o1", "はい、休みです。とても楽しいでした。", "Invalid past form 楽しいでした.", "wrong", feedback="Never say 〜いでした — conjugate to 楽しかったです / いいです."),
                        chat_opt("o2", "はい、明日は休みです。", "Yes, tomorrow is a day off.", "correct", "t9", branch_label="Day off", feedback="Zero に after 明日 + present です."),
                        chat_opt("o3", "はい、明日は忙しくないです。", "Yes, tomorrow isn't busy.", "correct", "t9", branch_label="Not busy", feedback="Clean non-past negative."),
                    ],
                ),
                "t9": chat_turn(
                    [chat_msg("明日、午後三時に駅前のカフェで会いますか。", "Tomorrow, shall we meet at the cafe in front of the station at 3:00 PM?")],
                    prompt="Accept using time に and location:",
                    options=[
                        chat_opt("o1", "はい、いいカフェです。三時に会います。", "Yes, it's a good cafe. See you at 3:00.", "correct", "t10", branch_label="At 3:00", feedback="Prenominal いいカフェ + clock time に."),
                        chat_opt("o2", "はい、午後三時に行きます。", "Yes, I'll go at 3:00 PM.", "correct", "t10", branch_label="I'll go", feedback="Clock time takes に."),
                        chat_opt("o3", "はい、午後三時で行きます。", "Uses で instead of に.", "wrong", feedback="Clock times always take に, never で."),
                    ],
                ),
                "t10": chat_turn(
                    [chat_msg("明日の天気は暑くないですね。", "Tomorrow's weather won't be hot, right?")],
                    prompt="Agree or describe tomorrow's weather:",
                    options=[
                        chat_opt("o1", "はい、寒くないです。いい天気です。", "Yes, not cold. Good weather.", "correct", "t11a", branch_label="Nice weather", feedback="Direct prenominal いい天気."),
                        chat_opt("o2", "いいえ、少し寒いです。", "No, it's a little cold.", "correct", "t11b", branch_label="A bit cold", feedback="Clear correction with non-past 寒い."),
                        chat_opt("o3", "はい、よくない天気です。", "Contradicts saying it's pleasant.", "wrong", feedback="Match はい with positive weather, or いいえ with negative."),
                    ],
                ),
                "t11a": chat_turn(
                    [chat_msg("いいですね！新しいカメラも持って行きますか。", "Nice! Will you bring your new camera too?")],
                    prompt="Reply about bringing the new camera (watch 持!):",
                    options=[
                        chat_opt("o1", "はい、新しいカメラで行きます。", "Yes, I'll go with my new camera.", "correct", "end_a", branch_label="Bring camera", feedback="Direct prenominal 新しいカメラ."),
                        chat_opt("o2", "はい、いいカメラです。持って行きます。", "Yes, it's a good camera. I'll bring it.", "correct", "end_a", branch_label="Good camera", feedback="Direct prenominal いいカメラ."),
                        chat_opt("o3", "はい、新しいのカメラです。", "Adds の after 新しい.", "wrong", feedback="Drop の before カメラ!"),
                    ],
                ),
                "t11b": chat_turn(
                    [chat_msg("じゃあ、冷たいジュースではなく、あたたかいコーヒーを飲みますか。", "Then let's drink hot coffee instead of cold juice?")],
                    prompt="Agree warmly for tomorrow's cafe trip:",
                    options=[
                        chat_opt("o1", "はい、あたたかいコーヒーがいいです。", "Yes, hot coffee is good.", "correct", "end_b", branch_label="Hot coffee", feedback="Natural direct い-adj + がいいです."),
                        chat_opt("o2", "はい、あたたかいコーヒーを飲みます。", "Yes, I'll drink hot coffee.", "correct", "end_b", branch_label="Sounds good", feedback="Clean non-past object + verb."),
                        chat_opt("o3", "はい、冷たいコーヒーが寒いです。", "Awkward phrasing.", "wrong", feedback="Use あたたかいコーヒーがいいです."),
                    ],
                ),
                "end_a": chat_turn(
                    [chat_msg("ありがとうございます！明日、会います。", "Thanks! See you tomorrow!")],
                    is_end=True,
                    end_summary="Tomorrow's cafe hangout set — full 4-cell い-adjective matrix mastered!",
                ),
                "end_b": chat_turn(
                    [chat_msg("ありがとうございます！カフェで会います。", "Thanks! See you at the cafe!")],
                    is_end=True,
                    end_summary="Batch 09 complete — ready for Gateway Exam 03!",
                ),
            },
        ),
    ]
    return build_conversation_lab_node(
        node_id="N5-NODE-45",
        batch_number=9,
        slug="conversation-milestone-lab-09",
        title="Conversation Lab: Reviews, Weather & Prices",
        display_order=45,
        prerequisites=["N5-NODE-44"],
        pedagogical_focus="5 extended single-topic branching chats (11 turns each) synthesizing Nodes 01-44: full 4-cell い-adjective matrix, irregular いい, あまり+neg, とても, and direct noun modification.",
        grammar_summary={
            "rule_id": "GR-N5-45",
            "name": "Conversation Lab: Reviews, Weather & Prices",
            "syntax_pattern": "[〜い] です / [〜くない] です / [〜かった] です / [〜くなかった] です",
            "explanation": "Zero new vocabulary or kanji. 5 extended 11-turn branching chats strictly limited to Nodes 01-44.",
            "particle_mechanics": "Tests irregular いい → よくない/よかった/よくなかった, mandatory あまり + negative pairing, and zero の before nouns.",
        },
        chats=chats,
    )
