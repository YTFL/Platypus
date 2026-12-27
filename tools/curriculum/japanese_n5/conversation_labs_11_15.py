#!/usr/bin/env python3
"""
Branching text-message Conversation Labs 11-15 (N5-NODE-55, 60, 65, 70, 75).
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


def build_lab_55() -> Dict[str, Any]:
    """N5-NODE-55: Classroom, Cafe & Street Requests (strictly Nodes 01-54)."""
    chats = [
        _chat(
            "CHAT-N5-55-01",
            "Classroom Requests",
            "You're asking your teacher to speak slowly or write on paper.",
            "Tanaka-sensei",
            "先",
            "Teacher",
            {
                "t1": chat_turn(
                    [chat_msg("わかりましたか。", "Did you understand?")],
                    prompt="Politely ask the teacher to speak slowly once more:",
                    options=[
                        chat_opt("o1", "すみません。ゆっくり話してください。", "Excuse me. Please speak slowly.", "correct", "t2_slow", branch_label="話す→話して", feedback="Exact polite request with 〜てください!"),
                        chat_opt("o2", "もう一度教えてください。", "Please teach/tell me once more.", "correct", "t2_again", branch_label="教える→教えて", feedback="Ichidan verb drops ます + てください."),
                        chat_opt("o3", "ゆっくり話しますください。", "Uses ます before ください.", "wrong", feedback="Always use て-form before ください: 話してください."),
                    ],
                ),
                "t2_slow": chat_turn(
                    [chat_msg("はい。漢字も書きますか。", "Yes. Shall I write the kanji too?")],
                    prompt="Politely ask them to write your name and address:",
                    options=[
                        chat_opt("o1", "はい、ここに書いてください。", "Yes, please write it here.", "correct", "end_a", branch_label="書く→書いて", feedback="Godan く → いて: 書いてください!"),
                        chat_opt("o2", "はい、大きい字で書いてください。", "Yes, please write it in big letters.", "correct", "end_b", branch_label="With で", feedback="Natural request combining instrumental で + てください."),
                        chat_opt("o3", "はい、ここに書ってくだい。", "Wrong て-form of 書く.", "wrong", feedback="く changes to いて: 書いてください."),
                    ],
                ),
                "t2_again": chat_turn(
                    [chat_msg("はい。窓も開けますか。", "Yes. Shall I open the window too?")],
                    prompt="Agree politely and ask to open the window:",
                    options=[
                        chat_opt("o1", "はい、窓を開けてください。", "Yes, please open the window.", "correct", "end_a", branch_label="開ける→開けて", feedback="Ichidan て-form cleanly applied."),
                        chat_opt("o2", "いいえ、窓を閉めてください。", "No, please close the window.", "correct", "end_b", branch_label="閉める→閉めて", feedback="Natural alternative polite request."),
                        chat_opt("o3", "はい、窓を開けって。", "Wrong て-form.", "wrong", feedback="開ける is Ichidan — simply drop る/ます and add て: 開けて."),
                    ],
                ),
                "end_a": chat_turn(
                    [chat_msg("はい、わかりました。", "Yes, understood.")],
                    is_end=True,
                    end_summary="You nailed polite classroom requests with 〜てください!",
                ),
                "end_b": chat_turn(
                    [chat_msg("いいですよ！", "Sure thing!")],
                    is_end=True,
                    end_summary="Clean て-form conjugation!",
                ),
            },
        ),
        _chat(
            "CHAT-N5-55-02",
            "Waiting by the Station",
            "Ken is running late and asks you to wait.",
            "Ken",
            "K",
            "Friend",
            {
                "t1": chat_turn(
                    [chat_msg("今、電車です。駅の前で待ってください。", "I'm on the train now. Please wait in front of the station.")],
                    prompt="Tell Ken not to hurry — you'll wait there:",
                    options=[
                        chat_opt("o1", "わかりました。急いで来てください。", "Got it. Please hurry and come.", "correct", "t2_hurry", branch_label="急ぐ→急いで", feedback="Godan ぐ → いで (voiced!): 急いで."),
                        chat_opt("o2", "はい、待って、コーヒーを飲みます。", "Yes, I'll wait and drink coffee.", "correct", "t2_wait", branch_label="Sequence 〜て", feedback="Clean て-form action chaining!"),
                        chat_opt("o3", "はい、急いて来てください。", "Missing dakuten on いで.", "wrong", feedback="ぐ becomes いで (voiced): 急いで."),
                    ],
                ),
                "t2_hurry": chat_turn(
                    [chat_msg("ありがとうございます！すぐ行きます。", "Thanks! I'll come right away.")],
                    prompt="Ask Ken to bring the book or umbrella too:",
                    options=[
                        chat_opt("o1", "本も持ってきてください。", "Please bring the book too.", "correct", "end_a", branch_label="持つ→持って", feedback="Godan つ → って: 持って + 来て!"),
                        chat_opt("o2", "傘を持ってきてください。", "Please bring the umbrella.", "correct", "end_b", branch_label="Umbrella", feedback="Natural errand request with 持ってきてください."),
                        chat_opt("o3", "本も持いてきてください。", "Wrong て-form of 持つ.", "wrong", feedback="つ changes to って: 持ってきて."),
                    ],
                ),
                "t2_wait": chat_turn(
                    [chat_msg("ああ、いいですね。私もすぐ行きます。", "Oh, nice. I'll come soon too.")],
                    prompt="Ask Ken to buy bread and come to the station:",
                    options=[
                        chat_opt("o1", "パンを買って、駅へ来てください。", "Please buy bread and come to the station.", "correct", "end_a", branch_label="Chain 〜て", feedback="Exact sequence chaining with 買う→買って!"),
                        chat_opt("o2", "駅へ行って、待っています。", "I'll go to the station and wait.", "correct", "end_b", branch_label="Irregular 行って", feedback="行く always becomes 行って (never 行いて)!"),
                        chat_opt("o3", "駅へ行いて待ってください。", "Wrong て-form of 行く.", "wrong", feedback="行く is the key irregular: ALWAYS 行って!"),
                    ],
                ),
                "end_a": chat_turn(
                    [chat_msg("わかりました。ありがとうございます！", "Got it. Thanks!")],
                    is_end=True,
                    end_summary="You kept って・いで・irregular 行って crisp!",
                ),
                "end_b": chat_turn(
                    [chat_msg("いいですよ！", "Sure!")],
                    is_end=True,
                    end_summary="Smooth street meetup chat!",
                ),
            },
        ),
        _chat(
            "CHAT-N5-55-03",
            "Morning Errand Sequence",
            "Yuki asks what your morning routine looks like.",
            "Yuki",
            "Y",
            "Friend",
            {
                "t1": chat_turn(
                    [chat_msg("朝、起きてから何をしますか。", "In the morning, what do you do after waking up?")],
                    prompt="Chain two morning actions using て-form:",
                    options=[
                        chat_opt("o1", "朝起きて、パンを食べて、コーヒーを飲みます。", "I wake up, eat bread, and drink coffee.", "correct", "t2_seq", branch_label="3-action chain", feedback="Clean chaining! Tense lives only on the final verb 飲みます."),
                        chat_opt("o2", "パンを食べて、電車で大学へ行きます。", "I eat bread and go to university by train.", "correct", "t2_go", branch_label="2-action chain", feedback="Smooth sequence with transit で."),
                        chat_opt("o3", "朝起きますて、パンを食べますて。", "Attaches て to ます.", "wrong", feedback="Drop ます before adding て: 起きて, 食べて."),
                    ],
                ),
                "t2_seq": chat_turn(
                    [chat_msg("その後で大学へ行きますか。", "Do you go to university after that?")],
                    prompt="Yes — go to the library and read books:",
                    options=[
                        chat_opt("o1", "はい、図書館へ行って、本を読みます。", "Yes, I go to the library and read books.", "correct", "end_a", branch_label="Irregular 行って", feedback="Accurate irregular 行く → 行って!"),
                        chat_opt("o2", "はい、歩いて行って、勉強します。", "Yes, I walk there and study.", "correct", "end_b", branch_label="Walk + go", feedback="Great combo of 歩いて (no で) and 行って."),
                        chat_opt("o3", "はい、図書館へ行いて、読みます。", "Uses 行いて instead of 行って.", "wrong", feedback="Always use 行って for 行く."),
                    ],
                ),
                "t2_go": chat_turn(
                    [chat_msg("夜は何をしますか。", "What do you do at night?")],
                    prompt="Say you return home and listen to music:",
                    options=[
                        chat_opt("o1", "家へ帰って、音楽を聞きます。", "I go home and listen to music.", "correct", "end_a", branch_label="帰る→帰って", feedback="Godan る → って: 帰って!"),
                        chat_opt("o2", "家で遊んで、寝ます。", "I hang out at home and sleep.", "correct", "end_b", branch_label="遊ぶ→遊んで", feedback="Godan ぶ → んで: 遊んで!"),
                        chat_opt("o3", "家で遊って、寝ます。", "Wrong て-form of 遊ぶ.", "wrong", feedback="む・ぶ・ぬ become んで: 遊んで!"),
                    ],
                ),
                "end_a": chat_turn(
                    [chat_msg("ああ、いいですね！", "Oh, nice!")],
                    is_end=True,
                    end_summary="You chained actions cleanly across all 3 verb groups!",
                ),
                "end_b": chat_turn(
                    [chat_msg("私もです！", "Me too!")],
                    is_end=True,
                    end_summary="Smooth routine storytelling!",
                ),
            },
        ),
        _chat(
            "CHAT-N5-55-04",
            "Borrowing & Returning",
            "Tom wants to borrow a pen and check the address.",
            "Tom",
            "T",
            "Friend",
            {
                "t1": chat_turn(
                    [chat_msg("すみません。ペンを貸してください。", "Excuse me. Please lend me a pen.")],
                    prompt="Agree and politely ask Tom to write their name/address too:",
                    options=[
                        chat_opt("o1", "はい、どうぞ。ここに名前を書いてください。", "Sure, here you go. Please write your name here.", "correct", "t2_name", branch_label="Write name", feedback="Friendly response + polite 書く → 書いてください."),
                        chat_opt("o2", "はい、どうぞ。住所も書いてください。", "Sure. Please write your address too.", "correct", "t2_addr", branch_label="Write address", feedback="Natural follow-up request."),
                        chat_opt("o3", "はい、どうぞ。名前を書きますください。", "Incorrect ください pattern.", "wrong", feedback="Use て-form before ください: 書いてください."),
                    ],
                ),
                "t2_name": chat_turn(
                    [chat_msg("ありがとうございます！この本を出しますか。", "Thanks! Shall I hand in this book?")],
                    prompt="Yes — please turn off the light / hand it in:",
                    options=[
                        chat_opt("o1", "はい、出してください。", "Yes, please hand it in.", "correct", "end_a", branch_label="出す→出して", feedback="Godan す → して: 出して!"),
                        chat_opt("o2", "はい、エアコンを消してください。", "Yes, please turn off the AC.", "correct", "end_b", branch_label="消す→消して", feedback="Clean Godan す → して conjugation."),
                        chat_opt("o3", "はい、出ってくだい。", "Wrong て-form of 出す.", "wrong", feedback="す becomes して: 出してください."),
                    ],
                ),
                "t2_addr": chat_turn(
                    [chat_msg("もう一度住所を教えてください。", "Please tell me the address once more.")],
                    prompt="Respond warmly:",
                    options=[
                        chat_opt("o1", "はい、ゆっくり話します。", "Yes, I'll speak slowly.", "correct", "end_a", branch_label="Offer slow", feedback="Helpful and polite!"),
                        chat_opt("o2", "はい、メモに書いて、見せます。", "Yes, I'll write it on a memo and show you.", "correct", "end_b", branch_label="Write & show", feedback="Natural て-form chaining."),
                        chat_opt("o3", "はい、ゆっくり話てください。", "Wrong conjugation.", "wrong", feedback="Future/polite statement is 話します."),
                    ],
                ),
                "end_a": chat_turn(
                    [chat_msg("ありがとうございます！", "Thank you!")],
                    is_end=True,
                    end_summary="You nailed す→して and everyday polite requests!",
                ),
                "end_b": chat_turn(
                    [chat_msg("ありがとうございます！", "Thanks so much!")],
                    is_end=True,
                    end_summary="Polite, natural teamwork!",
                ),
            },
        ),
        _chat(
            "CHAT-N5-55-05",
            "At the Cafe Counter",
            "You're asking a friend to buy coffee and bring it over.",
            "Lisa",
            "L",
            "Friend",
            {
                "t1": chat_turn(
                    [chat_msg("カフェへ行きます。何か買いますか。", "I'm going to the cafe. Should I buy anything?")],
                    prompt="Ask Lisa to buy coffee and come back:",
                    options=[
                        chat_opt("o1", "コーヒーを買って、来てください。", "Please buy coffee and come back.", "correct", "t2_ok", branch_label="Buy + come", feedback="Pairs 買う→買って with irregular 来る→来て."),
                        chat_opt("o2", "パンを買って、待ってください。", "Please buy bread and wait.", "correct", "t2_bread", branch_label="Buy + wait", feedback="Clean double って rule (買って / 待って)!"),
                        chat_opt("o3", "コーヒーを買いて、来ってください。", "Wrong て-forms.", "wrong", feedback="買う → 買って, 来る → 来て!"),
                    ],
                ),
                "t2_ok": chat_turn(
                    [chat_msg("わかりました。プールで泳ぎますか。", "Got it. Will we swim at the pool?")],
                    prompt="Say yes, let's swim and drink juice:",
                    options=[
                        chat_opt("o1", "はい、泳いで、ジュースを飲みましょう。", "Yes, let's swim and drink juice (wrong form here).", "wrong", feedback="Here we want a plain statement of what you'll do: 泳いで、飲みます."),
                        chat_opt("o2", "はい、泳いで、ジュースを飲みます。", "Yes, I'll swim and drink juice.", "correct", "end_a", branch_label="泳ぐ→泳いで", feedback="Godan ぐ → いで: 泳いで!"),
                        chat_opt("o3", "はい、プールで泳いで、帰ります。", "Yes, I'll swim at the pool and go home.", "correct", "end_b", branch_label="Swim + go home", feedback="Natural て-form sequence with 泳いで."),
                    ],
                ),
                "t2_bread": chat_turn(
                    [chat_msg("窓を開けますか。閉めますか。", "Shall I open or close the window?")],
                    prompt="Ask politely to open the window:",
                    options=[
                        chat_opt("o1", "開けてください。", "Please open it.", "correct", "end_a", branch_label="Open", feedback="Clean Ichidan て-form."),
                        chat_opt("o2", "閉めてください。", "Please close it.", "correct", "end_b", branch_label="Close", feedback="Alternative polite request."),
                        chat_opt("o3", "開けってくだい。", "Wrong conjugation.", "wrong", feedback="開ける → 開けてください."),
                    ],
                ),
                "end_a": chat_turn(
                    [chat_msg("いいですよ！ありがとうございます。", "Sure! Thanks.")],
                    is_end=True,
                    end_summary="All Batch 11 て-form rules mastered!",
                ),
                "end_b": chat_turn(
                    [chat_msg("わかりました！", "Got it!")],
                    is_end=True,
                    end_summary="Natural requests and action chaining!",
                ),
            },
        ),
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


def build_lab_60() -> Dict[str, Any]:
    """N5-NODE-60: Rules, Museums & Living Updates (strictly Nodes 01-59)."""
    chats = [
        _chat(
            "CHAT-N5-60-01",
            "Museum Rules",
            "You're visiting a museum and asking a staff member what's allowed.",
            "Staff",
            "館",
            "Museum staff",
            {
                "t1": chat_turn(
                    [chat_msg("はい、質問ですか。", "Yes, do you have a question?")],
                    prompt="Ask politely if you may take photos (〜てもいいですか):",
                    options=[
                        chat_opt("o1", "写真を撮ってもいいですか。", "May I take photos?", "correct", "t2_photo", branch_label="Permission", feedback="Exact permission question [V-て] もいいですか."),
                        chat_opt("o2", "ここに入ってもいいですか。", "May I enter here?", "correct", "t2_enter", branch_label="Ask entry", feedback="Clean permission request with 入る → 入って."),
                        chat_opt("o3", "写真を撮りてもいいですか。", "Wrong て-form of 撮る.", "wrong", feedback="撮る is Godan る → って: 撮ってもいいですか."),
                    ],
                ),
                "t2_photo": chat_turn(
                    [chat_msg("いいえ、ここで写真を撮ってはいけません。", "No, you must not take photos here.")],
                    prompt="Ask if you may sit here instead:",
                    options=[
                        chat_opt("o1", "わかりました。ここに座ってもいいですか。", "Got it. May I sit here?", "correct", "end_a", branch_label="座る→座って", feedback="Accurate permission question with 座って."),
                        chat_opt("o2", "はい、わかりました。スマホを使ってもいいですか。", "Understood. May I use my phone?", "correct", "end_b", branch_label="使う→使って", feedback="Natural follow-up rule check."),
                        chat_opt("o3", "ここに座ってはいいですか。", "Mixes prohibition は with いい.", "wrong", feedback="Use も for permission (〜てもいいですか), は for prohibition (〜てはいけません)."),
                    ],
                ),
                "t2_enter": chat_turn(
                    [chat_msg("はい、入ってもいいです。でも走ってはいけません。", "Yes, you may enter. But you must not run.")],
                    prompt="Acknowledge the rule politely:",
                    options=[
                        chat_opt("o1", "はい、走ってはいけませんね。わかりました。", "Yes, no running. Understood.", "correct", "end_a", branch_label="Confirm rule", feedback="Clean echo of the prohibition rule."),
                        chat_opt("o2", "ありがとうございます。", "Thank you.", "correct", "end_b", branch_label="Short", feedback="Polite acknowledgement."),
                        chat_opt("o3", "はい、走ってもいいです。", "Contradicts the rule.", "wrong", feedback="They said 走ってはいけません (must NOT run)."),
                    ],
                ),
                "end_a": chat_turn(
                    [chat_msg("はい、いいですよ。", "Yes, that's fine.")],
                    is_end=True,
                    end_summary="You kept permission 〜てもいい and prohibition 〜てはいけません sharp!",
                ),
                "end_b": chat_turn(
                    [chat_msg("ありがとうございます！", "Thanks!")],
                    is_end=True,
                    end_summary="Polite museum rule check!",
                ),
            },
        ),
        _chat(
            "CHAT-N5-60-02",
            "What Are You Doing Now?",
            "Maria texts asking what you're doing right this second.",
            "Maria",
            "M",
            "Friend",
            {
                "t1": chat_turn(
                    [chat_msg("今、何をしていますか。", "What are you doing right now?")],
                    prompt="Say you are cooking/making food or washing dishes right now:",
                    options=[
                        chat_opt("o1", "今、料理を作っています。", "I'm making food right now.", "correct", "t2_cook", branch_label="作る→作って", feedback="Progressive 〜ています marks an ongoing action right now!"),
                        chat_opt("o2", "音楽を聞いています。", "I'm listening to music.", "correct", "t2_music", branch_label="Listening", feedback="Exact ongoing aspect with 聞いて + います."),
                        chat_opt("o3", "今、料理を作ります。", "Non-past habitual instead of ongoing.", "wrong", feedback="For an action happening right now, use 〜ています."),
                    ],
                ),
                "t2_cook": chat_turn(
                    [chat_msg("いいですね！何を作っていますか。", "Nice! What are you making?")],
                    prompt="Answer curry or salad with progressive form:",
                    options=[
                        chat_opt("o1", "カレーを作っています。", "I'm making curry.", "correct", "end_a", branch_label="Curry", feedback="Clean ongoing aspect."),
                        chat_opt("o2", "肉とサラダを作っています。", "I'm making meat and salad.", "correct", "end_b", branch_label="List", feedback="Natural reply with と."),
                        chat_opt("o3", "カレーを作てはいけません。", "Wrong grammar (prohibition).", "wrong", feedback="Use 〜ています for an ongoing action."),
                    ],
                ),
                "t2_music": chat_turn(
                    [chat_msg("日本語も練習していますか。", "Are you practicing Japanese too?")],
                    prompt="Yes — you are practicing kanji:",
                    options=[
                        chat_opt("o1", "はい、漢字を練習しています。", "Yes, I'm practicing kanji.", "correct", "end_a", branch_label="Practice", feedback="Clean 〜ています."),
                        chat_opt("o2", "はい、歌も歌っています。", "Yes, I'm singing songs too.", "correct", "end_b", branch_label="Singing", feedback="Uses 歌う → 歌っています cleanly."),
                        chat_opt("o3", "はい、漢字を練習してはいけません。", "Prohibition instead of progress.", "wrong", feedback="Use 〜ています."),
                    ],
                ),
                "end_a": chat_turn(
                    [chat_msg("ああ、いいですね！", "Oh, nice!")],
                    is_end=True,
                    end_summary="You nailed ongoing progressive 〜ています!",
                ),
                "end_b": chat_turn(
                    [chat_msg("ありがとうございます！", "Thanks!")],
                    is_end=True,
                    end_summary="Natural live check-in!",
                ),
            },
        ),
        _chat(
            "CHAT-N5-60-03",
            "Life Updates & Status",
            "Ken asks where you live and if you know Tanaka.",
            "Ken",
            "K",
            "Old friend",
            {
                "t1": chat_turn(
                    [chat_msg("今、どこに住んでいますか。", "Where do you live now?")],
                    prompt="Answer using resultant state 〜ています (Tokyo / near the station):",
                    options=[
                        chat_opt("o1", "東京に住んでいます。", "I live in Tokyo.", "correct", "t2_know", branch_label="State 住んでいます", feedback="Living somewhere is a continuing state expressed with 〜ています."),
                        chat_opt("o2", "駅の近くに住んでいます。", "I live near the station.", "correct", "t2_near", branch_label="Near station", feedback="Clean location に + 住んでいます."),
                        chat_opt("o3", "東京に住みます。", "Sounds like future intent, not current residence.", "wrong", feedback="Use 住んでいます for where you currently live."),
                    ],
                ),
                "t2_know": chat_turn(
                    [chat_msg("田中さんを知っていますか。", "Do you know Mr. Tanaka?")],
                    prompt="Say NO — remember the negative exception of 知っています!",
                    options=[
                        chat_opt("o1", "いいえ、知りません。", "No, I don't know him.", "correct", "end_a", branch_label="Exception 知りません", feedback="Critical N5 rule: negative of 知っています is ALWAYS 知りません!"),
                        chat_opt("o2", "はい、知っています。", "Yes, I know him.", "correct", "end_b", branch_label="Affirmative", feedback="Clean resultant state 知っています."),
                        chat_opt("o3", "いいえ、知っていません。", "Common textbook error.", "wrong", feedback="Never say 知っていません — always use 知りません!"),
                    ],
                ),
                "t2_near": chat_turn(
                    [chat_msg("田中さんは結婚していますか。", "Is Tanaka married?")],
                    prompt="Answer using 結婚しています (yes or no):",
                    options=[
                        chat_opt("o1", "はい、結婚しています。", "Yes, they are married.", "correct", "end_a", branch_label="State", feedback="Marital status always uses 結婚しています."),
                        chat_opt("o2", "いいえ、結婚していません。", "No, they aren't married.", "correct", "end_b", branch_label="Negative state", feedback="Clean negative resultant state."),
                        chat_opt("o3", "はい、結婚します。", "Means 'will get married' instead of 'is married.'", "wrong", feedback="Use 結婚しています for current marital status."),
                    ],
                ),
                "end_a": chat_turn(
                    [chat_msg("ああ、そうですか！", "Oh, I see!")],
                    is_end=True,
                    end_summary="You nailed 知っています ↔ 知りません and state 〜ています!",
                ),
                "end_b": chat_turn(
                    [chat_msg("ありがとうございます！", "Thanks!")],
                    is_end=True,
                    end_summary="Great life-update chat!",
                ),
            },
        ),
        _chat(
            "CHAT-N5-60-04",
            "Parking & Smoking Signs",
            "Tom asks if he can park or smoke in front of the shop.",
            "Tom",
            "T",
            "Friend",
            {
                "t1": chat_turn(
                    [chat_msg("ここに車を止めてもいいですか。", "May I park the car here?")],
                    prompt="Tell Tom no, parking isn't allowed here:",
                    options=[
                        chat_opt("o1", "いいえ、止めてはいけません。", "No, you must not park here.", "correct", "t2_no", branch_label="Prohibition", feedback="Direct refusal matching the 〜てもいい question!"),
                        chat_opt("o2", "ここは駐車禁止です。止めてはいけません。", "Parking is prohibited here. You must not park.", "correct", "t2_sign", branch_label="Cite sign", feedback="Uses 駐車禁止 clearly."),
                        chat_opt("o3", "はい、止めてはいけません。", "Contradicts はい.", "wrong", feedback="Use いいえ to refuse permission."),
                    ],
                ),
                "t2_no": chat_turn(
                    [chat_msg("わかりました。ここは禁煙ですか。", "Got it. Is this area non-smoking?")],
                    prompt="Yes — you must not smoke here:",
                    options=[
                        chat_opt("o1", "はい、吸ってはいけません。", "Yes, you must not smoke.", "correct", "end_a", branch_label="No smoking", feedback="吸う → 吸ってはいけません!"),
                        chat_opt("o2", "はい、禁煙です。", "Yes, it's non-smoking.", "correct", "end_b", branch_label="Short", feedback="Clear and accurate."),
                        chat_opt("o3", "いいえ、吸ってはいけません。", "Contradicts いいえ.", "wrong", feedback="Agree with はい since it IS non-smoking."),
                    ],
                ),
                "t2_sign": chat_turn(
                    [chat_msg("あそこに立ってもいいですか。", "May I stand over there?")],
                    prompt="Grant permission politely:",
                    options=[
                        chat_opt("o1", "はい、立ってもいいです。", "Yes, you may stand there.", "correct", "end_a", branch_label="Grant 〜てもいい", feedback="Clean permission grant."),
                        chat_opt("o2", "はい、いいですよ。", "Yes, that's fine.", "correct", "end_b", branch_label="Short", feedback="Natural friendly reply."),
                        chat_opt("o3", "はい、立ってはいけません。", "Contradicts はい.", "wrong", feedback="Use 〜てもいいです to grant permission."),
                    ],
                ),
                "end_a": chat_turn(
                    [chat_msg("ありがとうございます！", "Thanks!")],
                    is_end=True,
                    end_summary="You handled signs, prohibitions, and permissions cleanly!",
                ),
                "end_b": chat_turn(
                    [chat_msg("わかりました。", "Got it.")],
                    is_end=True,
                    end_summary="Crisp street-rules chat!",
                ),
            },
        ),
        _chat(
            "CHAT-N5-60-05",
            "What Are You Wearing?",
            "Lisa spots you in a crowd and texts what you're wearing.",
            "Lisa",
            "L",
            "Friend",
            {
                "t1": chat_turn(
                    [chat_msg("今、何を着ていますか。", "What are you wearing right now?")],
                    prompt="Say you are wearing a white shirt or suit (着ています!):",
                    options=[
                        chat_opt("o1", "白いシャツを着ています。", "I'm wearing a white shirt.", "correct", "t2_shirt", branch_label="着ています", feedback="Wearing state always uses 〜ています!"),
                        chat_opt("o2", "黒いスーツを着ています。", "I'm wearing a black suit.", "correct", "t2_suit", branch_label="Black suit", feedback="Clean color + clothing + 着ています."),
                        chat_opt("o3", "白いシャツを着ます。", "Sounds like future action.", "wrong", feedback="Use 着ています for what you are currently wearing."),
                    ],
                ),
                "t2_shirt": chat_turn(
                    [chat_msg("見えました！帽子もかぶっていますか。", "I see you! Wearing a hat too?")],
                    prompt="Say you're carrying a bag or wearing shoes:",
                    options=[
                        chat_opt("o1", "いいえ。赤い靴を履いています。", "No. I'm wearing red shoes.", "correct", "end_a", branch_label="Shoes 履いて", feedback="Notice Japanese uses 履く for shoes!"),
                        chat_opt("o2", "はい、白いバッグを持っています。", "Yes, I'm carrying a white bag.", "correct", "end_b", branch_label="Carrying 持って", feedback="Holding/carrying state uses 持っています."),
                        chat_opt("o3", "はい、靴を着ています。", "Uses 着る for shoes.", "wrong", feedback="Use 着る for upper-body clothes and 履く for shoes!"),
                    ],
                ),
                "t2_suit": chat_turn(
                    [chat_msg("ああ、分かりました！すぐ行きます。", "Oh, got it! Coming right over.")],
                    prompt="Confirm you'll sit and wait:",
                    options=[
                        chat_opt("o1", "はい、座って待っています。", "Yes, I'm sitting and waiting.", "correct", "end_a", branch_label="Sit & wait", feedback="Combines 座って + 待っています naturally!"),
                        chat_opt("o2", "はい、ここで待っています。", "Yes, I'm waiting here.", "correct", "end_b", branch_label="Waiting", feedback="Natural state 〜ています."),
                        chat_opt("o3", "はい、座ってはいけません。", "Wrong grammar.", "wrong", feedback="Use 待っています."),
                    ],
                ),
                "end_a": chat_turn(
                    [chat_msg("はい！", "See you!")],
                    is_end=True,
                    end_summary="Ready for Gateway Exam 04 — Batch 10–12 mastered!",
                ),
                "end_b": chat_turn(
                    [chat_msg("ありがとうございます！", "Thanks!")],
                    is_end=True,
                    end_summary="Awesome clothing & state verbs!",
                ),
            },
        ),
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


def build_lab_65() -> Dict[str, Any]:
    """N5-NODE-65: Health, Rules & Making Excuses (strictly Nodes 01-64)."""
    chats = [
        _chat(
            "CHAT-N5-65-01",
            "Clinic Check-In",
            "You're messaging the clinic because you have a headache.",
            "Nurse",
            "看",
            "Clinic",
            {
                "t1": chat_turn(
                    [chat_msg("どうしましたか。", "What's wrong?")],
                    prompt="Explain that you have a headache (use ので or から):",
                    options=[
                        chat_opt("o1", "頭が痛いので、薬が欲しいです。", "Because my head hurts, I want medicine.", "correct", "t2_pain", branch_label="Reason ので", feedback="ので gives a polite, objective reason!"),
                        chat_opt("o2", "頭が痛いですから、今日は休みます。", "Because my head hurts, I'm resting today.", "correct", "t2_rest", branch_label="Reason から", feedback="から clearly connects cause and result."),
                        chat_opt("o3", "頭を痛いです。", "Uses を instead of が.", "wrong", feedback="Sensations like 痛い take が: 頭が痛いです."),
                    ],
                ),
                "t2_pain": chat_turn(
                    [chat_msg("この薬を飲んでください。今日は出かけてはいけません。", "Please take this medicine. Don't go out today.")],
                    prompt="Acknowledge gently and confirm whether you must take off your shoes:",
                    options=[
                        chat_opt("o1", "はい、分かりました。薬を飲まなくてもいいです。", "Yes, got it. I don't have to take the medicine (wrong!).", "wrong", feedback="The nurse asked you to take it — 〜なくてもいい means 'don't have to'. Reassure them you won't forget it!"),
                        chat_opt("o2", "はい、ありがとうございます。薬を忘れません。", "Yes, thank you. I won't forget the medicine.", "correct", "end_a", branch_label="Reassure", feedback="Natural polite close."),
                        chat_opt("o3", "はい、ありがとうございます。心配しないでください。", "Yes, thank you. Please don't worry.", "correct", "end_b", branch_label="〜ないでください", feedback="Clean negative request with 〜ないでください!"),
                    ],
                ),
                "t2_rest": chat_turn(
                    [chat_msg("明日は病院に来なければなりませんか。", "Do I have to come to the hospital tomorrow?")],
                    prompt="Tell the patient they DON'T have to come tomorrow (〜なくてもいいです):",
                    options=[
                        chat_opt("o1", "いいえ、来なくてもいいです。", "No, you don't have to come.", "correct", "end_a", branch_label="Non-obligation", feedback="来る → こない → こなくてもいいです (irregular!)."),
                        chat_opt("o2", "はい、来なければなりません。", "Yes, you must come.", "correct", "end_b", branch_label="Obligation", feedback="Exact obligation form 〜なければなりません."),
                        chat_opt("o3", "いいえ、きなくてもいいです。", "Wrong stem for 来る.", "wrong", feedback="来る's ない-form is こない → こなくてもいいです."),
                    ],
                ),
                "end_a": chat_turn(
                    [chat_msg("お大事にしてください。", "Take care!")],
                    is_end=True,
                    end_summary="You handled health symptoms, reasons, and irregular 来る!",
                ),
                "end_b": chat_turn(
                    [chat_msg("ありがとうございます！", "Thanks!")],
                    is_end=True,
                    end_summary="Clean clinic check-in!",
                ),
            },
        ),
        _chat(
            "CHAT-N5-65-02",
            "Passport & Shoe Reminders",
            "Emma reminds you not to forget important items before your trip.",
            "Emma",
            "E",
            "Travel partner",
            {
                "t1": chat_turn(
                    [chat_msg("パスポートを忘れないでください。", "Please don't forget your passport.")],
                    prompt="Reassure Emma you won't forget it (and add a reminder back!):",
                    options=[
                        chat_opt("o1", "はい、忘れません。靴も忘れないでください。", "Yes, I won't forget. Don't forget shoes either.", "correct", "t2_ok", branch_label="Echo 〜ないで", feedback="Clean negative request back!"),
                        chat_opt("o2", "心配しないでください。持っています。", "Please don't worry. I have it.", "correct", "t2_have", branch_label="Reassure", feedback="Natural use of 心配しないでください + 持っています."),
                        chat_opt("o3", "はい、忘れらないでください。", "Wrong conjugation of 忘れる.", "wrong", feedback="忘れる is Ichidan → 忘れないでください."),
                    ],
                ),
                "t2_ok": chat_turn(
                    [chat_msg("はい！ホテルでお金を払わなければなりませんか。", "Yes! Do we have to pay money at the hotel?")],
                    prompt="Confirm yes, you must pay (〜なければなりません):",
                    options=[
                        chat_opt("o1", "はい、払わなければなりません。", "Yes, we must pay.", "correct", "end_a", branch_label="払う→払わ-", feedback="Notice Godan う → わない: 払わない → 払わなければ!"),
                        chat_opt("o2", "いいえ、払わなくてもいいです。", "No, we don't have to pay.", "correct", "end_b", branch_label="Exemption", feedback="Exact non-obligation form."),
                        chat_opt("o3", "はい、払あなければなりません。", "Wrong vowel shift for う.", "wrong", feedback="Verbs ending in う become わ- (not あ-): 払わなければ."),
                    ],
                ),
                "t2_have": chat_turn(
                    [chat_msg("ああ、よかったです。急がなくてもいいですか。", "Oh, good. Do we not need to rush?")],
                    prompt="Say no, no need to rush — we have time:",
                    options=[
                        chat_opt("o1", "はい、急がなくてもいいです。", "Yes, no need to hurry.", "correct", "end_a", branch_label="No rush", feedback="Exact 〜なくてもいいです!"),
                        chat_opt("o2", "時間があるので、急がなくてもいいです。", "Because we have time, we don't have to rush.", "correct", "end_b", branch_label="With ので", feedback="Smooth combo of reason ので + exemption."),
                        chat_opt("o3", "はい、急がないであります。", "Broken pattern.", "wrong", feedback="Use 急がなくてもいいです."),
                    ],
                ),
                "end_a": chat_turn(
                    [chat_msg("ありがとうございます！", "Thanks!")],
                    is_end=True,
                    end_summary="You nailed 〜ないでください and う→わ- ない-form!",
                ),
                "end_b": chat_turn(
                    [chat_msg("わかりました！", "Got it!")],
                    is_end=True,
                    end_summary="Great trip prep chat!",
                ),
            },
        ),
        _chat(
            "CHAT-N5-65-03",
            "Explaining Being Late",
            "You're running late and texting your classmate.",
            "Ken",
            "K",
            "Classmate",
            {
                "t1": chat_turn(
                    [chat_msg("どうして遅れましたか。", "Why were you late?")],
                    prompt="Give a reason using から or ので:",
                    options=[
                        chat_opt("o1", "バスが来ますので、遅れます。", "Because the bus is coming, I'll be late (contradicts excuse!).", "wrong", feedback="Use negative こない before ので to explain being late: バスが来ないので."),
                        chat_opt("o2", "バスが来ないので、遅れます。", "Because the bus isn't coming, I'll be late.", "correct", "t2_bus", branch_label="Reason ので", feedback="Uses irregular 来る → こない cleanly before ので!"),
                        chat_opt("o3", "病気ですから、今日は休みます。", "Because I'm sick, I'm resting today.", "correct", "t2_sick", branch_label="With から", feedback="Polite reason clause with から."),
                    ],
                ),
                "t2_bus": chat_turn(
                    [chat_msg("そうですか。宿題は今日出さなければなりませんか。", "I see. Must we turn in homework today?")],
                    prompt="Say no, tomorrow is fine (no need today):",
                    options=[
                        chat_opt("o1", "いいえ、今日出さなくてもいいです。", "No, we don't have to turn it in today.", "correct", "end_a", branch_label="Exemption", feedback="Exact 〜なくてもいいです!"),
                        chat_opt("o2", "いいえ、明日出してください。", "No, please turn it in tomorrow.", "correct", "end_b", branch_label="Tomorrow", feedback="Clear polite instruction."),
                        chat_opt("o3", "いいえ、出さなければなりません。", "Contradicts いいえ.", "wrong", feedback="Use 出さなくてもいいです to exempt today."),
                    ],
                ),
                "t2_sick": chat_turn(
                    [chat_msg("心配しないでください。明日来てください。", "Please don't worry. Come tomorrow.")],
                    prompt="Thank Ken politely:",
                    options=[
                        chat_opt("o1", "ありがとうございます。明日行きます。", "Thank you. I'll go tomorrow.", "correct", "end_a", branch_label="Warm", feedback="Polite and appreciative."),
                        chat_opt("o2", "はい、すみません。ありがとうございます。", "Yes, sorry. Thank you.", "correct", "end_b", branch_label="Apologetic", feedback="Natural polite Japanese tone."),
                        chat_opt("o3", "はい、明日来ますません。", "Invalid verb ending.", "wrong", feedback="Use 行きます / 行きません."),
                    ],
                ),
                "end_a": chat_turn(
                    [chat_msg("わかりました！", "Got it!")],
                    is_end=True,
                    end_summary="You gave smooth excuses with から/ので and irregular こない!",
                ),
                "end_b": chat_turn(
                    [chat_msg("ありがとうございます！", "Thanks!")],
                    is_end=True,
                    end_summary="Polite excuse & deadline check!",
                ),
            },
        ),
        _chat(
            "CHAT-N5-65-04",
            "Deadline Reminders",
            "Yuki asks if she has to return the library book today.",
            "Yuki",
            "Y",
            "Friend",
            {
                "t1": chat_turn(
                    [chat_msg("今日、本を返さなければなりませんか。", "Must I return the book today?")],
                    prompt="Answer either yes (must) or no (don't have to):",
                    options=[
                        chat_opt("o1", "はい、返さなければなりません。", "Yes, you must return it.", "correct", "t2_must", branch_label="Must return", feedback="Exact obligation form 返す → 返さない → 返さなければ!"),
                        chat_opt("o2", "いいえ、返さなくてもいいです。", "No, you don't have to return it.", "correct", "t2_opt", branch_label="Not required", feedback="Exact non-obligation form 〜なくてもいいです."),
                        chat_opt("o3", "はい、返してはいけません。", "Means 'must NOT return'!", "wrong", feedback="〜てはいけません forbids returning; use 〜なければなりません."),
                    ],
                ),
                "t2_must": chat_turn(
                    [chat_msg("ああ、そうですか。忘れません。", "Oh, I see. I won't forget.")],
                    prompt="Remind Yuki not to lose it:",
                    options=[
                        chat_opt("o1", "はい、なくさないでください。", "Yes, please don't lose it.", "correct", "end_a", branch_label="なくす→なくさない", feedback="Clean negative request."),
                        chat_opt("o2", "忘れないでください。", "Please don't forget.", "correct", "end_b", branch_label="忘れる→忘れない", feedback="Warm reminder with 〜ないでください."),
                        chat_opt("o3", "なくしてもいいです。", "Says 'it's okay to lose it.'", "wrong", feedback="Use なくさないでください!"),
                    ],
                ),
                "t2_opt": chat_turn(
                    [chat_msg("よかった！でも、お金はかかりますか。", "Great! Wait — does it cost money?")],
                    prompt="Say no, it doesn't cost money because it's a library:",
                    options=[
                        chat_opt("o1", "図書館ですから、かかりません。", "Because it's a library, it doesn't cost anything.", "correct", "end_a", branch_label="With から", feedback="Clean reason clause."),
                        chat_opt("o2", "いいえ、払わなくてもいいです。", "No, you don't have to pay.", "correct", "end_b", branch_label="No pay needed", feedback="Natural non-obligation reply."),
                        chat_opt("o3", "はい、払わなければなりません。", "Contradicts 'no cost'.", "wrong", feedback="Use 払わなくてもいいです."),
                    ],
                ),
                "end_a": chat_turn(
                    [chat_msg("ありがとうございます！", "Thanks!")],
                    is_end=True,
                    end_summary="You contrasted must / must not / don't have to cleanly!",
                ),
                "end_b": chat_turn(
                    [chat_msg("わかりました！", "Got it!")],
                    is_end=True,
                    end_summary="Crisp deadline reminder chat!",
                ),
            },
        ),
        _chat(
            "CHAT-N5-65-05",
            "Polite Contrast with が",
            "Tom invites you to dinner, and you explain politely with が.",
            "Tom",
            "T",
            "Friend",
            {
                "t1": chat_turn(
                    [chat_msg("今日、レストランへ行きますか。", "Will you go to the restaurant today?")],
                    prompt="Accept politely, or give a gentle contrast using が:",
                    options=[
                        chat_opt("o1", "行きたいですが、今日は仕事があります。", "I want to go, but I have work today.", "correct", "t2_busy", branch_label="Contrast が", feedback="Polite clause connector が softens declining!"),
                        chat_opt("o2", "すみません、宿題があるので、行きません。", "Sorry, I have homework so I won't go (uses ので without softening).", "wrong", feedback="Here try using polite contrast が: 行きたいですが、仕事があります / 忙しいですが、行きます."),
                        chat_opt("o3", "はい、少し忙しいですが、行きます。", "Yes, I'm a bit busy, but I'll go.", "correct", "t2_go", branch_label="Busy but yes", feedback="Nice natural contrast with が."),
                    ],
                ),
                "t2_busy": chat_turn(
                    [chat_msg("ああ、そうですか。明日は？", "Oh, I see. What about tomorrow?")],
                    prompt="Accept tomorrow:",
                    options=[
                        chat_opt("o1", "はい、明日は大丈夫です。", "Yes, tomorrow is fine.", "correct", "end_a", branch_label="Accept", feedback="Natural, polite reply."),
                        chat_opt("o2", "はい、明日は急がなくてもいいですから、行きます。", "Yes, tomorrow I don't have to rush, so I'll go.", "correct", "end_b", branch_label="With から", feedback="Natural reason + acceptance."),
                        chat_opt("o3", "はい、明日は行きません。", "Contradicts accepting.", "wrong", feedback="Use affirmative 行きます / 大丈夫です."),
                    ],
                ),
                "t2_go": chat_turn(
                    [chat_msg("よかった！何時に会いますか。", "Great! What time shall we meet?")],
                    prompt="Suggest 7:00 PM:",
                    options=[
                        chat_opt("o1", "午後七時に会います。", "Let's meet at 7:00 PM.", "correct", "end_a", branch_label="7:00 PM", feedback="Clean clock time に."),
                        chat_opt("o2", "七時で大丈夫です。", "7:00 works for me.", "correct", "end_b", branch_label="Flexible", feedback="Natural casual-polite scheduling."),
                        chat_opt("o3", "七時に会いません。", "Says you won't meet.", "wrong", feedback="Use affirmative 会います."),
                    ],
                ),
                "end_a": chat_turn(
                    [chat_msg("ありがとうございます！", "Thanks!")],
                    is_end=True,
                    end_summary="You nailed polite excuses using が, から, and ので!",
                ),
                "end_b": chat_turn(
                    [chat_msg("いいですね！", "Nice!")],
                    is_end=True,
                    end_summary="Batch 13 complete — plain negative, obligation & reasons mastered!",
                ),
            },
        ),
    ]
    return build_conversation_lab_node(
        node_id="N5-NODE-65",
        batch_number=13,
        slug="conversation-milestone-lab-13",
        title="Conversation Lab: Health, Rules & Making Excuses",
        display_order=65,
        prerequisites=["N5-NODE-64"],
        pedagogical_focus="5 branching chats synthesizing Nodes 01-64: ない-form, 〜ないでください, 〜なければなりません vs 〜なくてもいい, and から/ので/が.",
        grammar_summary={
            "rule_id": "GR-N5-65",
            "name": "Conversation Lab: Health, Rules & Making Excuses",
            "syntax_pattern": "[V-ない] でください / [V-なく] てもいい・なければなりません / [Clause] から・ので・が",
            "explanation": "Zero new vocabulary or kanji. 5 branching chats strictly limited to Nodes 01-64.",
            "particle_mechanics": "Tests irregular ある→ない, する→しない, 来る→こない, and polite contrast が.",
        },
        chats=chats,
    )


def build_lab_70() -> Dict[str, Any]:
    """N5-NODE-70: Skills, Hobbies & Future Plans (strictly Nodes 01-69)."""
    chats = [
        _chat(
            "CHAT-N5-70-01",
            "Skills & Abilities",
            "A club leader asks what skills you have.",
            "Ken",
            "K",
            "Club leader",
            {
                "t1": chat_turn(
                    [chat_msg("ギターを弾くことができますか。", "Can you play the guitar?")],
                    prompt="Answer using できます / ことができません:",
                    options=[
                        chat_opt("o1", "はい、少しできます。", "Yes, I can play a little.", "correct", "t2_yes", branch_label="Short できます", feedback="Clean, modest potential reply!"),
                        chat_opt("o2", "いいえ、できません。でも歌うことができます。", "No, I can't. But I can sing.", "correct", "t2_sing", branch_label="Contrast ability", feedback="Exact pattern [V-dict] ことができます."),
                        chat_opt("o3", "はい、弾きますことができます。", "Uses ます before こと.", "wrong", feedback="Always use dictionary form before ことができます: 弾くことができます."),
                    ],
                ),
                "t2_yes": chat_turn(
                    [chat_msg("すごいですね！運転もできますか。", "Awesome! Can you drive too?")],
                    prompt="Confirm or deny driving with ができます:",
                    options=[
                        chat_opt("o1", "はい、運転ができます。", "Yes, I can drive.", "correct", "end_a", branch_label="Noun ができます", feedback="できる takes が for nouns like 運転!"),
                        chat_opt("o2", "いいえ、運転はできません。", "No, I can't drive.", "correct", "end_b", branch_label="Negative", feedback="Natural contrast は before できません."),
                        chat_opt("o3", "はい、運転をできます。", "Uses を instead of が.", "wrong", feedback="Always pair できます with が (never を)."),
                    ],
                ),
                "t2_sing": chat_turn(
                    [chat_msg("泳ぐことができますか。", "Can you swim?")],
                    prompt="Say yes, you can swim:",
                    options=[
                        chat_opt("o1", "はい、泳ぐことができます。", "Yes, I can swim.", "correct", "end_a", branch_label="V-dict こと", feedback="Dictionary form 泳ぐ + ことができます."),
                        chat_opt("o2", "いいえ、あまり泳ぐことができません。", "No, I can't swim very well.", "correct", "end_b", branch_label="Soft neg", feedback="Clean あまり + できません."),
                        chat_opt("o3", "はい、泳いでことができます。", "Uses て-form before こと.", "wrong", feedback="Use dictionary form: 泳ぐことができます."),
                    ],
                ),
                "end_a": chat_turn(
                    [chat_msg("ああ、いいですね！", "Oh, great!")],
                    is_end=True,
                    end_summary="You nailed dictionary form + ことができます!",
                ),
                "end_b": chat_turn(
                    [chat_msg("ありがとうございます！", "Thanks!")],
                    is_end=True,
                    end_summary="Smooth skills & club chat!",
                ),
            },
        ),
        _chat(
            "CHAT-N5-70-02",
            "Swapping Hobbies",
            "Lisa asks what your hobby is.",
            "Lisa",
            "L",
            "Friend",
            {
                "t1": chat_turn(
                    [chat_msg("趣味は何ですか。", "What is your hobby?")],
                    prompt="Use nominalization 趣味は [V-dict] ことです:",
                    options=[
                        chat_opt("o1", "趣味は写真を撮ることです。", "My hobby is taking photos.", "correct", "t2_photo", branch_label="Nominalize こと", feedback="Turns a verb phrase into a noun cleanly with こと!"),
                        chat_opt("o2", "趣味は山に登ることです。", "My hobby is climbing mountains.", "correct", "t2_mount", branch_label="Mountain", feedback="Dictionary form 登る + ことです."),
                        chat_opt("o3", "趣味は写真を撮るです。", "Missing こと nominalizer.", "wrong", feedback="A verb cannot go directly before です — add こと: 撮ることです!"),
                    ],
                ),
                "t2_photo": chat_turn(
                    [chat_msg("いいですね！花の写真を撮りますか。", "Nice! Do you take photos of flowers?")],
                    prompt="Yes — especially spring flowers:",
                    options=[
                        chat_opt("o1", "はい、春の花を撮ります。", "Yes, I take photos of spring flowers.", "correct", "end_a", branch_label="Spring", feedback="Natural seasonal phrase."),
                        chat_opt("o2", "はい、秋に山の写真を撮るつもりです。", "Yes, I plan to photograph mountains in autumn.", "correct", "end_b", branch_label="Intent つもり", feedback="Combines hobby + future plan 〜つもりです!"),
                        chat_opt("o3", "はい、撮るつもりではない。", "Plain negative.", "wrong", feedback="Keep polite です register."),
                    ],
                ),
                "t2_mount": chat_turn(
                    [chat_msg("私も散歩が好きです。いつ行きますか。", "I like walking too. When do you go?")],
                    prompt="Say you plan to go next summer:",
                    options=[
                        chat_opt("o1", "夏に行くつもりです。", "I plan to go in summer.", "correct", "end_a", branch_label="つもりです", feedback="Exact intention pattern [V-dict] つもりです."),
                        chat_opt("o2", "春に友達と行くつもりです。", "I plan to go in spring with a friend.", "correct", "end_b", branch_label="Spring + friend", feedback="Natural seasonal plan."),
                        chat_opt("o3", "夏に行きますつもりです。", "Uses ます before つもり.", "wrong", feedback="Use dictionary form: 行くつもりです."),
                    ],
                ),
                "end_a": chat_turn(
                    [chat_msg("ああ、いいですね！", "Oh, nice!")],
                    is_end=True,
                    end_summary="You nailed 趣味は〜ことです!",
                ),
                "end_b": chat_turn(
                    [chat_msg("ありがとうございます！", "Thanks!")],
                    is_end=True,
                    end_summary="Fun hobby swap!",
                ),
            },
        ),
        _chat(
            "CHAT-N5-70-03",
            "Before Eating / Sleeping",
            "Emma asks about your daily habit sequence with 前に.",
            "Emma",
            "E",
            "Roommate",
            {
                "t1": chat_turn(
                    [chat_msg("寝る前に何をしますか。", "What do you do before sleeping?")],
                    prompt="Say you read a book or brush teeth before sleeping:",
                    options=[
                        chat_opt("o1", "寝る前に本を読みます。", "I read a book before sleeping.", "correct", "t2_read", branch_label="V-dict 前に", feedback="Always use dictionary form before 前に!"),
                        chat_opt("o2", "食べる前に手を洗います。", "I wash my hands before eating.", "correct", "t2_wash", branch_label="Wash hands", feedback="Great habit sentence using 前に."),
                        chat_opt("o3", "寝ます前に本を読みます。", "Uses ます before 前に.", "wrong", feedback="Always use dictionary form before 前に: 寝る前に."),
                    ],
                ),
                "t2_read": chat_turn(
                    [chat_msg("それは私が読む本ですか。", "Is that the book I read?"),],
                    prompt="Answer using plain verb noun modification:",
                    options=[
                        chat_opt("o1", "はい、日本語で読む本です。", "Yes, it's a book I read in Japanese.", "correct", "end_a", branch_label="Plain mod", feedback="Clean relative clause before 本."),
                        chat_opt("o2", "いいえ、私が買う本です。", "No, it's a book I'm buying.", "correct", "end_b", branch_label="Different book", feedback="Natural plain verb modifier."),
                        chat_opt("o3", "はい、読みます本です。", "Uses polite ます inside noun modifier.", "wrong", feedback="Use plain dictionary form inside noun modifiers: 読む本."),
                    ],
                ),
                "t2_wash": chat_turn(
                    [chat_msg("日本へ行く前に、漢字を勉強しますか。", "Before going to Japan, will you study kanji?")],
                    prompt="Confirm yes, you plan to study:",
                    options=[
                        chat_opt("o1", "はい、勉強するつもりです。", "Yes, I plan to study.", "correct", "end_a", branch_label="Plan つもり", feedback="Exact dictionary form する + つもりです."),
                        chat_opt("o2", "はい、毎日練習します。", "Yes, I practice every day.", "correct", "end_b", branch_label="Habit", feedback="Clear everyday routine."),
                        chat_opt("o3", "はい、勉強しますつもりです。", "Uses ます before つもり.", "wrong", feedback="Always use する (dictionary form) before つもりです."),
                    ],
                ),
                "end_a": chat_turn(
                    [chat_msg("ああ、いいですね！", "Oh, nice!")],
                    is_end=True,
                    end_summary="You kept dictionary form sharp before 前に, つもり, and nouns!",
                ),
                "end_b": chat_turn(
                    [chat_msg("ありがとうございます！", "Thanks!")],
                    is_end=True,
                    end_summary="Clean habit & plan chat!",
                ),
            },
        ),
        _chat(
            "CHAT-N5-70-04",
            "Changing Seasons",
            "John chats about spring and winter getting warmer/colder.",
            "John",
            "J",
            "Friend",
            {
                "t1": chat_turn(
                    [chat_msg("冬は寒くなりますね。", "It gets cold in winter, doesn't it."),],
                    prompt="Talk about spring getting warm or summer getting hot (〜くなります):",
                    options=[
                        chat_opt("o1", "はい、春は暖かくなります。", "Yes, spring gets warm.", "correct", "t2_spring", branch_label="い→くなります", feedback="Drop い and add くなります for state change!"),
                        chat_opt("o2", "はい、夏は暑くなります。", "Yes, summer gets hot.", "correct", "t2_summer", branch_label="Summer", feedback="Clean い-adj change with なります."),
                        chat_opt("o3", "はい、春は暖かいなります。", "Missing く change.", "wrong", feedback="い-adjectives change い → く before なります."),
                    ],
                ),
                "t2_spring": chat_turn(
                    [chat_msg("静かになりますか。", "Does it get quiet?")],
                    prompt="Use な-adjective change (静かになります / きれいになります):",
                    options=[
                        chat_opt("o1", "はい、町が静かになります。", "Yes, the town becomes quiet.", "correct", "end_a", branch_label="な→になります", feedback="な-adjectives and nouns take に before なります!"),
                        chat_opt("o2", "はい、花もきれいになります。", "Yes, flowers become pretty too.", "correct", "end_b", branch_label="きれい→きれいに", feedback="Remember きれい is a な-adjective → きれいになります!"),
                        chat_opt("o3", "はい、町が静かくなります。", "Treats 静か as い-adj.", "wrong", feedback="静か is a な-adjective — use に: 静かになります."),
                    ],
                ),
                "t2_summer": chat_turn(
                    [chat_msg("夏にどこへ行くつもりですか。", "Where do you plan to go in summer?")],
                    prompt="Say you plan to go to the sea/mountains:",
                    options=[
                        chat_opt("o1", "川へ行くつもりです。", "I plan to go to the river.", "correct", "end_a", branch_label="River", feedback="Clean seasonal intention."),
                        chat_opt("o2", "山に登るつもりです。", "I plan to climb a mountain.", "correct", "end_b", branch_label="Mountain", feedback="Exact dictionary form 登る + つもりです."),
                        chat_opt("o3", "山に登りますつもりです。", "Uses ます before つもり.", "wrong", feedback="Use plain dictionary form 登るつもりです."),
                    ],
                ),
                "end_a": chat_turn(
                    [chat_msg("ああ、いいですね！", "Oh, nice!")],
                    is_end=True,
                    end_summary="You nailed い→くなります and な→になります!",
                ),
                "end_b": chat_turn(
                    [chat_msg("ありがとうございます！", "Thanks!")],
                    is_end=True,
                    end_summary="Great seasonal small talk!",
                ),
            },
        ),
        _chat(
            "CHAT-N5-70-05",
            "Future Plans",
            "Tanaka asks about your plans after university.",
            "Tanaka",
            "T",
            "Friend",
            {
                "t1": chat_turn(
                    [chat_msg("今年、何をするつもりですか。", "What do you plan to do this year?")],
                    prompt="Say you plan to travel to Japan (or work):",
                    options=[
                        chat_opt("o1", "日本へ旅行するつもりです。", "I plan to travel to Japan.", "correct", "t2_jp", branch_label="Travel plan", feedback="Clean dictionary form する + つもりです."),
                        chat_opt("o2", "日本で働くつもりです。", "I plan to work in Japan.", "correct", "t2_work", branch_label="Work plan", feedback="Combines action site で + 働くつもり."),
                        chat_opt("o3", "日本へ旅行しない。", "Plain negative fragment.", "wrong", feedback="Answer your plan politely using 〜つもりです."),
                    ],
                ),
                "t2_jp": chat_turn(
                    [chat_msg("日本語ができますか。", "Can you speak Japanese?")],
                    prompt="Answer modestly using できます:",
                    options=[
                        chat_opt("o1", "はい、少し話すことができます。", "Yes, I can speak a little.", "correct", "end_a", branch_label="V-dict ことが", feedback="Accurate potential structure."),
                        chat_opt("o2", "はい、少しできます。", "Yes, a little.", "correct", "end_b", branch_label="Short", feedback="Natural modest reply."),
                        chat_opt("o3", "はい、少し話しますことができます。", "Uses ます before こと.", "wrong", feedback="Use plain dictionary form 話すことができます."),
                    ],
                ),
                "t2_work": chat_turn(
                    [chat_msg("仕事の前も勉強しますか。", "Will you study before work too?")],
                    prompt="Yes — you plan to read newspapers before work:",
                    options=[
                        chat_opt("o1", "はい、仕事の前に新聞を読みます。", "Yes, I read the newspaper before work.", "correct", "end_a", branch_label="Noun の前に", feedback="Nouns take の before 前に: 仕事の前に!"),
                        chat_opt("o2", "はい、行く前に漢字を練習します。", "Yes, I practice kanji before going.", "correct", "end_b", branch_label="V-dict 前に", feedback="Verbs go directly in dictionary form before 前に."),
                        chat_opt("o3", "はい、仕事前にの読みます。", "Misplaced の.", "wrong", feedback="Use 仕事の前に (Noun + の + 前に)."),
                    ],
                ),
                "end_a": chat_turn(
                    [chat_msg("ああ、いいですね！", "Oh, great!")],
                    is_end=True,
                    end_summary="You handled ことができる, こと, つもり, and 前に!",
                ),
                "end_b": chat_turn(
                    [chat_msg("ありがとうございます！", "Thanks!")],
                    is_end=True,
                    end_summary="Batch 14 complete — ready for the final stretch!",
                ),
            },
        ),
    ]
    return build_conversation_lab_node(
        node_id="N5-NODE-70",
        batch_number=14,
        slug="conversation-milestone-lab-14",
        title="Conversation Lab: Skills, Hobbies & Future Plans",
        display_order=70,
        prerequisites=["N5-NODE-69"],
        pedagogical_focus="5 branching chats synthesizing Nodes 01-69: dictionary form, ことができる, 趣味は〜ことです, 〜つもりです, 〜前に, and 〜なります.",
        grammar_summary={
            "rule_id": "GR-N5-70",
            "name": "Conversation Lab: Skills, Hobbies & Future Plans",
            "syntax_pattern": "[V-dict] ことができる / ことです / つもりです / 前に / [Adj] くなります・になります",
            "explanation": "Zero new vocabulary or kanji. 5 branching chats strictly limited to Nodes 01-69.",
            "particle_mechanics": "Reinforces plain dictionary form across potential, nominalization, intention, and noun modification.",
        },
        chats=chats,
    )


def build_lab_75() -> Dict[str, Any]:
    """N5-NODE-75: Capstone — Full N5 Real-World Fluency (strictly Nodes 01-74)."""
    chats = [
        _chat(
            "CHAT-N5-75-01",
            "Travel Experiences",
            "Maria asks if you've ever climbed Mt. Fuji or been to Japan.",
            "Maria",
            "M",
            "Friend",
            {
                "t1": chat_turn(
                    [chat_msg("富士山に登ったことがありますか。", "Have you ever climbed Mt. Fuji?")],
                    prompt="Answer using 〜たことがあります / ことがありません:",
                    options=[
                        chat_opt("o1", "はい、一度登ったことがあります。", "Yes, I've climbed it once.", "correct", "t2_yes", branch_label="Experience た-form", feedback="Exact pattern [V-た] ことがあります!"),
                        chat_opt("o2", "いいえ、ありません。でも、温泉に入ったことがあります。", "No, I haven't. But I've been to a hot spring.", "correct", "t2_onsen", branch_label="Different exp", feedback="Natural pivot using ったことがある!"),
                        chat_opt("o3", "はい、登るたことがあります。", "Wrong た-form of 登る.", "wrong", feedback="Godan る → った: 登ったことがあります."),
                    ],
                ),
                "t2_yes": chat_turn(
                    [chat_msg("すごいですね！昨日は何をしましたか。", "Awesome! What did you do yesterday?")],
                    prompt="Use 〜たり〜たりします to list sample actions:",
                    options=[
                        chat_opt("o1", "掃除をしたり、洗濯をしたりしました。", "I did things like cleaning and laundry.", "correct", "end_a", branch_label="〜たり〜たり", feedback="Exact tense goes on final しました!"),
                        chat_opt("o2", "本を読んだり、音楽を聞いたりしました。", "I read books, listened to music, etc.", "correct", "end_b", branch_label="Relaxing day", feedback="Nice voiced んだ / いた patterns!"),
                        chat_opt("o3", "掃除をしてり、洗濯をしてり。", "Uses てり instead of たり.", "wrong", feedback="Always build 〜たり from た-form: したり, 読んだり."),
                    ],
                ),
                "t2_onsen": chat_turn(
                    [chat_msg("いいですね！冬と夏とどちらが好きですか。", "Nice! Which do you prefer, winter or summer?")],
                    prompt="Compare two seasons using 〜のほうが or 〜より:",
                    options=[
                        chat_opt("o1", "夏より冬の方が好きです。", "I like winter more than summer.", "correct", "end_a", branch_label="Comparison より", feedback="Exact A より B の方が pattern!"),
                        chat_opt("o2", "どちらも好きです。", "I like both.", "correct", "end_b", branch_label="Both どちらも", feedback="Natural reply meaning 'both'!"),
                        chat_opt("o3", "冬のより夏が好き。", "Unnatural particle cluster のより.", "wrong", feedback="Say 夏より冬の方が好きです."),
                    ],
                ),
                "end_a": chat_turn(
                    [chat_msg("ああ、いいですね！", "Oh, wonderful!")],
                    is_end=True,
                    end_summary="You nailed た-form experience, 〜たり〜たり, and comparisons!",
                ),
                "end_b": chat_turn(
                    [chat_msg("ありがとうございます！", "Thanks!")],
                    is_end=True,
                    end_summary="Natural N5 fluency in action!",
                ),
            },
        ),
        _chat(
            "CHAT-N5-75-02",
            "Invitations & Weekend Plans",
            "Ken invites you to see a movie together.",
            "Ken",
            "K",
            "Friend",
            {
                "t1": chat_turn(
                    [chat_msg("一緒に映画を見ませんか。", "Won't you watch a movie together?")],
                    prompt="Accept enthusiastically with 〜ましょう or suggest an alternative:",
                    options=[
                        chat_opt("o1", "いいですね、見ましょう！", "Sounds great, let's watch it!", "correct", "t2_yes", branch_label="Accept ましょう", feedback="Warm polite acceptance with 〜ましょう!"),
                        chat_opt("o2", "すみません、土曜日は忙しいですが、日曜日はどうですか。", "Sorry, Saturday is busy, how about Sunday?", "correct", "t2_sun", branch_label="Reschedule", feedback="Very natural polite Japanese rescheduling with が!"),
                        chat_opt("o3", "いいえ、見ましょう。", "Contradicts いいえ.", "wrong", feedback="Pair いいですね with 見ましょう."),
                    ],
                ),
                "t2_yes": chat_turn(
                    [chat_msg("重いですか。持ちましょうか。", "Is it heavy? Shall I carry it for you?")],
                    prompt="Accept or decline the offer politely:",
                    options=[
                        chat_opt("o1", "ありがとうございます。お願いします。", "Thank you. Yes, please.", "correct", "end_a", branch_label="Accept help", feedback="Polite way to accept a 〜ましょうか offer."),
                        chat_opt("o2", "いいえ、軽いですから、大丈夫です。", "No, it's light, so I'm fine.", "correct", "end_b", branch_label="Decline politely", feedback="Natural reason using 軽い (light)!"),
                        chat_opt("o3", "はい、持ちません。", "Awkward reply.", "wrong", feedback="Accept with お願いします or decline politely with 大丈夫です."),
                    ],
                ),
                "t2_sun": chat_turn(
                    [chat_msg("日曜日は大丈夫です！何時に会いますか。", "Sunday works! What time shall we meet?")],
                    prompt="Suggest 2:00 PM at Tokyo Station:",
                    options=[
                        chat_opt("o1", "午後二時に東京駅で会いましょう。", "Let's meet at Tokyo Station at 2:00 PM.", "correct", "end_a", branch_label="Let's meet", feedback="Combines time に, place で, and 〜ましょう!"),
                        chat_opt("o2", "二時はどうですか。", "How about 2:00?", "correct", "end_b", branch_label="Soft ask", feedback="Natural suggestion."),
                        chat_opt("o3", "二時で会いましょうか。", "Uses で on clock time.", "wrong", feedback="Always use に for clock time: 二時に."),
                    ],
                ),
                "end_a": chat_turn(
                    [chat_msg("ありがとうございます！", "Thanks!")],
                    is_end=True,
                    end_summary="You handled 〜ませんか, 〜ましょう, and 〜ましょうか naturally!",
                ),
                "end_b": chat_turn(
                    [chat_msg("わかりました！", "Sounds good!")],
                    is_end=True,
                    end_summary="Smooth invitation & scheduling chat!",
                ),
            },
        ),
        _chat(
            "CHAT-N5-75-03",
            "Giving & Receiving Gifts",
            "Lisa asks who gave you that present.",
            "Lisa",
            "L",
            "Friend",
            {
                "t1": chat_turn(
                    [chat_msg("そのプレゼントはきれいですね。", "That present is pretty!")],
                    prompt="Tell Lisa your friend gave it to you (use くれました or もらいました!):",
                    options=[
                        chat_opt("o1", "友達がくれました。", "My friend gave it to me.", "correct", "t2_gave", branch_label="くれる direction", feedback="Use くれる when someone gives something TO YOU!"),
                        chat_opt("o2", "友達にもらいました。", "I received it from my friend.", "correct", "t2_got", branch_label="もらう direction", feedback="Use もらう with に/から when you receive from someone!"),
                        chat_opt("o3", "友達が私にあげました。", "Wrong giving direction.", "wrong", feedback="NEVER use あげる when YOU are the receiver — use くれる or もらう!"),
                    ],
                ),
                "t2_gave": chat_turn(
                    [chat_msg("いいですね！何のプレゼントですか。", "Nice! What kind of present is it?")],
                    prompt="Say you gave flowers to your mother too:",
                    options=[
                        chat_opt("o1", "私は母に花をあげました。", "I gave flowers to my mother.", "correct", "end_a", branch_label="あげる direction", feedback="Exact directionality: I give → someone = あげる!"),
                        chat_opt("o2", "赤い花をもらいました。", "I received red flowers.", "correct", "end_b", branch_label="Red flowers", feedback="Color 赤い + もらいました."),
                        chat_opt("o3", "私は母に花をくれました。", "Wrong direction for 'I gave mom'.", "wrong", feedback="When YOU give to someone else, always use あげる!"),
                    ],
                ),
                "t2_got": chat_turn(
                    [chat_msg("青いシャツですね。昨日見た映画はどうでしたか。", "It's a blue shirt. How was the movie you saw yesterday?")],
                    prompt="Answer using plain past modifier + comparison:",
                    options=[
                        chat_opt("o1", "昨日見た映画は一番よかったです。", "The movie I saw yesterday was the best.", "correct", "end_a", branch_label="Plain past mod", feedback="昨日見た映画 modifies 映画 cleanly + 一番よかった!"),
                        chat_opt("o2", "とても楽しかったです。", "It was very fun.", "correct", "end_b", branch_label="Simple", feedback="Clean past い-adjective."),
                        chat_opt("o3", "昨日見ました映画はよかった。", "Polite verb inside noun mod.", "wrong", feedback="Use plain past た-form before a noun: 見た映画."),
                    ],
                ),
                "end_a": chat_turn(
                    [chat_msg("ああ、いいですね！", "Oh, wonderful!")],
                    is_end=True,
                    end_summary="You nailed あげる / くれる / もらう directionality!",
                ),
                "end_b": chat_turn(
                    [chat_msg("ありがとうございます！", "Thanks!")],
                    is_end=True,
                    end_summary="Natural gift & movie conversation!",
                ),
            },
        ),
        _chat(
            "CHAT-N5-75-04",
            "Comparing Things & Superlatives",
            "Tom asks which season and transport you think are best.",
            "Tom",
            "T",
            "Friend",
            {
                "t1": chat_turn(
                    [chat_msg("季節の中で一番好きなのはどれですか。", "Out of the seasons, which do you like best?")],
                    prompt="Answer with 〜で一番〜です:",
                    options=[
                        chat_opt("o1", "春が一番好きです。", "I like spring the best.", "correct", "t2_trans", branch_label="Superlative", feedback="Exact superlative marker 一番!"),
                        chat_opt("o2", "秋が一番好きです。", "I like autumn the best.", "correct", "t2_aut", branch_label="Autumn", feedback="Clean superlative reply."),
                        chat_opt("o3", "春より一番好きです。", "Mixes より and 一番.", "wrong", feedback="Use より for 2-item comparisons, 一番 for superlatives."),
                    ],
                ),
                "t2_trans": chat_turn(
                    [chat_msg("新幹線とバスとどちらが速いですか。", "Which is faster, bullet train or bus?")],
                    prompt="Say the train is faster than the bus (using より):",
                    options=[
                        chat_opt("o1", "電車はバスより速いです。", "The train is faster than the bus.", "correct", "end_a", branch_label="A は B より", feedback="Exact comparison structure!"),
                        chat_opt("o2", "バスは電車より遅いです。", "The bus is slower than the train.", "correct", "end_b", branch_label="Reverse より", feedback="Accurate comparison using 遅い."),
                        chat_opt("o3", "電車よりバスが速い。", "Factually flipped.", "wrong", feedback="Say 電車はバスより速いです."),
                    ],
                ),
                "t2_aut": chat_turn(
                    [chat_msg("東と西とどちらへ行きますか。", "Will you go east or west?")],
                    prompt="Choose one direction cleanly:",
                    options=[
                        chat_opt("o1", "西へ行きます。", "I'll go west.", "correct", "end_a", branch_label="West", feedback="Clear compass direction."),
                        chat_opt("o2", "南と北も行きます。", "I'll go south and north too.", "correct", "end_b", branch_label="Multi", feedback="Combines compass kanji cleanly."),
                        chat_opt("o3", "東を行きます。", "Uses を instead of へ.", "wrong", feedback="Direction takes へ or に."),
                    ],
                ),
                "end_a": chat_turn(
                    [chat_msg("ああ、そうですね！", "Oh, that's true!")],
                    is_end=True,
                    end_summary="You nailed より comparisons and 一番 superlatives!",
                ),
                "end_b": chat_turn(
                    [chat_msg("ありがとうございます！", "Thanks!")],
                    is_end=True,
                    end_summary="Clean comparison chat!",
                ),
            },
        ),
        _chat(
            "CHAT-N5-75-05",
            "Full N5 Wrap-Up",
            "Emma celebrates finishing N5 with you and chats about future plans.",
            "Emma",
            "E",
            "Study partner",
            {
                "t1": chat_turn(
                    [chat_msg("日本語の勉強は楽しかったですか。", "Was studying Japanese fun?")],
                    prompt="Share your reflection using past tense and future plans:",
                    options=[
                        chat_opt("o1", "はい、とても楽しかったです。これからも勉強するつもりです。", "Yes, it was very fun. I plan to keep studying.", "correct", "t2_plan", branch_label="Reflect + plan", feedback="Combines past い-adj and 〜つもりです seamlessly!"),
                        chat_opt("o2", "少し難しかったですが、よかったです。", "It was a little hard, but it was good.", "correct", "t2_hard", branch_label="Honest reflection", feedback="Natural contrast が + irregular よかった!"),
                        chat_opt("o3", "はい、楽しいでした。", "Invalid い-adj past form.", "wrong", feedback="Always say 楽しかったです!"),
                    ],
                ),
                "t2_plan": chat_turn(
                    [chat_msg("一緒に日本へ旅行しませんか。", "Won't you travel to Japan together?")],
                    prompt="Accept warmly with 〜ましょう:",
                    options=[
                        chat_opt("o1", "はい、行きましょう！温泉に入ったり、美味しい食べ物を食べたりしたいです。", "Yes, let's go! I want to go to hot springs and eat great food.", "correct", "end_a", branch_label="Full capstone", feedback="Amazing N5 capstone sentence combining ましょう + たり〜たり + たい!"),
                        chat_opt("o2", "いいですね、ぜひ行きましょう！", "Sounds great, let's definitely go!", "correct", "end_b", branch_label="Enthusiastic", feedback="Natural invitation acceptance."),
                        chat_opt("o3", "いいえ、行きましょう。", "Contradicts いいえ.", "wrong", feedback="Accept with いいですね / はい."),
                    ],
                ),
                "t2_hard": chat_turn(
                    [chat_msg("これからは何をしたいですか。", "What do you want to do from here?"),],
                    prompt="Share a wish or experience goal:",
                    options=[
                        chat_opt("o1", "日本へ行って、友達に会いたいです。", "I want to go to Japan and meet friends.", "correct", "end_a", branch_label="て-chain + たい", feedback="Clean て-form + に会いたい!"),
                        chat_opt("o2", "日本の本をたくさん読むことができます。", "I can read lots of Japanese books.", "correct", "end_b", branch_label="Potential", feedback="Exact 〜ことができます."),
                        chat_opt("o3", "日本へ行いて、会いたいです。", "Wrong て-form of 行く.", "wrong", feedback="Always use 行って!"),
                    ],
                ),
                "end_a": chat_turn(
                    [chat_msg("ありがとうございます！どうぞよろしくお願いします。", "Thank you! Here's to our journey ahead!")],
                    is_end=True,
                    end_summary="Congratulations! You completed all 15 branching Conversation Labs across JLPT N5!",
                ),
                "end_b": chat_turn(
                    [chat_msg("はい！", "Yes!")],
                    is_end=True,
                    end_summary="Ready for Gateway Exam 05 & the Full JLPT N5 Mock Exam!",
                ),
            },
        ),
    ]
    return build_conversation_lab_node(
        node_id="N5-NODE-75",
        batch_number=15,
        slug="conversation-milestone-lab-15",
        title="Conversation Lab: Full N5 Real-World Fluency",
        display_order=75,
        prerequisites=["N5-NODE-74"],
        pedagogical_focus="Capstone: 5 branching chats synthesizing all of JLPT N5 (Nodes 01-74) including た-form, experience, 〜たり〜たり, comparisons, invitations, and giving/receiving.",
        grammar_summary={
            "rule_id": "GR-N5-75",
            "name": "Conversation Lab: Full N5 Real-World Fluency",
            "syntax_pattern": "[V-た] ことがある / [V-た] り〜たり / より・一番 / 〜ませんか・ましょう / あげる・くれる・もらう",
            "explanation": "Zero new vocabulary or kanji. 5 branching capstone chats strictly limited to Nodes 01-74.",
            "particle_mechanics": "Full integration of all N5 particles, verb forms, adjective tenses, and polite discourse.",
        },
        chats=chats,
    )
