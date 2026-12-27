#!/usr/bin/env python3
"""
Branching text-message Conversation Labs 06-10 (N5-NODE-30, 35, 40, 45, 50).
Strictly scoped to knowledge unlocked in preceding grammar nodes.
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


def build_lab_30() -> Dict[str, Any]:
    """N5-NODE-30: Daily Schedules & Appointments (strictly Nodes 01-29)."""
    chats = [
        _chat(
            "CHAT-N5-30-01",
            "Morning Routine",
            "Ken asks what time you wake up and leave home.",
            "Ken",
            "K",
            "Classmate",
            {
                "t1": chat_turn(
                    [chat_msg("毎日何時に起きますか。", "What time do you wake up every day?")],
                    prompt="Tell Ken you wake up at 7:00 or 6:30:",
                    options=[
                        chat_opt("o1", "七時に起きます。", "I wake up at 7:00.", "correct", "t2_seven", branch_label="7:00", feedback="Specific clock time takes に before 起きます."),
                        chat_opt("o2", "六時半に起きます。", "I wake up at 6:30.", "correct", "t2_half", branch_label="With 半", feedback="半 means 'half past' (30 minutes)."),
                        chat_opt("o3", "毎日七時で起きます。", "Uses で instead of に.", "wrong", feedback="Specific clock times take に, never で."),
                    ],
                ),
                "t2_seven": chat_turn(
                    [chat_msg("いいですね！何時に寝ますか。", "Nice! What time do you go to sleep?")],
                    prompt="Answer that you go to sleep at 11:00 PM:",
                    options=[
                        chat_opt("o1", "午後十一時に寝ます。", "I go to sleep at 11:00 PM.", "correct", "end_a", branch_label="With 午後", feedback="午後 clearly marks PM before the time."),
                        chat_opt("o2", "夜の十一時に寝ます。", "I go to sleep at 11 at night.", "correct", "end_b", branch_label="With 夜", feedback="夜の十一時 sounds very natural in everyday speech."),
                        chat_opt("o3", "午前十一時に寝ます。", "Says 11:00 AM.", "wrong", feedback="午前 means AM; use 午後 or 夜 for PM."),
                    ],
                ),
                "t2_half": chat_turn(
                    [chat_msg("朝、いいですね！朝ごはんは食べますか。", "Morning, nice! Do you eat breakfast?")],
                    prompt="Say you eat bread and coffee at 7:00:",
                    options=[
                        chat_opt("o1", "はい、七時にパンを食べます。", "Yes, I eat bread at 7:00.", "correct", "end_a", branch_label="Clock に", feedback="Clock time 七時に + object を."),
                        chat_opt("o2", "はい、毎朝コーヒーを飲みます。", "Yes, I drink coffee every morning.", "correct", "end_b", branch_label="Relative 毎朝", feedback="Notice 毎朝 takes NO に!"),
                        chat_opt("o3", "はい、毎朝にコーヒーを飲みます。", "Adds に after 毎朝.", "wrong", feedback="Relative time words like 毎朝・毎日 never take に."),
                    ],
                ),
                "end_a": chat_turn(
                    [chat_msg("ああ、そうですか。ありがとうございます！", "Oh, I see. Thanks!")],
                    is_end=True,
                    end_summary="You kept specific clock に distinct from relative time words!",
                ),
                "end_b": chat_turn(
                    [chat_msg("いいですね！", "Nice!")],
                    is_end=True,
                    end_summary="Natural morning routine check-in!",
                ),
            },
        ),
        _chat(
            "CHAT-N5-30-02",
            "Setting Up a Study Meeting",
            "Maria wants to study together tomorrow afternoon.",
            "Maria",
            "M",
            "Study partner",
            {
                "t1": chat_turn(
                    [chat_msg("明日、図書館で勉強しますか。", "Will you study at the library tomorrow?")],
                    prompt="Agree and suggest meeting at 2:00 PM:",
                    options=[
                        chat_opt("o1", "はい。午後二時に会います。", "Yes. Let's meet at 2:00 PM.", "correct", "t2_two", branch_label="Exact time", feedback="Notice 明日 takes no に, while 二時 takes に."),
                        chat_opt("o2", "はい、明日の午後に会います。", "Yes, let's meet tomorrow afternoon.", "correct", "t2_pm", branch_label="Afternoon", feedback="Natural pairing of 明日の午後."),
                        chat_opt("o3", "はい、明日に二時で会います。", "Wrong particles on both time words.", "wrong", feedback="Drop に after 明日 and use に (not で) after 二時."),
                    ],
                ),
                "t2_two": chat_turn(
                    [chat_msg("二時から何時まで勉強しますか。", "From 2:00 until what time will we study?")],
                    prompt="Say from 2:00 until 5:00:",
                    options=[
                        chat_opt("o1", "二時から五時までです。", "From 2:00 until 5:00.", "correct", "end_a", branch_label="Time range", feedback="Clean から〜まで schedule window."),
                        chat_opt("o2", "五時まで勉強します。", "We'll study until 5:00.", "correct", "end_b", branch_label="Concise", feedback="Omitting the repeated starting time sounds natural."),
                        chat_opt("o3", "二時まで五時から勉強します。", "Swapped から and まで.", "wrong", feedback="Use から on the start time and まで on the end time."),
                    ],
                ),
                "t2_pm": chat_turn(
                    [chat_msg("今日は何時ですか。", "What time is it right now? / Today?")],
                    prompt="Check the time and say it's 4:15:",
                    options=[
                        chat_opt("o1", "今、四時十五分です。", "It's 4:15 now.", "correct", "end_a", branch_label="四時 (yo-ji)", feedback="Accurate clock reading with 今."),
                        chat_opt("o2", "四時十五分です。", "It's 4:15.", "correct", "end_b", branch_label="Direct", feedback="Clean and concise clock reply."),
                        chat_opt("o3", "今に四時十五分です。", "Adds に after 今.", "wrong", feedback="今 (now) is a relative time word — never add に."),
                    ],
                ),
                "end_a": chat_turn(
                    [chat_msg("わかりました。明日会います！", "Got it. See you tomorrow!")],
                    is_end=True,
                    end_summary="You scheduled a meeting using から〜まで and time に cleanly!",
                ),
                "end_b": chat_turn(
                    [chat_msg("ありがとうございます！", "Thanks!")],
                    is_end=True,
                    end_summary="Crisp appointment texting!",
                ),
            },
        ),
        _chat(
            "CHAT-N5-30-03",
            "Shop Opening Hours",
            "Tom asks what days the shop is closed and when it opens.",
            "Tom",
            "T",
            "Friend",
            {
                "t1": chat_turn(
                    [chat_msg("その店は何曜日が休みですか。", "What day of the week is that shop closed?")],
                    prompt="Tell Tom it is closed on Mondays (or Wednesdays):",
                    options=[
                        chat_opt("o1", "月曜日が休みです。", "It is closed on Monday.", "correct", "t2_mon", branch_label="Monday", feedback="Focus が naturally answers 何曜日が〜."),
                        chat_opt("o2", "休みは水曜日です。", "Its day off is Wednesday.", "correct", "t2_wed", branch_label="Topic 休みは", feedback="Sets 休み as topic before naming 水曜日."),
                        chat_opt("o3", "月曜に休みです。", "Drops 日 from 月曜日.", "wrong", feedback="Keep the full day name 月曜日."),
                    ],
                ),
                "t2_mon": chat_turn(
                    [chat_msg("午前は何時からですか。", "What time does it open in the morning?")],
                    prompt="Say it opens from 9:00 AM to 6:00 PM:",
                    options=[
                        chat_opt("o1", "午前九時から午後六時までです。", "From 9:00 AM to 6:00 PM.", "correct", "end_a", branch_label="Full hours", feedback="Complete AM/PM span with から〜まで."),
                        chat_opt("o2", "九時から六時までです。", "From 9 to 6.", "correct", "end_b", branch_label="Concise", feedback="Short, practical reply."),
                        chat_opt("o3", "午前九時に午後六時です。", "Missing から and まで.", "wrong", feedback="Use から〜まで for opening hour spans."),
                    ],
                ),
                "t2_wed": chat_turn(
                    [chat_msg("土曜日も行きますか。", "Will you go on Saturday too?")],
                    prompt="Say yes, you go on Saturdays:",
                    options=[
                        chat_opt("o1", "はい、土曜日に行きます。", "Yes, I go on Saturday.", "correct", "end_a", branch_label="Specific day に", feedback="Specific days of the week take に before verbs."),
                        chat_opt("o2", "はい、日曜日に友達と行きます。", "Yes, I go with a friend on Sunday.", "correct", "end_b", branch_label="Sunday + friend", feedback="Combines day に and companion と."),
                        chat_opt("o3", "はい、毎日に行きます。", "Adds に after 毎日.", "wrong", feedback="Never add に after 毎日."),
                    ],
                ),
                "end_a": chat_turn(
                    [chat_msg("ありがとうございます！", "Thanks!")],
                    is_end=True,
                    end_summary="You handled days of the week and opening hours cleanly!",
                ),
                "end_b": chat_turn(
                    [chat_msg("ああ、そうですか。ありがとうございます。", "Oh, I see. Thanks!")],
                    is_end=True,
                    end_summary="Great schedule check!",
                ),
            },
        ),
        _chat(
            "CHAT-N5-30-04",
            "Yesterday vs Tomorrow",
            "Yuki mixes up the day of the week and texts you.",
            "Yuki",
            "Y",
            "Classmate",
            {
                "t1": chat_turn(
                    [chat_msg("今日は木曜日ですか。", "Is today Thursday?")],
                    prompt="Correct Yuki — today is Friday (so tomorrow is Saturday):",
                    options=[
                        chat_opt("o1", "いいえ、今日は金曜日です。", "No, today is Friday.", "correct", "t2_fri", branch_label="Direct fix", feedback="Zero に after 今日, clear weekday 金曜日."),
                        chat_opt("o2", "いいえ、違います。金曜日です。明日は土曜日です。", "No, that's wrong. It's Friday. Tomorrow is Saturday.", "correct", "t2_sat", branch_label="Add tomorrow", feedback="Connects 今日, 明日, and weekdays naturally."),
                        chat_opt("o3", "いいえ、今日に金曜日です。", "Adds に after 今日.", "wrong", feedback="Never put に after relative time word 今日."),
                    ],
                ),
                "t2_fri": chat_turn(
                    [chat_msg("昨日は水曜日でしたね。", "Yesterday was Wednesday, right?")],
                    prompt="No — yesterday was Thursday:",
                    options=[
                        chat_opt("o1", "いいえ、木曜日です。", "No, Thursday.", "correct", "end_a", branch_label="Concise", feedback="Clean correction."),
                        chat_opt("o2", "いいえ、昨日は木曜日です。", "No, yesterday was Thursday.", "correct", "end_b", branch_label="Full sentence", feedback="Uses 昨日 without に."),
                        chat_opt("o3", "はい、木曜日です。", "Uses はい while correcting.", "wrong", feedback="Start with いいえ when correcting a wrong day."),
                    ],
                ),
                "t2_sat": chat_turn(
                    [chat_msg("土曜日は休みですか。", "Is Saturday a day off?")],
                    prompt="Confirm that Saturday and Sunday are days off:",
                    options=[
                        chat_opt("o1", "はい、土曜日と日曜日は休みです。", "Yes, Saturday and Sunday are days off.", "correct", "end_a", branch_label="Weekend", feedback="Exact pairing with と."),
                        chat_opt("o2", "はい、休みです。", "Yes, it's a day off.", "correct", "end_b", branch_label="Short", feedback="Natural confirmation."),
                        chat_opt("o3", "はい、休みではありません。", "Contradicts はい.", "wrong", feedback="Use affirmative です to confirm it's a day off."),
                    ],
                ),
                "end_a": chat_turn(
                    [chat_msg("ああ、そうですか。ありがとうございます！", "Oh, I see. Thanks!")],
                    is_end=True,
                    end_summary="You kept all 7 weekdays and relative time rules straight!",
                ),
                "end_b": chat_turn(
                    [chat_msg("わかりました。", "Got it.")],
                    is_end=True,
                    end_summary="Clean calendar check!",
                ),
            },
        ),
        _chat(
            "CHAT-N5-30-05",
            "This Week's Plans",
            "Lisa asks about your week and next week's class day.",
            "Lisa",
            "L",
            "Friend",
            {
                "t1": chat_turn(
                    [chat_msg("今週、何曜日に大学へ行きますか。", "What day this week are you going to university?")],
                    prompt="Tell Lisa you go on Tuesday and Thursday:",
                    options=[
                        chat_opt("o1", "火曜日と木曜日に行きます。", "I go on Tuesday and Thursday.", "correct", "t2_tue", branch_label="Two days に", feedback="Specific weekdays take に before 行きます."),
                        chat_opt("o2", "火曜日に行きます。木曜日も行きます。", "I go on Tuesday. I go on Thursday too.", "correct", "t2_mo", branch_label="With も", feedback="も cleanly replaces に/は when adding a second day."),
                        chat_opt("o3", "今週に火曜日で行きます。", "Adds に to 今週 and で to day.", "wrong", feedback="Drop に after 今週 and use に after 火曜日."),
                    ],
                ),
                "t2_tue": chat_turn(
                    [chat_msg("昼休みは何時からですか。", "What time does lunch break start?")],
                    prompt="Say lunch break is from 12:00 to 1:00:",
                    options=[
                        chat_opt("o1", "十二時から一時までです。", "From 12:00 to 1:00.", "correct", "end_a", branch_label="Span", feedback="Clean から〜まで schedule."),
                        chat_opt("o2", "昼の十二時からです。", "From 12:00 noon.", "correct", "end_b", branch_label="Start time", feedback="Uses 昼 naturally."),
                        chat_opt("o3", "十二時まで一時からです。", "Reversed から and まで.", "wrong", feedback="Start with 十二時から and end with 一時まで."),
                    ],
                ),
                "t2_mo": chat_turn(
                    [chat_msg("来週の月曜日に会いますか。", "Shall we meet next Monday?")],
                    prompt="Confirm meeting at 10:00 AM:",
                    options=[
                        chat_opt("o1", "はい、午前十時に会います。", "Yes, let's meet at 10:00 AM.", "correct", "end_a", branch_label="AM time", feedback="Specific time takes に."),
                        chat_opt("o2", "はい、月曜日の十時に会います。", "Yes, Monday at 10:00.", "correct", "end_b", branch_label="Day + time", feedback="Natural の connector between day and time."),
                        chat_opt("o3", "はい、午前十時で会います。", "Uses で instead of に.", "wrong", feedback="Always use に with clock times."),
                    ],
                ),
                "end_a": chat_turn(
                    [chat_msg("ありがとうございます！", "Thanks!")],
                    is_end=True,
                    end_summary="All Batch 06 time & calendar rules mastered — ready for Gateway Exam 02!",
                ),
                "end_b": chat_turn(
                    [chat_msg("わかりました。来週会います。", "Got it. See you next week!")],
                    is_end=True,
                    end_summary="Great weekly scheduling chat!",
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


def build_lab_35() -> Dict[str, Any]:
    """N5-NODE-35: Shopping, Quantities & Frequency (strictly Nodes 01-34)."""
    chats = [
        _chat(
            "CHAT-N5-35-01",
            "At the Bakery",
            "You're ordering bread and coffee with the shop clerk.",
            "Shop Clerk",
            "S",
            "Bakery staff",
            {
                "t1": chat_turn(
                    [chat_msg("パンをいくつ買いますか。", "How many pieces of bread will you buy?")],
                    prompt="Order two pieces of bread politely with ください:",
                    options=[
                        chat_opt("o1", "パンを二つください。", "Two pieces of bread, please.", "correct", "t2_two", branch_label="Native counter", feedback="Generic native counter 二つ + をください!"),
                        chat_opt("o2", "パンを三つください。", "Three pieces of bread, please.", "correct", "t2_three", branch_label="Order three", feedback="Exact counter 三つ + をください."),
                        chat_opt("o3", "パンを二人ください。", "Uses 人 (people counter) for bread.", "wrong", feedback="人 counts people! Use つ counters (一つ・二つ・三つ) for bread."),
                    ],
                ),
                "t2_two": chat_turn(
                    [chat_msg("はい、二つですね。六百円です。", "Yes, two. That is 600 yen.")],
                    prompt="Ask how much the coffee is too:",
                    options=[
                        chat_opt("o1", "コーヒーはいくらですか。", "How much is the coffee?", "correct", "end_a", branch_label="Ask price", feedback="Exact price question pattern [N] は いくらですか."),
                        chat_opt("o2", "このコーヒーはいくらですか。", "How much is this coffee?", "correct", "end_b", branch_label="Point with この", feedback="Natural counter inquiry with prenominal この."),
                        chat_opt("o3", "コーヒーはいくつですか。", "Asks quantity instead of price.", "wrong", feedback="いくつ asks 'how many'; use いくら for 'how much (money)'."),
                    ],
                ),
                "t2_three": chat_turn(
                    [chat_msg("はい、三つで九百円です。", "Yes, three is 900 yen.")],
                    prompt="Confirm the total price and thank them:",
                    options=[
                        chat_opt("o1", "はい、九百円ですね。ありがとうございます。", "Yes, 900 yen. Thank you.", "correct", "end_a", branch_label="Polite confirm", feedback="Natural confirmation with ね."),
                        chat_opt("o2", "わかりました。ありがとうございます。", "Got it. Thank you.", "correct", "end_b", branch_label="Short", feedback="Clean polite close."),
                        chat_opt("o3", "はい、九百人です。", "Uses 人 (people) instead of 円 (yen).", "wrong", feedback="Currency is always 円 (en)."),
                    ],
                ),
                "end_a": chat_turn(
                    [chat_msg("コーヒーは三百円です。ありがとうございます！", "Coffee is 300 yen. Thank you!")],
                    is_end=True,
                    end_summary="You ordered cleanly with native counters and いくら/円!",
                ),
                "end_b": chat_turn(
                    [chat_msg("ありがとうございます！", "Thank you!")],
                    is_end=True,
                    end_summary="Smooth bakery checkout!",
                ),
            },
        ),
        _chat(
            "CHAT-N5-35-02",
            "How Many People?",
            "Restaurant staff texts confirming your group's table.",
            "Staff",
            "R",
            "Restaurant",
            {
                "t1": chat_turn(
                    [chat_msg("何人ですか。", "How many people?")],
                    prompt="Say there are two people (or four people):",
                    options=[
                        chat_opt("o1", "二人です。", "Two people.", "correct", "t2_two", branch_label="Irregular 二人", feedback="Remember 二人 is read 'futari' (irregular!)."),
                        chat_opt("o2", "四人です。", "Four people.", "correct", "t2_four", branch_label="Four (yo-nin)", feedback="Four people is 四人 ('yonin')."),
                        chat_opt("o3", "二つです。", "Uses object counter for people.", "wrong", feedback="Always use 人 for people (一人・二人・三人・四人)."),
                    ],
                ),
                "t2_two": chat_turn(
                    [chat_msg("わかりました。七時に来ますか。", "Got it. Are you coming at 7:00?")],
                    prompt="Confirm yes, at 7:00:",
                    options=[
                        chat_opt("o1", "はい、七時に行きます。", "Yes, we'll go at 7:00.", "correct", "end_a", branch_label="Confirm time", feedback="Clean clock time に + 行きます."),
                        chat_opt("o2", "はい、そうです。", "Yes, that's right.", "correct", "end_b", branch_label="Short", feedback="Natural confirmation."),
                        chat_opt("o3", "はい、七時で来ます。", "Uses で instead of に.", "wrong", feedback="Clock time takes に."),
                    ],
                ),
                "t2_four": chat_turn(
                    [chat_msg("何人で来ますか。一人ですか。", "How many coming? One person?")],
                    prompt="Clarify no, there are four people (not one):",
                    options=[
                        chat_opt("o1", "いいえ、一人ではありません。四人です。", "No, not one. Four people.", "correct", "end_a", branch_label="Clarify", feedback="Clear contrast between 一人 and 四人."),
                        chat_opt("o2", "いいえ、違います。四人です。", "No, that's wrong. Four people.", "correct", "end_b", branch_label="Direct", feedback="Polite correction with 違います."),
                        chat_opt("o3", "はい、四人です。", "Uses はい while correcting.", "wrong", feedback="Start with いいえ since they guessed 一人."),
                    ],
                ),
                "end_a": chat_turn(
                    [chat_msg("ありがとうございます！", "Thank you!")],
                    is_end=True,
                    end_summary="You nailed irregular people counters 一人・二人・四人!",
                ),
                "end_b": chat_turn(
                    [chat_msg("わかりました。", "Understood.")],
                    is_end=True,
                    end_summary="Quick, accurate group confirmation!",
                ),
            },
        ),
        _chat(
            "CHAT-N5-35-03",
            "Counting Books, Shirts & Pens",
            "Ken asks what you bought today.",
            "Ken",
            "K",
            "Friend",
            {
                "t1": chat_turn(
                    [chat_msg("今日、何を買いますか。", "What will you buy today?"), chat_msg("本を何冊買いますか。", "How many books are you buying?")],
                    prompt="Answer using the book counter 冊 (two books or three books):",
                    options=[
                        chat_opt("o1", "本を二冊買います。", "I'll buy two books.", "correct", "t2_books", branch_label="Counter 冊", feedback="冊 specifically counts bound items like books and notebooks."),
                        chat_opt("o2", "本を三冊買います。", "I'll buy three books.", "correct", "t2_pens", branch_label="Three books", feedback="Exact counter placement: [N] を [Number+Counter] [Verb]."),
                        chat_opt("o3", "本を二枚買います。", "Uses 枚 (flat objects) for books.", "wrong", feedback="Use 枚 for flat thin items (paper, shirts), and 冊 for books."),
                    ],
                ),
                "t2_books": chat_turn(
                    [chat_msg("ペンも買いますか。", "Will you buy pens too?")],
                    prompt="Yes — two pens (cylindrical counter 本):",
                    options=[
                        chat_opt("o1", "はい、ペンを二本買います。", "Yes, I'll buy two pens.", "correct", "end_a", branch_label="Counter 本", feedback="本 counts long cylindrical objects like pens!"),
                        chat_opt("o2", "はい、二本買います。", "Yes, I'll buy two.", "correct", "end_b", branch_label="Concise", feedback="Omitting the repeated noun ペン is very natural."),
                        chat_opt("o3", "はい、ペンを二冊買います。", "Uses 冊 for pens.", "wrong", feedback="Pens are cylindrical — use 本, not 冊."),
                    ],
                ),
                "t2_pens": chat_turn(
                    [chat_msg("シャツも買いますか。", "Will you buy shirts too?")],
                    prompt="Yes — three shirts (flat counter 枚):",
                    options=[
                        chat_opt("o1", "はい、シャツを三枚買います。", "Yes, I'll buy three shirts.", "correct", "end_a", branch_label="Counter 枚", feedback="枚 counts flat objects including paper, tickets, and shirts!"),
                        chat_opt("o2", "はい、三枚だけ買います。", "Yes, I'll buy only three.", "correct", "end_b", branch_label="With だけ", feedback="だけ cleanly means 'only' after a counter!"),
                        chat_opt("o3", "はい、シャツを三台買います。", "Uses 台 (machines/vehicles) for shirts.", "wrong", feedback="台 is for cars/computers — use 枚 for shirts."),
                    ],
                ),
                "end_a": chat_turn(
                    [chat_msg("ああ、たくさんですね！", "Oh, that's a lot!")],
                    is_end=True,
                    end_summary="You matched 冊 (books), 本 (pens), and 枚 (shirts) cleanly!",
                ),
                "end_b": chat_turn(
                    [chat_msg("いいですね。", "Nice.")],
                    is_end=True,
                    end_summary="Great classifier counter accuracy!",
                ),
            },
        ),
        _chat(
            "CHAT-N5-35-04",
            "How Often Do You Study?",
            "Anna checks how long and how often you study.",
            "Anna",
            "A",
            "Study buddy",
            {
                "t1": chat_turn(
                    [chat_msg("一週間に何回勉強しますか。", "How many times a week do you study?")],
                    prompt="Say three times a week (or five times a week):",
                    options=[
                        chat_opt("o1", "一週間に三回勉強します。", "I study three times a week.", "correct", "t2_dur", branch_label="Frequency", feedback="Exact pattern: [Period] に [N] 回."),
                        chat_opt("o2", "一週間に五回勉強します。", "I study five times a week.", "correct", "t2_lots", branch_label="Five times", feedback="Natural frequency expression with に."),
                        chat_opt("o3", "一週間で三回だけありません。", "Broken grammar.", "wrong", feedback="Use [Period] に [N] 回 + affirmative verb."),
                    ],
                ),
                "t2_dur": chat_turn(
                    [chat_msg("毎日どのくらい勉強しますか。", "How long do you study each day?")],
                    prompt="Answer two hours (remember: duration takes NO に!):",
                    options=[
                        chat_opt("o1", "二時間勉強します。", "I study for two hours.", "correct", "end_a", branch_label="No に", feedback="Duration (二時間) never takes に."),
                        chat_opt("o2", "少し勉強します。一時間だけです。", "I study a little. Only one hour.", "correct", "end_b", branch_label="With だけ", feedback="Combines 少し and だけ naturally."),
                        chat_opt("o3", "二時間に勉強します。", "Adds に after duration.", "wrong", feedback="Drop に after duration — 二時 is '2:00' (takes に), 二時間 is '2 hours' (no に)."),
                    ],
                ),
                "t2_lots": chat_turn(
                    [chat_msg("すごいですね。三年日本にいますか。", "Have you been in Japan three years? / Three years?")],
                    prompt="Say only one year:",
                    options=[
                        chat_opt("o1", "いいえ、一年だけです。", "No, only one year.", "correct", "end_a", branch_label="一年だけ", feedback="Clean duration + だけ ('only')."),
                        chat_opt("o2", "いいえ、一ヶ月だけです。", "No, only one month.", "correct", "end_b", branch_label="Months", feedback="Clean duration with だけ."),
                        chat_opt("o3", "はい、一年だけです。", "Contradicts three years.", "wrong", feedback="Use いいえ when correcting 'three years' to 'one year.'"),
                    ],
                ),
                "end_a": chat_turn(
                    [chat_msg("ああ、そうですか。いいですね！", "Oh, I see. Nice!")],
                    is_end=True,
                    end_summary="You kept frequency に and bare duration distinct!",
                ),
                "end_b": chat_turn(
                    [chat_msg("わかりました！", "Got it!")],
                    is_end=True,
                    end_summary="Crisp frequency & duration exchange!",
                ),
            },
        ),
        _chat(
            "CHAT-N5-35-05",
            "Checking Prices",
            "John is buying a laptop and a car model and asks about big numbers.",
            "John",
            "J",
            "Friend",
            {
                "t1": chat_turn(
                    [chat_msg("このパソコンはいくらですか。", "How much is this laptop?")],
                    prompt="Say it is 80,000 yen (八万円) or 50,000 yen (五万円):",
                    options=[
                        chat_opt("o1", "八万円です。", "It is 80,000 yen.", "correct", "t2_big", branch_label="80,000 yen", feedback="Remember Japanese groups large numbers by 万 (10,000): 8 × 10,000 = 八万."),
                        chat_opt("o2", "五万円です。", "It is 50,000 yen.", "correct", "t2_alt", branch_label="50,000 yen", feedback="5 × 10,000 = 五万円."),
                        chat_opt("o3", "八千円です。", "Says 8,000 yen instead of 80,000.", "wrong", feedback="千 is 1,000; 万 is 10,000!"),
                    ],
                ),
                "t2_big": chat_turn(
                    [chat_msg("何台買いますか。", "How many laptops will you buy?")],
                    prompt="Say only one (machine counter 台):",
                    options=[
                        chat_opt("o1", "一台だけ買います。", "I'll buy only one.", "correct", "end_a", branch_label="Counter 台", feedback="台 counts machines, electronics, and vehicles."),
                        chat_opt("o2", "一台買います。", "I'll buy one.", "correct", "end_b", branch_label="Simple", feedback="Clean counter placement."),
                        chat_opt("o3", "一本買います。", "Uses 本 for a laptop.", "wrong", feedback="Computers are machines — use 台, not 本."),
                    ],
                ),
                "t2_alt": chat_turn(
                    [chat_msg("そのバッグも三千円ですか。", "Is that bag 3,000 yen too?")],
                    prompt="Confirm yes, 3,000 yen (remember sound shift sanzen!):",
                    options=[
                        chat_opt("o1", "はい、三千円です。", "Yes, it's 3,000 yen.", "correct", "end_a", branch_label="3,000 yen", feedback="Note the voicing: 三千 = sanzen."),
                        chat_opt("o2", "いいえ、三千円ではありません。六千円です。", "No, not 3,000 yen. It's 6,000 yen.", "correct", "end_b", branch_label="Correct price", feedback="Clean denial and correction with 円."),
                        chat_opt("o3", "はい、三百円です。", "Says 300 yen.", "wrong", feedback="百 is 100; 千 is 1,000."),
                    ],
                ),
                "end_a": chat_turn(
                    [chat_msg("ありがとうございます！", "Thanks!")],
                    is_end=True,
                    end_summary="You handled 百・千・万 prices and machine counter 台!",
                ),
                "end_b": chat_turn(
                    [chat_msg("ああ、そうですか。ありがとうございます。", "Oh, I see. Thanks!")],
                    is_end=True,
                    end_summary="Batch 07 shopping, numbers & counters mastered!",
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
        pedagogical_focus="5 branching chats synthesizing Nodes 01-34: prices (百・千・万・円), native counters, classifier counters (人・枚・本・台・冊), and frequency.",
        grammar_summary={
            "rule_id": "GR-N5-35",
            "name": "Conversation Lab: Shopping, Quantities & Frequency",
            "syntax_pattern": "[N] は いくらですか / [N] を [Num+Counter] ください / [Period] に [N] 回",
            "explanation": "Zero new vocabulary or kanji. 5 branching chats strictly limited to Nodes 01-34.",
            "particle_mechanics": "Keeps bare duration (no に) distinct from frequency ([Period] に [N] 回) and checks counter selection.",
        },
        chats=chats,
    )


def build_lab_40() -> Dict[str, Any]:
    """N5-NODE-40: Weekend Recaps & Past Events (strictly Nodes 01-39)."""
    chats = [
        _chat(
            "CHAT-N5-40-01",
            "Yesterday's Movie",
            "Tanaka asks what you did yesterday evening.",
            "Tanaka",
            "T",
            "Friend",
            {
                "t1": chat_turn(
                    [chat_msg("昨日、何をしましたか。", "What did you do yesterday?")],
                    prompt="Say you watched a movie (or ate dinner with a friend):",
                    options=[
                        chat_opt("o1", "映画を見ました。", "I watched a movie.", "correct", "t2_movie", branch_label="Past ました", feedback="Converts 見ます → 見ました cleanly."),
                        chat_opt("o2", "友達と晩ごはんを食べました。", "I ate dinner with a friend.", "correct", "t2_food", branch_label="With friend", feedback="Pairs companion と with past verb 食べました."),
                        chat_opt("o3", "映画を見ます。", "Present tense for yesterday.", "wrong", feedback="昨日 requires past tense ました!"),
                    ],
                ),
                "t2_movie": chat_turn(
                    [chat_msg("いいですね！本も読みましたか。", "Nice! Did you read a book too?")],
                    prompt="No — you didn't read a book:",
                    options=[
                        chat_opt("o1", "いいえ、読みませんでした。", "No, I didn't read.", "correct", "end_a", branch_label="Past negative", feedback="Exact polite past negative 〜ませんでした."),
                        chat_opt("o2", "いいえ、何も読みませんでした。", "No, I didn't read anything.", "correct", "end_b", branch_label="何も + neg", feedback="何も pairs cleanly with past negative ませんでした!"),
                        chat_opt("o3", "いいえ、読みません。", "Present negative instead of past.", "wrong", feedback="For yesterday, use 読みませんでした."),
                    ],
                ),
                "t2_food": chat_turn(
                    [chat_msg("どこで食べましたか。", "Where did you eat?")],
                    prompt="Answer at a restaurant near the station:",
                    options=[
                        chat_opt("o1", "駅の近くのレストランで食べました。", "I ate at a restaurant near the station.", "correct", "end_a", branch_label="Location で", feedback="Action site で + past ました."),
                        chat_opt("o2", "家で食べました。", "I ate at home.", "correct", "end_b", branch_label="At home", feedback="Simple and natural."),
                        chat_opt("o3", "家に食べました。", "Uses に instead of で.", "wrong", feedback="Action sites take で, never に."),
                    ],
                ),
                "end_a": chat_turn(
                    [chat_msg("ああ、そうですか！いいですね。", "Oh, really! Nice.")],
                    is_end=True,
                    end_summary="You nailed 〜ました and 〜ませんでした cleanly!",
                ),
                "end_b": chat_turn(
                    [chat_msg("わかりました。ありがとうございます。", "Got it. Thanks!")],
                    is_end=True,
                    end_summary="Natural past-tense recap!",
                ),
            },
        ),
        _chat(
            "CHAT-N5-40-02",
            "Yesterday's Weather",
            "Lisa asks how the weather was on Sunday.",
            "Lisa",
            "L",
            "Friend",
            {
                "t1": chat_turn(
                    [chat_msg("日曜日の天気はどうでしたか。", "How was the weather on Sunday?")],
                    prompt="Say it was rainy (or NOT rainy):",
                    options=[
                        chat_opt("o1", "雨でした。", "It was rainy.", "correct", "t2_rain", branch_label="Past でした", feedback="Nouns become past tense with でした."),
                        chat_opt("o2", "雨ではありませんでした。", "It was not rainy.", "correct", "t2_clear", branch_label="Past negative", feedback="Exact polite past negative copula."),
                        chat_opt("o3", "雨です。", "Non-past for Sunday.", "wrong", feedback="Since Sunday is over, use でした."),
                    ],
                ),
                "t2_rain": chat_turn(
                    [chat_msg("ああ、そうですか。どこへ行きましたか。", "Oh, I see. Where did you go?")],
                    prompt="Say you didn't go anywhere:",
                    options=[
                        chat_opt("o1", "どこへも行きませんでした。", "I didn't go anywhere.", "correct", "end_a", branch_label="どこへも + neg", feedback="Full negative idiom どこへも〜ませんでした!"),
                        chat_opt("o2", "どこにも行きませんでした。", "I didn't go anywhere.", "correct", "end_b", branch_label="どこにも + neg", feedback="どこにも works just like どこへも with negatives."),
                        chat_opt("o3", "どこへ行きました。", "Missing も and negative.", "wrong", feedback="To say 'nowhere', use どこへも + 行きませんでした."),
                    ],
                ),
                "t2_clear": chat_turn(
                    [chat_msg("よかったですね！写真を撮りませんでしたか。", "Nice! Didn't you take photos?")],
                    prompt="Yes — you took photos at the park:",
                    options=[
                        chat_opt("o1", "はい、公園で写真を撮りました。", "Yes, I took photos at the park.", "correct", "end_a", branch_label="Take photos", feedback="Clean location で + 写真を撮りました."),
                        chat_opt("o2", "いいえ、撮りませんでした。", "No, I didn't take any.", "correct", "end_b", branch_label="Negative past", feedback="Clear polite denial."),
                        chat_opt("o3", "はい、写真を見ませんでした。", "Wrong verb.", "wrong", feedback="Use 撮りました (took) or 撮りませんでした."),
                    ],
                ),
                "end_a": chat_turn(
                    [chat_msg("ああ、そうですか。", "Oh, I see.")],
                    is_end=True,
                    end_summary="Great use of past copula でした and どこへも〜ませんでした!",
                ),
                "end_b": chat_turn(
                    [chat_msg("ありがとうございます！", "Thanks!")],
                    is_end=True,
                    end_summary="Smooth weather & weekend recap!",
                ),
            },
        ),
        _chat(
            "CHAT-N5-40-03",
            "Grocery Haul",
            "Ken asks what groceries you bought at the supermarket.",
            "Ken",
            "K",
            "Roommate",
            {
                "t1": chat_turn(
                    [chat_msg("スーパーで何を買いましたか。", "What did you buy at the supermarket?")],
                    prompt="Give a partial list using や (e.g., fruit, meat, fish):",
                    options=[
                        chat_opt("o1", "果物や肉などを買いました。", "I bought fruit, meat, and so on.", "correct", "t2_partial", branch_label="Partial や〜など", feedback="や〜など marks representative items (non-exhaustive list)!"),
                        chat_opt("o2", "魚と果物を買いました。", "I bought fish and fruit.", "correct", "t2_exact", branch_label="Exhaustive と", feedback="と lists ALL items bought completely."),
                        chat_opt("o3", "果物や肉を買います。", "Uses non-past.", "wrong", feedback="Since shopping is already done, use 買いました."),
                    ],
                ),
                "t2_partial": chat_turn(
                    [chat_msg("魚も買いましたか。", "Did you buy fish too?")],
                    prompt="No, you didn't buy fish — you only bought meat and fruit:",
                    options=[
                        chat_opt("o1", "いいえ、魚は買いませんでした。", "No, I didn't buy fish.", "correct", "end_a", branch_label="Contrast は", feedback="は highlights fish in the negative past reply."),
                        chat_opt("o2", "いいえ、肉と果物だけ買いました。", "No, I bought only meat and fruit.", "correct", "end_b", branch_label="With だけ", feedback="Combines exhaustive と and だけ cleanly."),
                        chat_opt("o3", "はい、買いませんでした。", "はい contradicts denial.", "wrong", feedback="Use いいえ when answering 'no, I didn't.'"),
                    ],
                ),
                "t2_exact": chat_turn(
                    [chat_msg("音楽も聞きましたか。", "Did you listen to music too?")],
                    prompt="Yes — you listened to music at home:",
                    options=[
                        chat_opt("o1", "はい、家で音楽を聞きました。", "Yes, I listened to music at home.", "correct", "end_a", branch_label="Past 聞きました", feedback="Clean location で + を聞きました."),
                        chat_opt("o2", "はい、聞きました。", "Yes, I did.", "correct", "end_b", branch_label="Concise", feedback="Short and natural."),
                        chat_opt("o3", "はい、音楽を見ました。", "Uses 見ました (saw) for music.", "wrong", feedback="Use 聞きました for music."),
                    ],
                ),
                "end_a": chat_turn(
                    [chat_msg("ありがとうございます！", "Thanks!")],
                    is_end=True,
                    end_summary="You contrasted partial や〜など vs exhaustive と cleanly!",
                ),
                "end_b": chat_turn(
                    [chat_msg("いいですね！", "Nice!")],
                    is_end=True,
                    end_summary="Natural shopping recap!",
                ),
            },
        ),
        _chat(
            "CHAT-N5-40-04",
            "Was It Work Yesterday?",
            "Emma checks if you worked yesterday.",
            "Emma",
            "E",
            "Friend",
            {
                "t1": chat_turn(
                    [chat_msg("昨日は仕事でしたか。", "Was yesterday work?"),],
                    prompt="No — yesterday wasn't work; it was a day off:",
                    options=[
                        chat_opt("o1", "いいえ、仕事ではありませんでした。休みでした。", "No, it wasn't work. It was a day off.", "correct", "t2_off", branch_label="Full copula", feedback="Great contrast of ではありませんでした and でした."),
                        chat_opt("o2", "いいえ、じゃありませんでした。休みでした。", "No, it wasn't. It was a day off.", "correct", "t2_casual", branch_label="Conversational", feedback="Casual-polite past negative copula."),
                        chat_opt("o3", "いいえ、仕事ではありません。", "Uses present negative.", "wrong", feedback="For yesterday, use ではありませんでした / じゃありませんでした."),
                    ],
                ),
                "t2_off": chat_turn(
                    [chat_msg("何時に起きましたか。", "What time did you wake up?")],
                    prompt="Say you woke up at 9:00:",
                    options=[
                        chat_opt("o1", "九時に起きました。", "I woke up at 9:00.", "correct", "end_a", branch_label="Past + time に", feedback="Specific clock time に + 起きました."),
                        chat_opt("o2", "九時半に起きました。", "I woke up at 9:30.", "correct", "end_b", branch_label="Half past", feedback="Natural past routine reply."),
                        chat_opt("o3", "九時に起きます。", "Uses non-past.", "wrong", feedback="Use past tense 起きました for yesterday."),
                    ],
                ),
                "t2_casual": chat_turn(
                    [chat_msg("映画や音楽は？", "What about movies or music?")],
                    prompt="Say you listened to music and read books:",
                    options=[
                        chat_opt("o1", "音楽を聞きました。本も読みました。", "I listened to music. I read books too.", "correct", "end_a", branch_label="Two activities", feedback="Clean past verbs with additive も."),
                        chat_opt("o2", "映画は見ませんでした。音楽を聞きました。", "I didn't watch a movie. I listened to music.", "correct", "end_b", branch_label="Contrast", feedback="Uses は + ませんでした nicely."),
                        chat_opt("o3", "音楽を聞きません。", "Non-past negative.", "wrong", feedback="Keep the recap in past tense."),
                    ],
                ),
                "end_a": chat_turn(
                    [chat_msg("ああ、いいですね！", "Oh, sounds great!")],
                    is_end=True,
                    end_summary="You nailed past copula でした / ではありませんでした!",
                ),
                "end_b": chat_turn(
                    [chat_msg("ありがとうございます！", "Thanks!")],
                    is_end=True,
                    end_summary="Relaxing day-off chat!",
                ),
            },
        ),
        _chat(
            "CHAT-N5-40-05",
            "Weekend Recap",
            "John asks what you did over the weekend.",
            "John",
            "J",
            "Friend",
            {
                "t1": chat_turn(
                    [chat_msg("土曜日に何をしましたか。", "What did you do on Saturday?")],
                    prompt="Say you went to Tokyo (or stayed home and studied):",
                    options=[
                        chat_opt("o1", "友達と東京へ行きました。", "I went to Tokyo with a friend.", "correct", "t2_tokyo", branch_label="Trip", feedback="Pairs companion と, へ, and past 行きました."),
                        chat_opt("o2", "家で勉強しました。", "I studied at home.", "correct", "t2_study", branch_label="Study", feedback="Action site で + past 勉強しました."),
                        chat_opt("o3", "東京へ行きません。", "Non-past negative.", "wrong", feedback="Tell what you DID in past tense 〜ました."),
                    ],
                ),
                "t2_tokyo": chat_turn(
                    [chat_msg("いいですね！何を食べましたか。", "Nice! What did you eat?")],
                    prompt="Say you ate sushi/fish, fruit, etc. using や:",
                    options=[
                        chat_opt("o1", "魚や果物などを食べました。", "I ate fish, fruit, and so on.", "correct", "end_a", branch_label="With や〜など", feedback="Non-exhaustive past list."),
                        chat_opt("o2", "レストランで肉を食べました。", "I ate meat at a restaurant.", "correct", "end_b", branch_label="Specific meal", feedback="Clean location で + object を."),
                        chat_opt("o3", "魚や果物を食べます。", "Non-past tense.", "wrong", feedback="Use 食べました for last Saturday."),
                    ],
                ),
                "t2_study": chat_turn(
                    [chat_msg("日曜日は勉強しましたか。", "Did you study on Sunday?")],
                    prompt="No — you didn't study on Sunday:",
                    options=[
                        chat_opt("o1", "いいえ、しませんでした。", "No, I didn't.", "correct", "end_a", branch_label="Short negative", feedback="Clean past negative of します."),
                        chat_opt("o2", "いいえ、日曜日は勉強しませんでした。", "No, I didn't study on Sunday.", "correct", "end_b", branch_label="Full sentence", feedback="Uses は for contrast + ませんでした."),
                        chat_opt("o3", "いいえ、勉強します。", "Contradicts いいえ.", "wrong", feedback="Use past negative 勉強しませんでした."),
                    ],
                ),
                "end_a": chat_turn(
                    [chat_msg("ああ、いいですね！ありがとうございます。", "Oh, nice! Thanks!")],
                    is_end=True,
                    end_summary="You handled the full Batch 08 past-tense toolkit!",
                ),
                "end_b": chat_turn(
                    [chat_msg("わかりました。", "Got it.")],
                    is_end=True,
                    end_summary="Solid weekend recap!",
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
        pedagogical_focus="5 branching chats synthesizing Nodes 01-39: 〜ました, 〜ませんでした, 〜でした/ではありませんでした, and lists with と vs や〜など.",
        grammar_summary={
            "rule_id": "GR-N5-40",
            "name": "Conversation Lab: Weekend Recaps & Past Events",
            "syntax_pattern": "[V-ました / ませんでした] / [N] でした・ではありませんでした / [A] や [B] など",
            "explanation": "Zero new vocabulary or kanji. 5 branching chats strictly limited to Nodes 01-39.",
            "particle_mechanics": "Pairs 何も/どこへも with past negatives and contrasts exhaustive と with partial や〜など.",
        },
        chats=chats,
    )


def build_lab_45() -> Dict[str, Any]:
    """N5-NODE-45: Reviews, Weather & Prices (strictly Nodes 01-44)."""
    chats = [
        _chat(
            "CHAT-N5-45-01",
            "Restaurant Review",
            "Maria asks how the new restaurant was last night.",
            "Maria",
            "M",
            "Friend",
            {
                "t1": chat_turn(
                    [chat_msg("新しいレストランはどうでしたか。", "How was the new restaurant?")],
                    prompt="Say it was delicious and cheap (or not very expensive):",
                    options=[
                        chat_opt("o1", "美味しかったです。安かったです。", "It was delicious. It was cheap.", "correct", "t2_good", branch_label="Past かった", feedback="Drops い and adds かったです for past い-adjectives!"),
                        chat_opt("o2", "あまり高くなかったです。", "It wasn't very expensive.", "correct", "t2_neg", branch_label="あまり + neg", feedback="あまり pairs cleanly with past negative 〜くなかったです."),
                        chat_opt("o3", "美味しいでした。", "Invalid い-adj past form.", "wrong", feedback="Never say 美味しいでした — conjugate to 美味しかったです!"),
                    ],
                ),
                "t2_good": chat_turn(
                    [chat_msg("よかったですね！店は広かったですか。", "Nice! Was the shop spacious?")],
                    prompt="No — it wasn't spacious, it was small:",
                    options=[
                        chat_opt("o1", "いいえ、広くなかったです。小さかったです。", "No, it wasn't spacious. It was small.", "correct", "end_a", branch_label="Full contrast", feedback="Both past-negative and past-affirmative い-adj forms accurate."),
                        chat_opt("o2", "いいえ、あまり広くなかったです。", "No, it wasn't very spacious.", "correct", "end_b", branch_label="Soft negative", feedback="Natural polite softening using あまり."),
                        chat_opt("o3", "いいえ、広くないでした。", "Invalid form.", "wrong", feedback="Use 広くなかったです (drop い → くなかったです)."),
                    ],
                ),
                "t2_neg": chat_turn(
                    [chat_msg("肉は美味しかったですか。", "Was the meat delicious?")],
                    prompt="Yes — it was very good (use irregular いい → よかったです!):",
                    options=[
                        chat_opt("o1", "はい、とてもよかったです。", "Yes, it was very good.", "correct", "end_a", branch_label="Irregular よかった", feedback="いい always conjugates from the よ- stem: よかったです!"),
                        chat_opt("o2", "はい、美味しかったです。", "Yes, it was delicious.", "correct", "end_b", branch_label="Direct", feedback="Clean past い-adjective."),
                        chat_opt("o3", "はい、いかったです。", "Wrong conjugation of いい.", "wrong", feedback="いい is irregular — always say よかったです, never いかったです."),
                    ],
                ),
                "end_a": chat_turn(
                    [chat_msg("ああ、いいですね！私も行きます。", "Oh, nice! I'll go too.")],
                    is_end=True,
                    end_summary="You nailed all 4 forms of い-adjectives + irregular いい!",
                ),
                "end_b": chat_turn(
                    [chat_msg("ありがとうございます！", "Thanks!")],
                    is_end=True,
                    end_summary="Natural restaurant review!",
                ),
            },
        ),
        _chat(
            "CHAT-N5-45-02",
            "Weather Small Talk",
            "Ken asks about today's weather and yesterday's weather.",
            "Ken",
            "K",
            "Friend",
            {
                "t1": chat_turn(
                    [chat_msg("今日は暑いですか。", "Is it hot today?")],
                    prompt="No — today isn't hot; it's cold:",
                    options=[
                        chat_opt("o1", "いいえ、暑くないです。寒いです。", "No, it's not hot. It's cold.", "correct", "t2_cold", branch_label="Negative + adj", feedback="Clean 〜くないです negation."),
                        chat_opt("o2", "いいえ、あまり暑くないです。", "No, it's not very hot.", "correct", "t2_yest", branch_label="With あまり", feedback="Natural pairing of あまり + negative."),
                        chat_opt("o3", "いいえ、暑かったではない。", "Wrong form.", "wrong", feedback="Present negative of 暑い is 暑くないです."),
                    ],
                ),
                "t2_cold": chat_turn(
                    [chat_msg("昨日の天気はよかったですか。", "Was yesterday's weather good?")],
                    prompt="No — yesterday's weather wasn't good (irregular よくなかったです!):",
                    options=[
                        chat_opt("o1", "いいえ、よくなかったです。", "No, it wasn't good.", "correct", "end_a", branch_label="Irregular よくなかった", feedback="Past negative of いい is always よくなかったです!"),
                        chat_opt("o2", "いいえ、悪かったです。", "No, it was bad.", "correct", "end_b", branch_label="Use 悪かった", feedback="Natural opposite adjective in past tense."),
                        chat_opt("o3", "いいえ、いくなかったです。", "Wrong stem for いい.", "wrong", feedback="Never use い- — always say よくなかったです."),
                    ],
                ),
                "t2_yest": chat_turn(
                    [chat_msg("昨日は寒かったですか。", "Was it cold yesterday?")],
                    prompt="Yes, it was very cold:",
                    options=[
                        chat_opt("o1", "はい、とても寒かったです。", "Yes, it was very cold.", "correct", "end_a", branch_label="Degree とても", feedback="とても amplifies affirmative adjectives."),
                        chat_opt("o2", "はい、寒かったです。", "Yes, it was cold.", "correct", "end_b", branch_label="Direct", feedback="Clean past い-adjective."),
                        chat_opt("o3", "はい、あまり寒かったです。", "あまり needs negative.", "wrong", feedback="Use とても (not あまり) with affirmative adjectives."),
                    ],
                ),
                "end_a": chat_turn(
                    [chat_msg("ああ、そうですか！", "Oh, I see!")],
                    is_end=True,
                    end_summary="Irregular いい (よくない / よかった / よくなかった) mastered!",
                ),
                "end_b": chat_turn(
                    [chat_msg("ありがとうございます！", "Thanks!")],
                    is_end=True,
                    end_summary="Smooth weather chat!",
                ),
            },
        ),
        _chat(
            "CHAT-N5-45-03",
            "Comparing Hotels",
            "Lisa asks about the hotel near the station vs the old hotel.",
            "Lisa",
            "L",
            "Travel buddy",
            {
                "t1": chat_turn(
                    [chat_msg("駅の近くのホテルはどうですか。", "How is the hotel near the station?")],
                    prompt="Describe it as new and close (or old and far):",
                    options=[
                        chat_opt("o1", "新しいホテルです。近いです。", "It's a new hotel. It's close.", "correct", "t2_new", branch_label="Prenominal adj", feedback="い-adjectives modify nouns directly (no の!)."),
                        chat_opt("o2", "古いですが、安いです。", "It's old, but cheap.", "correct", "t2_old", branch_label="Old & cheap", feedback="Natural direct description."),
                        chat_opt("o3", "新しいのホテルです。", "Adds の after い-adj.", "wrong", feedback="Drop の! い-adjectives attach directly before nouns: 新しいホテル."),
                    ],
                ),
                "t2_new": chat_turn(
                    [chat_msg("部屋は広いですか。", "Is the room spacious?")],
                    prompt="Yes, it's spacious and very good:",
                    options=[
                        chat_opt("o1", "はい、広いです。とてもいいです。", "Yes, it's spacious. Very good.", "correct", "end_a", branch_label="Affirmative", feedback="Clean pairing of い-adjectives."),
                        chat_opt("o2", "いいえ、狭いですが、新しいです。", "No, it's small, but it's new.", "correct", "end_b", branch_label="Honest review", feedback="Natural contrast."),
                        chat_opt("o3", "はい、広くないです。", "Contradicts はい.", "wrong", feedback="Match はい with affirmative 広いです."),
                    ],
                ),
                "t2_old": chat_turn(
                    [chat_msg("駅は遠かったですか。", "Was the station far?")],
                    prompt="No — it wasn't far; it was close:",
                    options=[
                        chat_opt("o1", "いいえ、遠くなかったです。近かったです。", "No, it wasn't far. It was close.", "correct", "end_a", branch_label="Full contrast", feedback="Clean past-negative + past pair."),
                        chat_opt("o2", "いいえ、近かったです。", "No, it was close.", "correct", "end_b", branch_label="Concise", feedback="Short, accurate past adjective."),
                        chat_opt("o3", "いいえ、遠くないでした。", "Invalid form.", "wrong", feedback="Use 遠くなかったです."),
                    ],
                ),
                "end_a": chat_turn(
                    [chat_msg("ああ、いいですね！", "Oh, nice!")],
                    is_end=True,
                    end_summary="You used prenominal い-adjectives cleanly without の!",
                ),
                "end_b": chat_turn(
                    [chat_msg("ありがとうございます！", "Thanks!")],
                    is_end=True,
                    end_summary="Clear hotel comparison!",
                ),
            },
        ),
        _chat(
            "CHAT-N5-45-04",
            "How Was the Class?",
            "Tom asks if today's Japanese test/study was difficult.",
            "Tom",
            "T",
            "Classmate",
            {
                "t1": chat_turn(
                    [chat_msg("今日のテストは難しかったですか。", "Was today's test difficult?")],
                    prompt="Say it wasn't very difficult — or it was very difficult:",
                    options=[
                        chat_opt("o1", "いいえ、あまり難しくなかったです。", "No, it wasn't very difficult.", "correct", "t2_easy", branch_label="Not very hard", feedback="Exact あまり + past negative 〜くなかったです."),
                        chat_opt("o2", "はい、とても難しかったです。", "Yes, it was very difficult.", "correct", "t2_hard", branch_label="Very hard", feedback="Clean affirmative とても + 〜かったです."),
                        chat_opt("o3", "いいえ、あまり難しかったです。", "あまり with affirmative.", "wrong", feedback="あまり always requires a negative ending."),
                    ],
                ),
                "t2_easy": chat_turn(
                    [chat_msg("よかったですね！長かったですか。", "Nice! Was it long?")],
                    prompt="Say no, it wasn't long — it was short:",
                    options=[
                        chat_opt("o1", "いいえ、長くなかったです。短かったです。", "No, it wasn't long. It was short.", "correct", "end_a", branch_label="Contrast", feedback="Great pair of 長い → 長くなかった and 短い → 短かった!"),
                        chat_opt("o2", "いいえ、短かったです。", "No, it was short.", "correct", "end_b", branch_label="Concise", feedback="Short, accurate past adjective."),
                        chat_opt("o3", "はい、短かったです。", "はい contradicts 'long?'.", "wrong", feedback="Begin with いいえ since it wasn't long."),
                    ],
                ),
                "t2_hard": chat_turn(
                    [chat_msg("テストは楽しかったですか。", "Was the test fun?")],
                    prompt="Say no, it wasn't fun:",
                    options=[
                        chat_opt("o1", "いいえ、楽しくなかったです。", "No, it wasn't fun.", "correct", "end_a", branch_label="Past negative", feedback="Exact conjugation of 楽しい."),
                        chat_opt("o2", "いいえ、あまり楽しくなかったです。", "No, it wasn't very fun.", "correct", "end_b", branch_label="Softened", feedback="Natural polite tone with あまり."),
                        chat_opt("o3", "いいえ、楽しくないです。", "Non-past tense.", "wrong", feedback="Keep past tense: 楽しくなかったです."),
                    ],
                ),
                "end_a": chat_turn(
                    [chat_msg("ああ、そうですか！", "Oh, I see!")],
                    is_end=True,
                    end_summary="You switched cleanly across all 4 い-adjective tenses!",
                ),
                "end_b": chat_turn(
                    [chat_msg("ありがとうございます！", "Thanks!")],
                    is_end=True,
                    end_summary="Great school review chat!",
                ),
            },
        ),
        _chat(
            "CHAT-N5-45-05",
            "Busy Week?",
            "Emma checks in asking if you were busy this week.",
            "Emma",
            "E",
            "Friend",
            {
                "t1": chat_turn(
                    [chat_msg("今週は忙しかったですか。", "Were you busy this week?")],
                    prompt="Reply honestly (yes, very busy OR no, not very busy):",
                    options=[
                        chat_opt("o1", "はい、とても忙しかったです。", "Yes, I was very busy.", "correct", "t2_busy", branch_label="Very busy", feedback="Clear past affirmative い-adjective."),
                        chat_opt("o2", "いいえ、あまり忙しくなかったです。", "No, I wasn't very busy.", "correct", "t2_free", branch_label="Not busy", feedback="Natural あまり + negative."),
                        chat_opt("o3", "はい、忙しいです。", "Non-past tense.", "wrong", feedback="Match the past question with 忙しかったです."),
                    ],
                ),
                "t2_busy": chat_turn(
                    [chat_msg("そうですか。明日は忙しいですか。", "I see. Are you busy tomorrow?")],
                    prompt="No — tomorrow isn't busy:",
                    options=[
                        chat_opt("o1", "いいえ、明日は忙しくないです。", "No, tomorrow isn't busy.", "correct", "end_a", branch_label="Present neg", feedback="Correct shift back to non-past 〜くないです for tomorrow!"),
                        chat_opt("o2", "いいえ、明日は休みです。", "No, tomorrow is a day off.", "correct", "end_b", branch_label="Day off", feedback="Natural alternative reply."),
                        chat_opt("o3", "いいえ、明日は忙しくなかったです。", "Past tense for tomorrow.", "wrong", feedback="For tomorrow, use non-past 忙しくないです."),
                    ],
                ),
                "t2_free": chat_turn(
                    [chat_msg("映画を見ますか。楽しいですか。", "Will you watch a movie? Is it fun?")],
                    prompt="Yes — it's very fun:",
                    options=[
                        chat_opt("o1", "はい、とても楽しいです。", "Yes, it's very fun.", "correct", "end_a", branch_label="Affirmative", feedback="Clean とても + い-adjective."),
                        chat_opt("o2", "はい、いい映画です。", "Yes, it's a good movie.", "correct", "end_b", branch_label="Noun mod", feedback="Direct prenominal いい + noun."),
                        chat_opt("o3", "はい、よく映画です。", "Wrong form of いい before noun.", "wrong", feedback="Before a noun, always use いい (いい映画)."),
                    ],
                ),
                "end_a": chat_turn(
                    [chat_msg("ああ、いいですね！", "Oh, nice!")],
                    is_end=True,
                    end_summary="Ready for Gateway Exam 03 — Batch 07–09 mastered!",
                ),
                "end_b": chat_turn(
                    [chat_msg("ありがとうございます！", "Thanks!")],
                    is_end=True,
                    end_summary="Full 4-cell い-adjective matrix locked in!",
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
        pedagogical_focus="5 branching chats synthesizing Nodes 01-44: full 4-cell い-adjective matrix, irregular いい, あまり+neg, and noun modification.",
        grammar_summary={
            "rule_id": "GR-N5-45",
            "name": "Conversation Lab: Reviews, Weather & Prices",
            "syntax_pattern": "[〜い] です / [〜くない] です / [〜かった] です / [〜くなかった] です",
            "explanation": "Zero new vocabulary or kanji. 5 branching chats strictly limited to Nodes 01-44.",
            "particle_mechanics": "Tests irregular いい → よくない/よかった/よくなかった and mandatory あまり + negative pairing.",
        },
        chats=chats,
    )


def build_lab_50() -> Dict[str, Any]:
    """N5-NODE-50: Hobbies, Wishes & City Life (strictly Nodes 01-49)."""
    chats = [
        _chat(
            "CHAT-N5-50-01",
            "Describing Your Town",
            "Yuki asks what your hometown is like.",
            "Yuki",
            "Y",
            "Friend",
            {
                "t1": chat_turn(
                    [chat_msg("町はどんな所ですか。", "What kind of place is your town?")],
                    prompt="Describe it as a quiet and convenient town (な-adjectives!):",
                    options=[
                        chat_opt("o1", "静かで便利な町です。", "It's a quiet and convenient town.", "correct", "t2_quiet", branch_label="な before noun", feedback="な-adjectives always need な before a noun: 便利な町!"),
                        chat_opt("o2", "静かな町です。", "It's a quiet town.", "correct", "t2_simple", branch_label="Quiet town", feedback="Exact な-adjective noun modifier."),
                        chat_opt("o3", "静か町です。", "Missing な.", "wrong", feedback="Always insert な between a な-adjective and a noun."),
                    ],
                ),
                "t2_quiet": chat_turn(
                    [chat_msg("きれいですね。有名ですか。", "It's pretty. Is it famous?")],
                    prompt="Answer carefully — remember きれい and 有名 are な-adjectives!",
                    options=[
                        chat_opt("o1", "いいえ、あまり有名ではありません。", "No, it's not very famous.", "correct", "end_a", branch_label="な-adj neg", feedback="Exact negative for な-adjective 有名 (NOT 有名くない!)."),
                        chat_opt("o2", "はい、とても有名です。", "Yes, it is very famous.", "correct", "end_b", branch_label="Affirmative", feedback="Clean とても + な-adjective + です."),
                        chat_opt("o3", "いいえ、有名くないです。", "Treats 有名 as an い-adjective.", "wrong", feedback="有名 ends in い but is a な-adjective — say 有名ではありません."),
                    ],
                ),
                "t2_simple": chat_turn(
                    [chat_msg("賑やかですか。", "Is it lively?")],
                    prompt="No — it's not lively, it's quiet:",
                    options=[
                        chat_opt("o1", "いいえ、賑やかではありません。静かです。", "No, it's not lively. It's quiet.", "correct", "end_a", branch_label="な-adj contrast", feedback="Clean な-adjective negation."),
                        chat_opt("o2", "いいえ、静かな所です。", "No, it's a quiet place.", "correct", "end_b", branch_label="Noun mod", feedback="Uses 静かな所 cleanly."),
                        chat_opt("o3", "いいえ、賑やくないです。", "Invalid な-adj negation.", "wrong", feedback="Use 賑やかではありません / じゃありません."),
                    ],
                ),
                "end_a": chat_turn(
                    [chat_msg("ああ、そうですか。いいですね！", "Oh, I see. Nice!")],
                    is_end=True,
                    end_summary="You kept きれい・有名・静か cleanly as な-adjectives!",
                ),
                "end_b": chat_turn(
                    [chat_msg("ありがとうございます！", "Thanks!")],
                    is_end=True,
                    end_summary="Great town description!",
                ),
            },
        ),
        _chat(
            "CHAT-N5-50-02",
            "Favorite Food & Sports",
            "Ken asks what kind of food and sports you like.",
            "Ken",
            "K",
            "Friend",
            {
                "t1": chat_turn(
                    [chat_msg("どんな料理が好きですか。", "What kind of food/cuisine do you like?")],
                    prompt="Say you like Japanese food (use が, never を!):",
                    options=[
                        chat_opt("o1", "日本料理が好きです。", "I like Japanese food.", "correct", "t2_jp", branch_label="が + 好き", feedback="好き always marks the liked thing with が."),
                        chat_opt("o2", "魚料理が大好きです。", "I love fish dishes.", "correct", "t2_fish", branch_label="大好き", feedback="大好き expresses strong liking cleanly with が."),
                        chat_opt("o3", "日本料理を好きです。", "Uses を instead of が.", "wrong", feedback="好き・嫌い take が, NEVER を."),
                    ],
                ),
                "t2_jp": chat_turn(
                    [chat_msg("肉も好きですか。", "Do you like meat too?")],
                    prompt="Politely say you don't like meat much (or hate it):",
                    options=[
                        chat_opt("o1", "いいえ、あまり好きではありません。", "No, I don't like it very much.", "correct", "end_a", branch_label="Soft negative", feedback="Polite way to express dislike in Japanese."),
                        chat_opt("o2", "いいえ、肉は嫌いです。", "No, I dislike meat.", "correct", "end_b", branch_label="Direct 嫌い", feedback="Clear use of 嫌い."),
                        chat_opt("o3", "いいえ、肉を嫌いです。", "Uses を instead of が/は.", "wrong", feedback="Use が or contrastive は, never を."),
                    ],
                ),
                "t2_fish": chat_turn(
                    [chat_msg("スポーツは好きですか。", "Do you like sports?")],
                    prompt="Yes — you like soccer or tennis:",
                    options=[
                        chat_opt("o1", "はい、サッカーが好きです。", "Yes, I like soccer.", "correct", "end_a", branch_label="Soccer", feedback="Clean が好き pattern."),
                        chat_opt("o2", "はい、テニスが大好きです。", "Yes, I love tennis.", "correct", "end_b", branch_label="Tennis", feedback="Natural enthusiastic reply."),
                        chat_opt("o3", "はい、サッカーを大好きです。", "Uses を instead of が.", "wrong", feedback="Always pair 好き/大好き with が."),
                    ],
                ),
                "end_a": chat_turn(
                    [chat_msg("ああ、そうですか！", "Oh, I see!")],
                    is_end=True,
                    end_summary="You nailed が with 好き・嫌い・大好き!",
                ),
                "end_b": chat_turn(
                    [chat_msg("いいですね！", "Nice!")],
                    is_end=True,
                    end_summary="Natural preferences chat!",
                ),
            },
        ),
        _chat(
            "CHAT-N5-50-03",
            "Travel Wishes",
            "Lisa asks where you want to go and what you want to do.",
            "Lisa",
            "L",
            "Friend",
            {
                "t1": chat_turn(
                    [chat_msg("どこへ旅行に行きたいですか。", "Where do you want to travel?")],
                    prompt="Say you want to go to Kyoto (or Japan) using 〜たいです:",
                    options=[
                        chat_opt("o1", "京都へ行きたいです。", "I want to go to Kyoto.", "correct", "t2_kyoto", branch_label="〜たいです", feedback="V-stem + たいです expresses personal desire cleanly."),
                        chat_opt("o2", "日本へ行きたいです。", "I want to go to Japan.", "correct", "t2_jp", branch_label="Japan", feedback="Natural travel wish."),
                        chat_opt("o3", "京都へ行くたいです。", "Uses dictionary form before たい.", "wrong", feedback="Drop ます from 行きます → 行き + たいです!"),
                    ],
                ),
                "t2_kyoto": chat_turn(
                    [chat_msg("京都で何をしたいですか。", "What do you want to do in Kyoto?")],
                    prompt="Say you want to eat delicious food or see temples:",
                    options=[
                        chat_opt("o1", "美味しい食べ物を食べたいです。", "I want to eat delicious food.", "correct", "end_a", branch_label="Eat + want", feedback="Clean combo of い-adj noun mod + 〜たいです."),
                        chat_opt("o2", "お寺を見たいです。", "I want to see temples.", "correct", "end_b", branch_label="Temples", feedback="Natural sightseeing goal."),
                        chat_opt("o3", "美味しい食べ物を見たいです。", "Wrong verb (see food).", "wrong", feedback="Use 食べたいです for food."),
                    ],
                ),
                "t2_jp": chat_turn(
                    [chat_msg("日本で何が欲しいですか。", "What do you want in Japan?")],
                    prompt="Say you want a new camera (using が欲しいです):",
                    options=[
                        chat_opt("o1", "新しいカメラが欲しいです。", "I want a new camera.", "correct", "end_a", branch_label="が欲しいです", feedback="欲しい takes が for the desired object!"),
                        chat_opt("o2", "日本の本が欲しいです。", "I want Japanese books.", "correct", "end_b", branch_label="Books", feedback="Clean が欲しいです."),
                        chat_opt("o3", "新しいカメラを欲しいです。", "Uses を instead of が.", "wrong", feedback="Use が before 欲しいです, never を."),
                    ],
                ),
                "end_a": chat_turn(
                    [chat_msg("ああ、いいですね！私も行きたいです。", "Oh, nice! I want to go too.")],
                    is_end=True,
                    end_summary="You nailed 〜たいです and が欲しいです!",
                ),
                "end_b": chat_turn(
                    [chat_msg("ありがとうございます！", "Thanks!")],
                    is_end=True,
                    end_summary="Great travel dream chat!",
                ),
            },
        ),
        _chat(
            "CHAT-N5-50-04",
            "Kanji & Japanese Ability",
            "Tom asks how well you understand Japanese and kanji.",
            "Tom",
            "T",
            "Study partner",
            {
                "t1": chat_turn(
                    [chat_msg("漢字が分かりますか。", "Do you understand kanji?")],
                    prompt="Reply modestly that you understand a little (or not much):",
                    options=[
                        chat_opt("o1", "少し分かります。", "I understand a little.", "correct", "t2_little", branch_label="少し", feedback="Modest and natural reply using 分かります."),
                        chat_opt("o2", "あまり分かりません。", "I don't understand very much.", "correct", "t2_notmuch", branch_label="あまり + neg", feedback="Exact pairing of あまり + 分かりません."),
                        chat_opt("o3", "漢字を分かります。", "Uses を instead of が.", "wrong", feedback="分かる always takes が (never を)!"),
                    ],
                ),
                "t2_little": chat_turn(
                    [chat_msg("歌も上手ですか。", "Are you good at singing too?")],
                    prompt="Say modestly no, you're not good at it:",
                    options=[
                        chat_opt("o1", "いいえ、下手です。", "No, I'm bad at it.", "correct", "end_a", branch_label="Direct 下手", feedback="Clear opposite of 上手."),
                        chat_opt("o2", "いいえ、あまり上手ではありません。", "No, I'm not very good at it.", "correct", "end_b", branch_label="Soft polite", feedback="Very natural Japanese modesty!"),
                        chat_opt("o3", "いいえ、上手くないです。", "Treats 上手 as い-adj.", "wrong", feedback="上手 is a な-adjective — say 上手ではありません."),
                    ],
                ),
                "t2_notmuch": chat_turn(
                    [chat_msg("英語は上手ですね。", "You're good at English, aren't you."),],
                    prompt="Thank Tom or talk about Japanese:",
                    options=[
                        chat_opt("o1", "ありがとうございます。日本語も勉強したいです。", "Thank you. I want to study Japanese too.", "correct", "end_a", branch_label="Wish 〜たい", feedback="Nice combo of gratitude + 〜たいです."),
                        chat_opt("o2", "はい、分かります。でも漢字が難しいです。", "Yes, I understand. Kanji is hard though.", "correct", "end_b", branch_label="Honest", feedback="Natural contrast."),
                        chat_opt("o3", "はい、英語を上手です。", "Uses を with 上手.", "wrong", feedback="Competence words (上手/下手/分かる) take が, not を."),
                    ],
                ),
                "end_a": chat_turn(
                    [chat_msg("ああ、そうですか！いいですね。", "Oh, I see! Nice.")],
                    is_end=True,
                    end_summary="You kept が with 分かる・上手・下手!",
                ),
                "end_b": chat_turn(
                    [chat_msg("ありがとうございます！", "Thanks!")],
                    is_end=True,
                    end_summary="Natural, modest skill conversation!",
                ),
            },
        ),
        _chat(
            "CHAT-N5-50-05",
            "Shopping Wishes",
            "Emma asks what you want to buy this weekend.",
            "Emma",
            "E",
            "Friend",
            {
                "t1": chat_turn(
                    [chat_msg("週末、買い物をしたいですか。", "Do you want to go shopping this weekend?")],
                    prompt="Yes — say what you want to buy (or say you don't want to buy anything):",
                    options=[
                        chat_opt("o1", "はい、新しい本を買いたいです。", "Yes, I want to buy a new book.", "correct", "t2_buy", branch_label="Buy book", feedback="Clean combo of い-adj + 〜たいです."),
                        chat_opt("o2", "いいえ、何も買いたくないです。", "No, I don't want to buy anything.", "correct", "t2_no", branch_label="〜たくないです", feedback="〜たい conjugates like an い-adjective: 〜たくないです!"),
                        chat_opt("o3", "はい、買い物したいではありません。", "Broken negation.", "wrong", feedback="Use 〜たいです (affirmative) or 〜たくないです (negative)."),
                    ],
                ),
                "t2_buy": chat_turn(
                    [chat_msg("どんな飲み物が欲しいですか。", "What kind of drink do you want?")],
                    prompt="Answer coffee or juice with が欲しいです:",
                    options=[
                        chat_opt("o1", "コーヒーが欲しいです。", "I want coffee.", "correct", "end_a", branch_label="Coffee", feedback="Exact が欲しいです pattern."),
                        chat_opt("o2", "冷たいジュースが欲しいです。", "I want cold juice.", "correct", "end_b", branch_label="With adj", feedback="Natural noun modification + が欲しい."),
                        chat_opt("o3", "コーヒーを欲しいです。", "Uses を instead of が.", "wrong", feedback="Always pair 欲しい with が."),
                    ],
                ),
                "t2_no": chat_turn(
                    [chat_msg("旅行はどうですか。行きたいですか。", "What about a trip? Do you want to go?")],
                    prompt="Say yes, you want to go to Okinawa or Kyoto:",
                    options=[
                        chat_opt("o1", "はい、沖縄へ行きたいです。", "Yes, I want to go to Okinawa.", "correct", "end_a", branch_label="Okinawa", feedback="Clean travel desire."),
                        chat_opt("o2", "はい、静かな町へ行きたいです。", "Yes, I want to go to a quiet town.", "correct", "end_b", branch_label="な-adj + wish", feedback="Combines 静かな町 and 行きたいです."),
                        chat_opt("o3", "はい、静か町へ行きたいです。", "Missing な.", "wrong", feedback="Insert な: 静かな町."),
                    ],
                ),
                "end_a": chat_turn(
                    [chat_msg("ああ、いいですね！", "Oh, sounds great!")],
                    is_end=True,
                    end_summary="You nailed 〜たい/〜たくない and が欲しいです!",
                ),
                "end_b": chat_turn(
                    [chat_msg("ありがとうございます！", "Thanks!")],
                    is_end=True,
                    end_summary="Batch 10 complete — hobbies, wishes & な-adjectives mastered!",
                ),
            },
        ),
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
