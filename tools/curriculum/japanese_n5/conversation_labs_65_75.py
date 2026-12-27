#!/usr/bin/env python3
"""
Extended branching text-message Conversation Labs 13-15 (N5-NODE-65, 70, 75).

Each lab contains 5 coherent, single-topic conversations of 10-12 interactive
user turns on every valid path, with 3-6 genuine multi-correct branching turns
and 2 distinct endings per conversation.

Strictly scoped to knowledge unlocked in preceding grammar nodes:
  - Lab 65: Nodes 01-64 (plain ない-form, 〜ないでください, obligation vs
            exemption 〜なければなりません / 〜なくてもいいです, reasons
            〜から / 〜ので, polite contrast 〜が).
  - Lab 70: Nodes 01-69 (plain dictionary form & noun modification, potential
            〜ことができます / できます, nominalization 趣味は〜ことです,
            intentions 〜つもりです, 〜前に, state change 〜くなります / 〜になります).
  - Lab 75: Nodes 01-74 (full N5 capstone: た-form, 〜たことがある,
            〜たり〜たりする, comparisons 〜より / どちらが / 一番, invitations
            〜ませんか / 〜ましょう / 〜ましょうか, giving/receiving
            あげる / くれる / もらう).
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


def build_lab_65() -> Dict[str, Any]:
    """N5-NODE-65: Health, Rules & Making Excuses (strictly Nodes 01-64)."""
    chats = [
        # ------------------------------------------------------------------
        # CHAT-N5-65-01: Clinic Visit & Check-In (11 turns, 2 endings)
        # ------------------------------------------------------------------
        _chat(
            "CHAT-N5-65-01",
            "Clinic Visit & Check-In",
            "You are not feeling well and message the clinic from check-in through medicine rules and your follow-up visit.",
            "Tanaka-san",
            "院",
            "Clinic staff",
            {
                "t1": chat_turn(
                    [chat_msg("こんにちは。今日はどうしましたか。", "Hello. What is wrong today?")],
                    prompt="Greet and explain your symptoms using ので or から:",
                    options=[
                        chat_opt("o1", "頭が痛いので、病院に来ました。", "Because my head hurts, I came to the hospital.", "correct", "t2_head", branch_label="Headache (ので)", feedback="Clean polite reason using ので!"),
                        chat_opt("o2", "ねつがあって、かぜですから、来ました。", "Because I have a fever and a cold, I came.", "correct", "t2_fever", branch_label="Fever/cold (から)", feedback="Natural symptom chaining with て-form + から."),
                        chat_opt("o3", "頭を痛いですから、来ました。", "Because my head hurts, I came. (incorrect particle)", "wrong", feedback="Sensations like 痛い take が, not を: 頭が痛いです."),
                    ],
                ),
                "t2_head": chat_turn(
                    [chat_msg("それはたいへんですね。いつから頭が痛いですか。", "That sounds tough. Since when has your head hurt?")],
                    prompt="Say since yesterday or this morning:",
                    options=[
                        chat_opt("o1", "昨日からです。", "Since yesterday.", "correct", "t3_card", branch_label="Since yesterday", feedback="Crisp, natural reply with から!"),
                        chat_opt("o2", "今朝から頭が痛いです。", "My head has hurt since this morning.", "correct", "t3_card", branch_label="Since morning", feedback="Accurate starting point with から."),
                        chat_opt("o3", "昨日まで頭が痛いです。", "Until yesterday my head hurts. (wrong particle)", "wrong", feedback="Use から for a starting point ('since'): 昨日からです."),
                    ],
                ),
                "t2_fever": chat_turn(
                    [chat_msg("ねつがありますか。いつからですか。", "You have a fever? Since when?")],
                    prompt="Say since last night:",
                    options=[
                        chat_opt("o1", "昨日の夜からです。", "Since last night.", "correct", "t3_card", branch_label="Last night", feedback="Natural possessive の + から!"),
                        chat_opt("o2", "昨日の夜からねつがあります。", "I've had a fever since last night.", "correct", "t3_card", branch_label="Full sentence", feedback="Clear symptom sentence with から."),
                        chat_opt("o3", "昨日の夜にからです。", "From at last night. (extra particle)", "wrong", feedback="Do not put に before から: 昨日の夜からです."),
                    ],
                ),
                "t3_card": chat_turn(
                    [chat_msg("分かりました。カードと名前を書いてください。", "Understood. Please write your name and show your card.")],
                    prompt="Check whether you must take off your shoes or turn off your phone:",
                    options=[
                        chat_opt("o1", "ここで靴をぬがなければなりませんか。", "Do I have to take off my shoes here?", "correct", "t4_shoes", branch_label="Ask shoes rule", feedback="Exact obligation question using ぬぐ → ぬがない → ぬがなければなりませんか!"),
                        chat_opt("o2", "スマホをけさなければなりませんか。", "Do I have to turn off my phone?", "correct", "t4_phone", branch_label="Ask phone rule", feedback="Clean Godan す → さ stem: けさなければなりませんか!"),
                        chat_opt("o3", "ここで靴をぬぎなければなりませんか。", "Wrong stem before なければ.", "wrong", feedback="Build なければ from the ない-form stem (a-row): ぬがない → ぬがなければ."),
                    ],
                ),
                "t4_shoes": chat_turn(
                    [chat_msg("いいえ、ここで靴をぬがなくてもいいです。でも、中は静かにしてください。", "No, you don't have to take off your shoes here. Please be quiet inside, though.")],
                    prompt="Acknowledge politely and confirm you won't use your phone:",
                    options=[
                        chat_opt("o1", "分かりました。ここで電話は使いません。", "Got it. I won't use the phone here.", "correct", "t5_wait", branch_label="Won't use phone", feedback="Clear polite negative 使いません!"),
                        chat_opt("o2", "はい、分かりました。心配しないでください。", "Yes, understood. Please don't worry.", "correct", "t5_wait", branch_label="Don't worry", feedback="Clean negative request with 〜ないでください!"),
                        chat_opt("o3", "分かりました。電話は使うないでください。", "Wrong conjugation before ないでください.", "wrong", feedback="Godan う shifts to わ before ない: 使わないでください (or simply 使いません)."),
                    ],
                ),
                "t4_phone": chat_turn(
                    [chat_msg("いいえ、けさなくてもいいです。でも、ここで話さないでください。", "No, you don't have to turn it off. Please don't talk on it here, though.")],
                    prompt="Confirm politely:",
                    options=[
                        chat_opt("o1", "はい、分かりました。話しません。", "Yes, understood. I won't talk on it.", "correct", "t5_wait", branch_label="Confirm quiet", feedback="Matches the 〜ないでください request naturally."),
                        chat_opt("o2", "はい、大丈夫です。静かに待ちます。", "Yes, all right. I'll wait quietly.", "correct", "t5_wait", branch_label="Wait quietly", feedback="Clean adverbial 静かに + 待ちます!"),
                        chat_opt("o3", "はい、話してはいけませんです。", "Incorrect politeness ending.", "wrong", feedback="Never add です after いけません. Reply with 話しません or 静かに待ちます."),
                    ],
                ),
                "t5_wait": chat_turn(
                    [chat_msg("はい、あの白い椅子に座って待ってください。ここは禁煙ですから、タバコをすわないでください。", "Yes, please sit on that white chair and wait. It's non-smoking here, so please don't smoke.")],
                    prompt="Say okay and note that you don't smoke anyway:",
                    options=[
                        chat_opt("o1", "はい。私はタバコをすいませんから、大丈夫です。", "Yes. I don't smoke, so it's fine.", "correct", "t6_med", branch_label="Don't smoke", feedback="Natural reason から with negative すいません!"),
                        chat_opt("o2", "分かりました。ありがとうございます。", "Understood. Thank you.", "correct", "t6_med", branch_label="Polite thanks", feedback="Warm, concise clinic reply."),
                        chat_opt("o3", "はい、すわないでいいです。", "Mixes ないで and いいです.", "wrong", feedback="Use すいませんから大丈夫です for yourself, or 〜なくてもいいです for exemption."),
                    ],
                ),
                "t6_med": chat_turn(
                    [chat_msg("はい。この薬を毎日三回飲んでください。", "All right. Please take this medicine three times a day.")],
                    prompt="Check whether you must take it after eating:",
                    options=[
                        chat_opt("o1", "ご飯の後で飲まなければなりませんか。", "Do I have to take it after meals?", "correct", "t7_food", branch_label="Ask meal timing", feedback="Clean 飲む → 飲まない → 飲まなければなりませんか!"),
                        chat_opt("o2", "朝、昼、夜に飲まなければなりませんか。", "Do I have to take it morning, noon, and night?", "correct", "t7_food", branch_label="Ask 3 times", feedback="Clear time-of-day check with obligation form."),
                        chat_opt("o3", "ご飯の後で飲みなければなりませんか。", "Uses ます stem before なければ.", "wrong", feedback="Shift 飲み to the ない-form stem 飲ま: 飲まなければなりませんか."),
                    ],
                ),
                "t7_food": chat_turn(
                    [chat_msg("はい、食べてから飲んでください。今日は冷たい飲み物を飲まないでください。", "Yes, please take it after eating. Today, please don't drink cold drinks.")],
                    prompt="Ask if you must stay home and rest today:",
                    options=[
                        chat_opt("o1", "今日は出かけないで、家で休まなければなりませんか。", "Should I stay inside and rest at home today?", "correct", "t8_rest", branch_label="Stay home rule", feedback="Clean 〜ないで + 休まなければなりませんか!"),
                        chat_opt("o2", "今日は仕事がありますが、出かけなくてもいいですか。", "I have work today, though. Is it all right if I don't go out?", "correct", "t8_work", branch_label="Work contrast (が)", feedback="Great polite contrast が + 〜なくてもいいですか!"),
                        chat_opt("o3", "今日は出かけなくて、休まなければなりません。", "Wrong connective form for 'without going out'.", "wrong", feedback="To say 'without doing' / 'stay inside and', use 〜ないで: 出かけないで、家で休まなければなりませんか."),
                    ],
                ),
                "t8_rest": chat_turn(
                    [chat_msg("はい、ねつがありますから、今日は出かけないでください。明日は仕事に行ってもいいですが、むりはしないでください。", "Yes, because you have a fever, please don't go out today. You may go to work tomorrow, but please don't overdo it.")],
                    prompt="Reassure the staff you won't go out today:",
                    options=[
                        chat_opt("o1", "分かりました。今日は出かけません。", "Got it. I won't go out today.", "correct", "t9_pay", branch_label="Won't go out", feedback="Direct, reassuring negative reply!"),
                        chat_opt("o2", "はい、薬を飲んで、ゆっくり寝ます。", "Yes, I'll take the medicine and sleep well.", "correct", "t9_pay", branch_label="Rest plan", feedback="Smooth て-form chaining!"),
                        chat_opt("o3", "はい、出かけなくてもいいです。", "Misplaced exemption pattern.", "wrong", feedback="Respond about your own action: 今日は出かけません / 家で休みます."),
                    ],
                ),
                "t8_work": chat_turn(
                    [chat_msg("いいえ、今日は休んでください。病気ですから、会社に行かなくてもいいです。", "No, please rest today. Because you are sick, you don't have to go to the company.")],
                    prompt="Agree and say you will contact your company:",
                    options=[
                        chat_opt("o1", "分かりました。会社にれんらくします。", "Got it. I will contact my company.", "correct", "t9_pay", branch_label="Contact company", feedback="Natural follow-up action using れんらくします!"),
                        chat_opt("o2", "はい、今日は仕事を休みます。", "Yes, I will take off work today.", "correct", "t9_pay", branch_label="Take day off", feedback="Clean, natural Japanese phrasing."),
                        chat_opt("o3", "はい、会社に行かないでください。", "Tells the clinic not to go to your company.", "wrong", feedback="State your own plan: 仕事を休みます or 会社にれんらくします."),
                    ],
                ),
                "t9_pay": chat_turn(
                    [chat_msg("今、薬を払わなければなりません。カードも使えますよ。", "Now you have to pay for the medicine. You can use a card too.")],
                    prompt="Ask how much it is and say how you'll pay:",
                    options=[
                        chat_opt("o1", "いくらですか。カードで払います。", "How much is it? I'll pay by card.", "correct", "t10_next", branch_label="Pay by card", feedback="Instrumental で with カード + 払います!"),
                        chat_opt("o2", "いくらですか。今、お金で払います。", "How much is it? I'll pay in cash now.", "correct", "t10_next", branch_label="Pay cash", feedback="Clear price check + payment method!"),
                        chat_opt("o3", "いくらですか。カードで払あなければなりません。", "Wrong vowel shift for 払う.", "wrong", feedback="Verbs ending in う shift to わ before ない: 払います / 払わなければなりません."),
                    ],
                ),
                "t10_next": chat_turn(
                    [chat_msg("二千円です。ありがとうございます。ほかに質問はありますか。", "It's 2,000 yen. Thank you. Do you have any other questions?")],
                    prompt="Ask whether you must come back tomorrow or Friday:",
                    options=[
                        chat_opt("o1", "明日も来なければなりませんか。", "Do I have to come tomorrow too?", "correct", "t11_close_a", branch_label="Ask tomorrow", feedback="Irregular 来る → こない → こなければなりませんか!"),
                        chat_opt("o2", "金曜日に来なくてもいいですか。", "Is it okay if I don't come on Friday?", "correct", "t11_close_b", branch_label="Ask Friday", feedback="Clean non-obligation question with 来なくてもいいですか!"),
                        chat_opt("o3", "いいえ、私は明日も来なければなりませんか。", "Contradictory いいえ before a question.", "wrong", feedback="Remove いいえ before asking your question: 明日も来なければなりませんか."),
                    ],
                ),
                "t11_close_a": chat_turn(
                    [chat_msg("いいえ、明日は来なくてもいいです。ねつがまだ高い時は、金曜日に来てください。", "No, you don't have to come tomorrow. If your fever is still high, please come on Friday.")],
                    prompt="Thank the staff and say goodbye:",
                    options=[
                        chat_opt("o1", "分かりました。ありがとうございます。", "Understood. Thank you.", "correct", "end_rest", branch_label="Warm thanks", feedback="Clean, polite clinic closing!"),
                        chat_opt("o2", "はい、薬を忘れません。ありがとうございます。", "Yes, I won't forget the medicine. Thank you.", "correct", "end_rest", branch_label="Won't forget", feedback="Reinforces 忘れる in polite negative!"),
                        chat_opt("o3", "いいえ、忘れらないでください。", "Wrong conjugation of 忘れる.", "wrong", feedback="忘れる is Ichidan: 忘れません or 忘れないでください."),
                    ],
                ),
                "t11_close_b": chat_turn(
                    [chat_msg("はい、元気な時は、金曜日は来なくてもいいですよ。", "Yes, when you are feeling better, you don't have to come on Friday.")],
                    prompt="Thank them warmly:",
                    options=[
                        chat_opt("o1", "ありがとうございます。家でゆっくり休みます。", "Thank you. I'll rest well at home.", "correct", "end_followup", branch_label="Rest at home", feedback="Natural polite wrap-up!"),
                        chat_opt("o2", "分かりました。どうもありがとうございます。", "Understood. Thank you very much.", "correct", "end_followup", branch_label="Short polite", feedback="Respectful closing phrase."),
                        chat_opt("o3", "はい、薬を飲まなければ。", "Incomplete sentence.", "wrong", feedback="Complete your polite reply with ありがとうございます."),
                    ],
                ),
                "end_rest": chat_turn(
                    [chat_msg("お大事にしてください。しつれいします。", "Please take care of yourself. Goodbye.")],
                    is_end=True,
                    end_summary="You completed a full clinic visit using ので/から, 〜ないでください, 〜なければなりません, and 〜なくてもいいです!",
                ),
                "end_followup": chat_turn(
                    [chat_msg("はい、お大事に！", "Yes, take care!")],
                    is_end=True,
                    end_summary="Great job confirming exemption rules and closing politely!",
                ),
            },
        ),
        # ------------------------------------------------------------------
        # CHAT-N5-65-02: Pre-Trip Checklist & Reminders (11 turns, 2 endings)
        # ------------------------------------------------------------------
        _chat(
            "CHAT-N5-65-02",
            "Pre-Trip Checklist & Reminders",
            "You and Emma are double-checking documents, packing rules, train timing, and hotel policies before tomorrow's trip.",
            "Emma",
            "E",
            "Travel partner",
            {
                "t1": chat_turn(
                    [chat_msg("明日の旅行、楽しみですね。パスポートを忘れないでください。", "I'm excited for tomorrow's trip! Please don't forget your passport.")],
                    prompt="Reassure Emma you already have it and remind her too:",
                    options=[
                        chat_opt("o1", "はい、もう鞄の中にあります。エマさんも忘れないでください。", "Yes, it's already in my bag. Don't forget yours either, Emma.", "correct", "t2_pack", branch_label="Already packed", feedback="Clean location + polite negative reminder 〜ないでください!"),
                        chat_opt("o2", "心配しないでください。机の上に置いています。", "Please don't worry. I have it on my desk.", "correct", "t2_pack", branch_label="On desk", feedback="Natural use of 心配しないでください + resultant state 置いています!"),
                        chat_opt("o3", "はい、忘れらないでください。", "Wrong conjugation of 忘れる.", "wrong", feedback="忘れる is Ichidan: drop る and add ないでください → 忘れないでください."),
                    ],
                ),
                "t2_pack": chat_turn(
                    [chat_msg("ありがとうございます。紙のチケットも持たなければなりませんか。", "Thanks. Do we have to carry paper tickets too?")],
                    prompt="Say either yes (must bring) or no (phone is enough):",
                    options=[
                        chat_opt("o1", "いいえ、スマホにあるので、紙は持たなくてもいいです。", "No, it's on our phones, so we don't have to bring paper.", "correct", "t3_phone", branch_label="Phone ticket", feedback="Clean reason ので + exemption 〜なくてもいいです!"),
                        chat_opt("o2", "はい、スマホが危ないですから、紙も持たなければなりません。", "Yes, in case our phones have trouble, we must bring paper too.", "correct", "t3_paper", branch_label="Bring paper", feedback="Solid reason から + 持つ → 持たなければなりません!"),
                        chat_opt("o3", "いいえ、持ちなくてもいいです。", "Uses ます stem before なくても.", "wrong", feedback="Godan つ shifts to た before ない: 持たなくてもいいです."),
                    ],
                ),
                "t3_phone": chat_turn(
                    [chat_msg("ああ、便利ですね！でも、スマホをなくさないでくださいね。", "Oh, convenient! Just don't lose your phone, okay?")],
                    prompt="Promise not to lose it and mention bringing a camera too:",
                    options=[
                        chat_opt("o1", "はい、なくしません。カメラも持って行きます。", "Yes, I won't lose it. I'll bring my camera too.", "correct", "t4_clothes", branch_label="Won't lose it", feedback="Polite negative なくしません + 持って行きます!"),
                        chat_opt("o2", "心配しないでください。鞄の中に入れています。", "Don't worry. I keep it inside my bag.", "correct", "t4_clothes", branch_label="In bag", feedback="Natural reassurance!"),
                        chat_opt("o3", "はい、なくさないでいます。", "Unnatural progressive for a promise.", "wrong", feedback="Use plain polite negative: なくしません."),
                    ],
                ),
                "t3_paper": chat_turn(
                    [chat_msg("分かりました。鞄の中に入れて、なくさないでください。", "Got it. Put it inside your bag and don't lose it.")],
                    prompt="Confirm and ask if Emma has her card:",
                    options=[
                        chat_opt("o1", "はい、分かりました。カードも忘れていませんか。", "Yes, got it. You haven't forgotten your card either, right?", "correct", "t4_clothes", branch_label="Check card", feedback="Natural caring follow-up!"),
                        chat_opt("o2", "はい、もう入れています。お金も持っています。", "Yes, it's already inside. I have money too.", "correct", "t4_clothes", branch_label="Have cash", feedback="Clear resultant state 入れています!"),
                        chat_opt("o3", "はい、鞄をなくします。", "Says you will lose your bag.", "wrong", feedback="Use negative: なくしません."),
                    ],
                ),
                "t4_clothes": chat_turn(
                    [chat_msg("明日は寒いので、コートも持って行きますか。", "It's cold tomorrow, so will you bring a coat too?")],
                    prompt="Answer about clothes and rain gear using ので or から:",
                    options=[
                        chat_opt("o1", "寒いので、コートと靴を持って行きます。", "Because it's cold, I'll bring a coat and shoes.", "correct", "t5_med", branch_label="Bring coat", feedback="Clean reason ので + 持って行きます!"),
                        chat_opt("o2", "雨ですから、傘も忘れないでください。", "Because it's going to rain, don't forget an umbrella either.", "correct", "t5_med", branch_label="Rain reminder", feedback="Clean reason から + 〜ないでください!"),
                        chat_opt("o3", "寒いから、コートを持たないでください。", "Tells Emma not to bring a coat because it's cold.", "wrong", feedback="Logically backwards: bring a coat when it's cold (持って行きます)."),
                    ],
                ),
                "t5_med": chat_turn(
                    [chat_msg("ああ、いいですね。私は少しかぜなので、薬を持って行かなければなりません。", "Oh, good idea. I have a bit of a cold, so I must bring medicine.")],
                    prompt="Express concern and remind her to rest:",
                    options=[
                        chat_opt("o1", "大丈夫ですか。今日は遅くまで起きないで、早く寝てください。", "Are you okay? Don't stay up late today; please sleep early.", "correct", "t6_train", branch_label="Sleep early", feedback="Great combination of 〜ないで and 〜てください!"),
                        chat_opt("o2", "心配ですね。心配しないでください。私も薬を持っています。", "That's concerning. Please don't worry; I have medicine too.", "correct", "t6_train", branch_label="Have medicine", feedback="Warm reassurance with 〜ないでください!"),
                        chat_opt("o3", "薬を飲まないで、早く寝てください。", "Tells her not to take medicine.", "wrong", feedback="Encourage her to take medicine and rest: 薬を飲んで、早く寝てください."),
                    ],
                ),
                "t6_train": chat_turn(
                    [chat_msg("ありがとうございます。明日、何時の電車にのらなければなりませんか。", "Thank you. What time train do we have to take tomorrow?")],
                    prompt="Suggest a train time (early morning vs relaxed):",
                    options=[
                        chat_opt("o1", "午前七時の電車にのらなければなりません。", "We have to catch the 7:00 AM train.", "correct", "t7_early", branch_label="Early 7:00 AM", feedback="Exact obligation form のる → のらない → のらなければなりません!"),
                        chat_opt("o2", "九時の電車でもいいですから、急がなくてもいいです。", "The 9:00 train is fine too, so we don't have to rush.", "correct", "t7_relaxed", branch_label="Relaxed 9:00 AM", feedback="Clean reason から + 急ぐ → 急がなくてもいいです!"),
                        chat_opt("o3", "七時の電車にのりますなければなりません。", "Uses ます before なければ.", "wrong", feedback="Shift り to ら: のらなければなりません."),
                    ],
                ),
                "t7_early": chat_turn(
                    [chat_msg("七時は早いですね。朝ご飯は駅で買いますか。", "7:00 is early! Shall we buy breakfast at the station?")],
                    prompt="Agree and explain why with ので or が:",
                    options=[
                        chat_opt("o1", "はい、時間がないので、駅のコンビニでパンを買います。", "Yes, because we don't have time, we'll buy bread at the station store.", "correct", "t8_hotel", branch_label="Buy at station", feedback="Clean plain negative ある → ない + ので!"),
                        chat_opt("o2", "はい、朝ご飯は食べなくてもいいですが、コーヒーを飲みます。", "We don't have to eat breakfast, though I'll drink coffee.", "correct", "t8_hotel", branch_label="Just coffee", feedback="Natural contrast が + exemption!"),
                        chat_opt("o3", "はい、時間がないで、買います。", "Invalid particle after ない.", "wrong", feedback="Use ので or から for reasons: 時間がないので."),
                    ],
                ),
                "t7_relaxed": chat_turn(
                    [chat_msg("よかった！じゃあ、家で朝ご飯を食べてから行きますね。", "Great! Then I'll eat breakfast at home before going.")],
                    prompt="Confirm and remind her not to forget the hotel address:",
                    options=[
                        chat_opt("o1", "はい、ゆっくり食べてください。ホテルの住所を忘れないでください。", "Yes, please eat slowly. Don't forget the hotel address.", "correct", "t8_hotel", branch_label="Hotel address", feedback="Natural warm reminder with 〜ないでください!"),
                        chat_opt("o2", "いいですね。私も家で食べてから、駅へ行きます。", "Nice. I'll also eat at home and go to the station.", "correct", "t8_hotel", branch_label="Eat at home", feedback="Clean sequence with てから!"),
                        chat_opt("o3", "はい、ホテルの住所を忘れますください。", "Uses ます before ください.", "wrong", feedback="Use ない-form before でください: 忘れないでください."),
                    ],
                ),
                "t8_hotel": chat_turn(
                    [chat_msg("ところで、ホテルでお金を払わなければなりませんか。", "By the way, do we have to pay money at the hotel?")],
                    prompt="Confirm whether you must pay there or already paid:",
                    options=[
                        chat_opt("o1", "はい、ホテルでカードで払わなければなりません。", "Yes, we have to pay by card at the hotel.", "correct", "t9_rules", branch_label="Must pay (払う)", feedback="Key Godan う → わ shift: 払わない → 払わなければなりません!"),
                        chat_opt("o2", "いいえ、もう払いましたから、払わなくてもいいです。", "No, we already paid, so we don't have to pay.", "correct", "t9_rules", branch_label="Already paid", feedback="Clean polite past + から + exemption!"),
                        chat_opt("o3", "はい、払あなければなりません。", "Wrong vowel shift for 払う.", "wrong", feedback="Verbs ending in う become わ (never あ): 払わなければなりません."),
                    ],
                ),
                "t9_rules": chat_turn(
                    [chat_msg("分かりました。ホテルの部屋でタバコをすってはいけませんか。", "Got it. Must we not smoke in the hotel room?")],
                    prompt="Confirm the hotel rules clearly:",
                    options=[
                        chat_opt("o1", "はい、禁煙ですから、部屋ですってはいけません。", "Yes, it's non-smoking, so you must not smoke in the room.", "correct", "t10_meet", branch_label="No smoking", feedback="Clean reason から + prohibition 〜てはいけません!"),
                        chat_opt("o2", "はい、部屋ですわないでください。あと、鍵をなくさないでください。", "Yes, please don't smoke in the room. Also, don't lose the key.", "correct", "t10_meet", branch_label="Key reminder", feedback="Stacks two natural 〜ないでください reminders!"),
                        chat_opt("o3", "はい、部屋ですわなくてもいいです。", "Means 'don't have to smoke' instead of 'must not'.", "wrong", feedback="Use てはいけません or ないでください for rules prohibiting smoking."),
                    ],
                ),
                "t10_meet": chat_turn(
                    [chat_msg("分かりました。明日、駅のどこで会いますか。", "Got it. Where at the station shall we meet tomorrow?")],
                    prompt="Pick the exact meeting spot and remind her not to be late:",
                    options=[
                        chat_opt("o1", "駅の前で会います。遅れないでください。", "Let's meet in front of the station. Please don't be late.", "correct", "t11_bye_early", branch_label="Station front", feedback="Clean spatial 前で + 遅れないでください!"),
                        chat_opt("o2", "駅のカフェの前で会います。着きますから、れんらくします。", "We'll meet in front of the station cafe. I'll message you when I get there.", "correct", "t11_bye_relaxed", branch_label="Station cafe", feedback="Natural meeting spot + polite future action!"),
                        chat_opt("o3", "駅の前で会いません。", "Says you will not meet.", "wrong", feedback="Use affirmative 会います!"),
                    ],
                ),
                "t11_bye_early": chat_turn(
                    [chat_msg("はい！遅れません。今夜、早く寝ます。", "Yes! I won't be late. I'll sleep early tonight.")],
                    prompt="Wish her good rest and say see you tomorrow:",
                    options=[
                        chat_opt("o1", "はい、おやすみなさい。また明日。", "Yes, good night. See you tomorrow.", "correct", "end_early", branch_label="Good night", feedback="Warm, natural closing!"),
                        chat_opt("o2", "はい、薬を忘れないでください。おやすみなさい。", "Yes, don't forget your medicine. Good night.", "correct", "end_early", branch_label="Final reminder", feedback="Ties back nicely to Emma's cold!"),
                        chat_opt("o3", "はい、早く寝らないでください。", "Wrong conjugation and opposite meaning.", "wrong", feedback="Say おやすみなさい or ゆっくり休んでください."),
                    ],
                ),
                "t11_bye_relaxed": chat_turn(
                    [chat_msg("ありがとうございます！とても楽しみです。", "Thanks! I'm really looking forward to it.")],
                    prompt="Close the chat warmly:",
                    options=[
                        chat_opt("o1", "私も楽しみです。また明日。", "Me too! See you tomorrow.", "correct", "end_relaxed", branch_label="Excited", feedback="Warm sign-off!"),
                        chat_opt("o2", "はい、では明日れんらくします。", "Yes, I'll message you tomorrow then.", "correct", "end_relaxed", branch_label="Message tomorrow", feedback="Natural polite wrap-up."),
                        chat_opt("o3", "はい、明日は行きません。", "Cancels the trip!", "wrong", feedback="Keep it enthusiastic: また明日!"),
                    ],
                ),
                "end_early": chat_turn(
                    [chat_msg("はい！明日、駅の前で会いますね。", "Yes! See you in front of the station tomorrow.")],
                    is_end=True,
                    end_summary="You nailed trip reminders using 〜ないでください, 払わなければ, and 〜なくてもいい!",
                ),
                "end_relaxed": chat_turn(
                    [chat_msg("はい、おやすみなさい！", "Yes, good night!")],
                    is_end=True,
                    end_summary="Smooth pre-trip planning with zero untaught grammar!",
                ),
            },
        ),
        # ------------------------------------------------------------------
        # CHAT-N5-65-03: Running Late & Homework Deadline (11 turns, 2 endings)
        # ------------------------------------------------------------------
        _chat(
            "CHAT-N5-65-03",
            "Running Late & Homework Deadline",
            "You are running late for class and texting Ken about your excuse, the homework deadline, and borrowing notes.",
            "Ken",
            "K",
            "Classmate",
            {
                "t1": chat_turn(
                    [chat_msg("今、どこにいますか。もうクラスがはじまりますよ。", "Where are you right now? Class is starting soon!")],
                    prompt="Apologize and explain why you're late using ので or から:",
                    options=[
                        chat_opt("o1", "すみません、電車が遅れているので、遅れます。", "Sorry, because the train is delayed, I'll be late.", "correct", "t2_train", branch_label="Train delay (ので)", feedback="Classic polite excuse with 〜ているので!"),
                        chat_opt("o2", "すみません、朝、遅く起きましたから、遅れます。", "Sorry, because I woke up late this morning, I'll be late.", "correct", "t2_sleep", branch_label="Overslept (から)", feedback="Honest excuse using から cleanly!"),
                        chat_opt("o3", "すみません、電車が遅れるが、遅れます。", "Uses contrast が instead of reason.", "wrong", feedback="A cause needs ので or から, not が: 遅れているので."),
                    ],
                ),
                "t2_train": chat_turn(
                    [chat_msg("そうですか。あとどのくらいかかりますか。", "I see. How much longer will it take?")],
                    prompt="Say how many minutes from here:",
                    options=[
                        chat_opt("o1", "あと十分ぐらいかかります。", "It will take about ten more minutes.", "correct", "t3_teach", branch_label="10 min", feedback="Natural duration with かかります!"),
                        chat_opt("o2", "駅から大学まで十五分ぐらいかかります。", "From the station to university it takes about 15 minutes.", "correct", "t3_teach", branch_label="15 min", feedback="Clear origin-terminus から〜まで!"),
                        chat_opt("o3", "あと十分でかかります。", "Extra で before かかります.", "wrong", feedback="Do not put で after a duration before かかります: 十分かかります."),
                    ],
                ),
                "t2_sleep": chat_turn(
                    [chat_msg("朝、忙しいですね。今、バスですか。電車ですか。", "Busy morning! Are you on the bus or train right now?")],
                    prompt="Tell Ken your transport:",
                    options=[
                        chat_opt("o1", "今、電車にのっています。", "I'm on the train right now.", "correct", "t3_teach", branch_label="On train", feedback="Accurate resultant state のっています!"),
                        chat_opt("o2", "バスは遅いので、歩いて行っています。", "The bus is slow, so I'm walking there.", "correct", "t3_teach", branch_label="Walking", feedback="Natural reason ので + 歩いて!"),
                        chat_opt("o3", "今、電車でのっています。", "Uses で instead of に with のる.", "wrong", feedback="のる takes に: 電車にのっています."),
                    ],
                ),
                "t3_teach": chat_turn(
                    [chat_msg("分かりました。先生に何と言いますか。", "Got it. What should I tell the teacher?")],
                    prompt="Ask Ken to tell the teacher your excuse politely:",
                    options=[
                        chat_opt("o1", "「十分遅れます」と言ってください。", "Please say, 'I will be ten minutes late.'", "correct", "t4_hw", branch_label="Quote + 言ってください", feedback="Clean quotation と + 言ってください!"),
                        chat_opt("o2", "心配しないでください、と言ってください。", "Please say not to worry.", "correct", "t4_hw", branch_label="Don't worry", feedback="Polite message relay with 〜ないでください!"),
                        chat_opt("o3", "「遅れます」と言いってください。", "Wrong て-form of 言う.", "wrong", feedback="言う is Godan う → って: 言ってください."),
                    ],
                ),
                "t4_hw": chat_turn(
                    [chat_msg("はい、言いますよ。ところで、今日の宿題、持っていますか。", "Yes, I'll tell them. By the way, do you have today's homework?")],
                    prompt="Confess you forgot it at home or haven't finished yet:",
                    options=[
                        chat_opt("o1", "すみません、家に忘れました。", "Sorry, I forgot it at home.", "correct", "t5_forgot", branch_label="Forgot at home", feedback="Accurate location に with 忘れる!"),
                        chat_opt("o2", "少し忙しいですが、まだ終わっていません。", "I've been a bit busy, and it's not finished yet.", "correct", "t5_unfin", branch_label="Not finished", feedback="Natural polite contrast が + resultant negative 終わっていません!"),
                        chat_opt("o3", "いいえ、宿題を忘れないでください。", "Tells Ken not to forget homework.", "wrong", feedback="Report what happened to yours: 家に忘れました."),
                    ],
                ),
                "t5_forgot": chat_turn(
                    [chat_msg("えっ、本当ですか。今日出さなければなりませんか。", "Oh, really? Do you have to turn it in today?")],
                    prompt="Say whether it must be turned in today or ask for an exemption:",
                    options=[
                        chat_opt("o1", "分かりませんが、今日出さなければなりません。", "I'm not sure, though I think I must turn it in today.", "correct", "t6_rule", branch_label="Must turn in today", feedback="Clean contrast が + 出す → 出さない → 出さなければなりません!"),
                        chat_opt("o2", "今日出さなくてもいいですか。先生に聞いてください。", "Is it okay not to turn it in today? Please ask the teacher.", "correct", "t6_ask", branch_label="Ask exemption", feedback="Exact exemption question 〜なくてもいいですか!"),
                        chat_opt("o3", "今日出しなければなりません。", "Uses ます stem before なければ.", "wrong", feedback="Godan す shifts to さ: 出さなければなりません."),
                    ],
                ),
                "t5_unfin": chat_turn(
                    [chat_msg("まだですか。先生はこまりませんか。", "Not yet? Won't the teacher be troubled?")],
                    prompt="Explain you will finish after class and turn it in:",
                    options=[
                        chat_opt("o1", "クラスの後に終わりますから、今日出します。", "It'll be done after class, so I'll turn it in today.", "correct", "t6_rule", branch_label="Turn in after class", feedback="Clear cause から + action!"),
                        chat_opt("o2", "今日は忙しいですが、夜までに終わります。", "Today is busy, but I'll finish by tonight.", "correct", "t6_ask", branch_label="By tonight", feedback="Clean deadline までに + が contrast!"),
                        chat_opt("o3", "まだ終わってはいけません。", "Uses prohibition instead of progress.", "wrong", feedback="Say 終わります or 出します."),
                    ],
                ),
                "t6_rule": chat_turn(
                    [chat_msg("今、先生に聞きました。今日出さなくてもいいですが、明日忘れないでくださいと言っていましたよ。", "I just asked the teacher. They said you don't have to turn it in today, but don't forget tomorrow.")],
                    prompt="Express relief and thank Ken:",
                    options=[
                        chat_opt("o1", "ああ、よかったです！明日は忘れません。", "Oh, I'm so glad! I won't forget tomorrow.", "correct", "t7_notes", branch_label="Relieved", feedback="Irregular past よかった + polite negative 忘れません!"),
                        chat_opt("o2", "ありがとうございます。明日、朝早く出します。", "Thank you. Tomorrow I'll hand it in early in the morning.", "correct", "t7_notes", branch_label="Promise tomorrow", feedback="Polite, responsible promise!"),
                        chat_opt("o3", "ああ、いいでした。", "Wrong past form of いい.", "wrong", feedback="Past of いい is always よかったです!"),
                    ],
                ),
                "t6_ask": chat_turn(
                    [chat_msg("先生は「明日の午前までに出さなければなりません」と言っていました。", "The teacher said you must submit it by tomorrow morning.")],
                    prompt="Confirm you got the deadline:",
                    options=[
                        chat_opt("o1", "分かりました。明日までに出します。", "Got it. I'll hand it in by tomorrow.", "correct", "t7_notes", branch_label="By tomorrow", feedback="Accurate deadline particle までに!"),
                        chat_opt("o2", "ありがとうございます。今日、家ですぐします。", "Thank you. I'll do it right away at home today.", "correct", "t7_notes", branch_label="Do it today", feedback="Polite, responsible reply."),
                        chat_opt("o3", "分かりました。明日までに出さなくてもいいです。", "Contradicts the teacher's deadline.", "wrong", feedback="The teacher said 出さなければなりません (must submit)!"),
                    ],
                ),
                "t7_notes": chat_turn(
                    [chat_msg("今、ノートを書いていますよ。後でコピーしますか。", "I'm writing notes right now. Do you want to copy them later?")],
                    prompt="Thank Ken and ask to copy or borrow the notebook:",
                    options=[
                        chat_opt("o1", "すみません、後でノートをかしてください。", "Sorry to bother you, please lend me your notebook later.", "correct", "t8_loan", branch_label="Borrow notebook", feedback="Clean Godan す → して: かしてください!"),
                        chat_opt("o2", "ありがとうございます。後でコピーをしてもいいですか。", "Thank you. May I make a copy later?", "correct", "t8_loan", branch_label="Ask to copy", feedback="Exact permission question 〜てもいいですか!"),
                        chat_opt("o3", "後でノートをかってください。", "Wrong て-form of かす.", "wrong", feedback="す changes to して: かしてください."),
                    ],
                ),
                "t8_loan": chat_turn(
                    [chat_msg("いいですよ！でも、ノートをなくさないでくださいね。", "Sure! Just don't lose my notebook, okay?")],
                    prompt="Promise not to lose it and to return it soon:",
                    options=[
                        chat_opt("o1", "はい、心配しないでください。明日返します。", "Yes, please don't worry. I'll return it tomorrow.", "correct", "t9_lunch", branch_label="Return tomorrow", feedback="Natural pairing of 心配しないでください + 返します!"),
                        chat_opt("o2", "はい、今日コピーして、すぐ返します。", "Yes, I'll copy it today and return it right away.", "correct", "t9_lunch", branch_label="Return today", feedback="Smooth て-form chaining!"),
                        chat_opt("o3", "はい、ノートを返さなくてもいいです。", "Says you don't have to return Ken's notebook.", "wrong", feedback="Promise to return it: 返します."),
                    ],
                ),
                "t9_lunch": chat_turn(
                    [chat_msg("ありがとうございます。昼ご飯はもう食べましたか。後でカフェへ行きますか。", "Thanks. Did you eat lunch yet? Will you go to the cafe later?")],
                    prompt="Answer politely (accept or decline with が):",
                    options=[
                        chat_opt("o1", "行きたいですが、宿題をしなければなりません。", "I'd like to go, but I have to do homework.", "correct", "t10_end_hw", branch_label="Decline (が)", feedback="Classic polite refusal with が + しなければなりません!"),
                        chat_opt("o2", "はい、食べましたが、コーヒーを飲みに行きます。", "Yes, I ate, though I'll go drink coffee.", "correct", "t10_end_cafe", branch_label="Join for coffee", feedback="Natural contrast が + purpose 飲みに!"),
                        chat_opt("o3", "はい、行きません。", "Contradicts はい.", "wrong", feedback="Match はい with 行きます, or decline with 行きたいですが."),
                    ],
                ),
                "t10_end_hw": chat_turn(
                    [chat_msg("ああ、そうですか。宿題、大丈夫ですか。", "Oh, I see. Will your homework be okay?")],
                    prompt="Wrap up and confirm you'll stay in touch:",
                    options=[
                        chat_opt("o1", "はい、大丈夫です。ありがとうございます。", "Yes, I'll be fine. Thank you.", "correct", "end_submit", branch_label="Fine, thanks", feedback="Clean, natural closing!"),
                        chat_opt("o2", "はい、終わってかられんらくします。", "Yes, I'll contact you after I finish.", "correct", "end_submit", branch_label="Message later", feedback="Uses れんらくします naturally!"),
                        chat_opt("o3", "はい、おわらなくてもれんらくしません。", "Blunt and confusing.", "wrong", feedback="Close warmly with ありがとうございます or れんらくします."),
                    ],
                ),
                "t10_end_cafe": chat_turn(
                    [chat_msg("やった！じゃあ、クラスの後に廊下で会いますか。", "Awesome! Then shall we meet in the hallway after class?")],
                    prompt="Confirm and say you're almost there:",
                    options=[
                        chat_opt("o1", "はい、分かりました。もうすぐ着きます。", "Yes, got it. I'll arrive soon.", "correct", "end_copy", branch_label="Almost there", feedback="Polite, natural reply!"),
                        chat_opt("o2", "はい、廊下で待っていてください。", "Yes, please wait in the hallway.", "correct", "end_copy", branch_label="Wait in hall", feedback="Clean request using ていてください!"),
                        chat_opt("o3", "はい、廊下で会いません。", "Says you will not meet.", "wrong", feedback="Use affirmative 分かりました / 会います."),
                    ],
                ),
                "end_submit": chat_turn(
                    [chat_msg("はい！急がなくてもいいですから、気をつけて来てくださいね。", "Yes! You don't have to rush, so come carefully.")],
                    is_end=True,
                    end_summary="You handled running late, excuses with ので/から, and homework rules smoothly!",
                ),
                "end_copy": chat_turn(
                    [chat_msg("はい、待っていますよ！", "Okay, I'm waiting!")],
                    is_end=True,
                    end_summary="Great classmate check-in using ない-form obligations and contrast が!",
                ),
            },
        ),
        # ------------------------------------------------------------------
        # CHAT-N5-65-04: Returning Library Books & Rules (11 turns, 2 endings)
        # ------------------------------------------------------------------
        _chat(
            "CHAT-N5-65-04",
            "Returning Library Books & Rules",
            "You visit the library counter to return overdue books, check lost-book payment rules, and borrow something new.",
            "Yuki",
            "図",
            "Library staff",
            {
                "t1": chat_turn(
                    [chat_msg("こんにちは。図書館へようこそ。どうしましたか。", "Hello, welcome to the library. How can I help you?")],
                    prompt="Explain you came to return borrowed books:",
                    options=[
                        chat_opt("o1", "本を返しに来ました。", "I came to return books.", "correct", "t2_count", branch_label="Return books", feedback="Clean purpose に + 来ました!"),
                        chat_opt("o2", "すみません、遅くなりましたが、本を返しに来ました。", "Sorry I'm late, I came to return books.", "correct", "t2_late", branch_label="Apologize late", feedback="Natural polite contrast が + purpose!"),
                        chat_opt("o3", "本を返すに来ました。", "Uses dictionary form before に.", "wrong", feedback="Use ます stem before に + 来ます: 返しに来ました."),
                    ],
                ),
                "t2_count": chat_turn(
                    [chat_msg("ありがとうございます。何冊ありますか。", "Thank you. How many books are there?")],
                    prompt="Answer with the book counter 冊:",
                    options=[
                        chat_opt("o1", "三冊あります。", "There are three books.", "correct", "t3_card", branch_label="3 books (三冊)", feedback="Exact classifier counter 冊 for bound books!"),
                        chat_opt("o2", "日本語の本が二冊と英語の本が一冊あります。", "Two Japanese books and one English book.", "correct", "t3_card", branch_label="2 JP + 1 EN", feedback="Clean combination of と + 冊!"),
                        chat_opt("o3", "三枚あります。", "Uses 枚 (flat items) instead of 冊 (books).", "wrong", feedback="Books use the counter 冊 (さつ): 三冊です."),
                    ],
                ),
                "t2_late": chat_turn(
                    [chat_msg("はい、見ますね。どうして遅れましたか。", "Yes, I'll check them. Why were they late?")],
                    prompt="Give a polite reason with から:",
                    options=[
                        chat_opt("o1", "先週、病気でしたから、来ませんでした。", "Because I was sick last week, I didn't come.", "correct", "t3_card", branch_label="Sick (から)", feedback="Clean past copula + から reason!"),
                        chat_opt("o2", "先週、仕事が忙しかったですから、忘れました。", "Because work was busy last week, I forgot.", "correct", "t3_card", branch_label="Busy work", feedback="Accurate past い-adj + から!"),
                        chat_opt("o3", "先週、病気でしたが、来ませんでした。", "Uses contrast が instead of reason から.", "wrong", feedback="Give a reason with から or ので: 病気でしたから."),
                    ],
                ),
                "t3_card": chat_turn(
                    [chat_msg("分かりました。カードはありますか。", "Got it. Do you have your library card?")],
                    prompt="Check if you must show the card to return books:",
                    options=[
                        chat_opt("o1", "返す時も、カードを見せなければなりませんか。", "When returning too, do I have to show my card?", "correct", "t4_card_rule", branch_label="Ask card rule", feedback="Exact obligation form 見せる → 見せない → 見せなければなりませんか!"),
                        chat_opt("o2", "すみません、家に忘れましたが、大丈夫ですか。", "Sorry, I forgot it at home, is that okay?", "correct", "t4_forgot_card", branch_label="Forgot card", feedback="Natural polite contrast が!"),
                        chat_opt("o3", "カードを見せないなければなりません。", "Double negative error.", "wrong", feedback="Drop い of ない and add ければ: 見せなければなりません."),
                    ],
                ),
                "t4_card_rule": chat_turn(
                    [chat_msg("いいえ、返す時はカードを見せなくてもいいです。かりる時は使わなければなりません。", "No, you don't have to show your card when returning. When borrowing, you must use it.")],
                    prompt="Acknowledge the rule and ask about lost-book payment:",
                    options=[
                        chat_opt("o1", "分かりました。一冊なくしましたが、お金を払わなければなりませんか。", "Got it. I lost one book, do I have to pay money?", "correct", "t5_lost", branch_label="Lost book rule", feedback="Clean contrast が + 払わなければなりませんか!"),
                        chat_opt("o2", "分かりました。紙に名前と住所を書かなければなりませんか。", "Got it. Do I have to write my name and address on paper?", "correct", "t5_policy", branch_label="Ask form rule", feedback="Polite question using 書く → 書かなければなりませんか!"),
                        chat_opt("o3", "分かりました。カードを見せなければなりませんか。", "Repeats a question she just answered.", "wrong", feedback="She already answered about the card. Ask about lost books or writing your name!"),
                    ],
                ),
                "t4_forgot_card": chat_turn(
                    [chat_msg("はい、返すだけですから、見せなくてもいいですよ。", "Yes, since you're just returning them, you don't have to show it.")],
                    prompt="Express relief and ask about next steps:",
                    options=[
                        chat_opt("o1", "よかったです。紙に名前と住所を書かなければなりませんか。", "I'm glad. Do I have to write my name and address on paper?", "correct", "t5_policy", branch_label="Ask form rule", feedback="Clean 書く → 書かない → 書かなければなりませんか!"),
                        chat_opt("o2", "安心しました。でも、一冊なくしましたが、払わなければなりませんか。", "I'm relieved. I lost one book though; do I have to pay?", "correct", "t5_lost", branch_label="Ask lost rule", feedback="Clean contrast が + 払わなければなりませんか!"),
                        chat_opt("o3", "はい、カードを見せないであります。", "Broken grammar.", "wrong", feedback="Say よかったです or ask 書かなければなりませんか."),
                    ],
                ),
                "t5_lost": chat_turn(
                    [chat_msg("はい、同じ本を買うか、お金を払わなければなりません。でも、少しきたない時は払わなくてもいいです。", "Yes, you must buy the same book or pay money. When it's just a little dirty, you don't have to pay.")],
                    prompt="Reassure her or ask when to pay:",
                    options=[
                        chat_opt("o1", "分かりました。これから気をつけます。なくしません。", "Got it. I'll be careful from now on and won't lose any.", "correct", "t6_rules", branch_label="Be careful", feedback="Natural polite promise!"),
                        chat_opt("o2", "分かりました。お金は今日払わなくてもいいですか。", "Got it. Do I not have to pay today?", "correct", "t6_rules", branch_label="Pay later?", feedback="Exact exemption check 払わなくてもいいですか!"),
                        chat_opt("o3", "はい、お金を払わなければ。", "Incomplete sentence.", "wrong", feedback="Complete it cleanly: 払わなければなりません or 今日払わなくてもいいですか."),
                    ],
                ),
                "t5_policy": chat_turn(
                    [chat_msg("いいえ、書かなくてもいいです。大丈夫ですよ。", "No, you don't have to write anything. It's fine.")],
                    prompt="Thank her and ask if you may read or study inside:",
                    options=[
                        chat_opt("o1", "ありがとうございます。ここで本を読んでもいいですか。", "Thank you. May I read books here?", "correct", "t6_rules", branch_label="Ask to read", feedback="Clean permission question 読んでもいいですか!"),
                        chat_opt("o2", "よかったです。二かいで勉強してもいいですか。", "I'm glad. May I study on the second floor?", "correct", "t6_rules", branch_label="Ask to study", feedback="Clean floor counter 二かい + permission 〜てもいいですか!"),
                        chat_opt("o3", "ここで本を読んでませんか。", "Broken permission pattern.", "wrong", feedback="Use 〜てもいいですか to ask permission."),
                    ],
                ),
                "t6_rules": chat_turn(
                    [chat_msg("はい、いいですよ。でも、中では大きい声で話さないでください。食べ物も食べてはいけません。", "Yes, that's fine. Please don't speak loudly inside, and you must not eat food.")],
                    prompt="Ask about drinks (water/coffee):",
                    options=[
                        chat_opt("o1", "飲み物も飲んではいけませんか。", "Must we not drink beverages either?", "correct", "t7_drink", branch_label="Ask drink rule", feedback="Clean 飲む → 飲んで + はいけませんか!"),
                        chat_opt("o2", "水も飲んではいけませんか。", "May we not drink water either?", "correct", "t7_drink", branch_label="Ask water rule", feedback="Accurate prohibition question!"),
                        chat_opt("o3", "飲み物を飲まないでいいですか。", "Unnatural phrasing here.", "wrong", feedback="Ask 飲んではいけませんか or 飲んでもいいですか."),
                    ],
                ),
                "t7_drink": chat_turn(
                    [chat_msg("水は大丈夫ですが、コーヒーは飲まないでください。", "Water is fine, but please don't drink coffee.")],
                    prompt="Acknowledge clearly and decide whether to borrow a new book:",
                    options=[
                        chat_opt("o1", "分かりました。新しい本を一冊かりたいです。", "Got it. I'd like to borrow one new book.", "correct", "t8_borrow", branch_label="Borrow 1 book", feedback="Clean counter 一冊 + 〜たいです!"),
                        chat_opt("o2", "はい、水だけ飲みます。今日は本をかりなくてもいいです。", "Yes, I'll only drink water. I don't need to borrow a book today.", "correct", "t8_no_borrow", branch_label="Skip borrowing", feedback="Natural だけ + 〜なくてもいいです!"),
                        chat_opt("o3", "はい、コーヒーを飲まなければなりません。", "Contradicts the rule!", "wrong", feedback="She said コーヒーは飲まないでください (please don't drink coffee)."),
                    ],
                ),
                "t8_borrow": chat_turn(
                    [chat_msg("いいですよ！二週間までですよ。", "Sure! You can borrow it for up to two weeks.")],
                    prompt="Confirm the due date rule:",
                    options=[
                        chat_opt("o1", "二週間後に返さなければなりませんね。分かりました。", "I must return it after two weeks, right? Got it.", "correct", "t9_contact", branch_label="Confirm 2 weeks", feedback="Clean 返す → 返さない → 返さなければなりません!"),
                        chat_opt("o2", "はい、遅れません。カードを見せます。", "Yes, I won't be late. Here is my card.", "correct", "t9_contact", branch_label="Won't be late", feedback="Polite commitment using 遅れません!"),
                        chat_opt("o3", "はい、二週間後に返さなくてもいいです。", "Misunderstands the due date.", "wrong", feedback="Books must be returned within two weeks: 返さなければなりません."),
                    ],
                ),
                "t8_no_borrow": chat_turn(
                    [chat_msg("そうですか。忘れ物をしないでくださいね。", "I see. Please don't forget any belongings.")],
                    prompt="Thank her and say you checked your bag:",
                    options=[
                        chat_opt("o1", "はい、全部鞄の中にあります。ありがとうございます。", "Yes, everything is in my bag. Thank you.", "correct", "t9_contact", branch_label="Checked bag", feedback="Natural, polite confirmation!"),
                        chat_opt("o2", "心配しないでください。傘も持っています。", "Don't worry. I have my umbrella too.", "correct", "t9_contact", branch_label="Have umbrella", feedback="Clean 〜ないでください!"),
                        chat_opt("o3", "はい、鞄を忘れなければなりません。", "Says you must forget your bag.", "wrong", feedback="Use 忘れません or 持っています."),
                    ],
                ),
                "t9_contact": chat_turn(
                    [chat_msg("質問がありますから、メールか電話でれんらくしてください。", "If you have questions, please contact us by email or phone.")],
                    prompt="Thank her and ask the closing hours:",
                    options=[
                        chat_opt("o1", "ありがとうございます。今日は何時まで開いていますか。", "Thank you. Until what time is it open today?", "correct", "t10_close_a", branch_label="Ask closing time", feedback="Clean まで + 開いています!"),
                        chat_opt("o2", "ありがとうございます。また来週来ます。", "Thank you. I'll come again next week.", "correct", "t10_close_b", branch_label="Come next week", feedback="Natural closing statement!"),
                        chat_opt("o3", "ありがとうございます。何時で開いていますか。", "Uses で instead of まで.", "wrong", feedback="For 'until what time', use まで: 何時まで."),
                    ],
                ),
                "t10_close_a": chat_turn(
                    [chat_msg("今日は午後八時まで開いています。", "Today we are open until 8:00 PM.")],
                    prompt="Say goodbye warmly:",
                    options=[
                        chat_opt("o1", "分かりました。ありがとうございます。しつれいします。", "Got it. Thank you. Excuse me.", "correct", "end_borrowed", branch_label="Polite goodbye", feedback="Textbook-perfect polite Japanese closing!"),
                        chat_opt("o2", "八時までですね。急がなくてもいいですから、ゆっくり読みます。", "Until 8:00, right? I don't have to rush, so I'll read slowly.", "correct", "end_borrowed", branch_label="Read slowly", feedback="Great reuse of 〜なくてもいいです!"),
                        chat_opt("o3", "八時までに帰らないでください。", "Tells staff not to leave.", "wrong", feedback="Keep it polite about yourself: ありがとうございます."),
                    ],
                ),
                "t10_close_b": chat_turn(
                    [chat_msg("はい、待っています！お気をつけて。", "Yes, we'll be waiting for you! Take care.")],
                    prompt="Say thank you and goodbye:",
                    options=[
                        chat_opt("o1", "はい、ありがとうございます。", "Yes, thank you.", "correct", "end_returned", branch_label="Warm thanks", feedback="Simple and polite."),
                        chat_opt("o2", "さようなら。今日は本当にありがとうございました。", "Goodbye. Thank you very much for today.", "correct", "end_returned", branch_label="Full polite", feedback="Warm, respectful sign-off!"),
                        chat_opt("o3", "いいえ、来ません。", "Contradicts saying you'll come next week.", "wrong", feedback="Keep it polite: ありがとうございます!"),
                    ],
                ),
                "end_borrowed": chat_turn(
                    [chat_msg("はい、どうぞゆっくり！", "Yes, please enjoy your time!")],
                    is_end=True,
                    end_summary="You handled library rules, counters, and borrowing obligations cleanly!",
                ),
                "end_returned": chat_turn(
                    [chat_msg("さようなら！", "Goodbye!")],
                    is_end=True,
                    end_summary="Smooth library return and rules conversation!",
                ),
            },
        ),
        # ------------------------------------------------------------------
        # CHAT-N5-65-05: Declining & Rescheduling Dinner (11 turns, 2 endings)
        # ------------------------------------------------------------------
        _chat(
            "CHAT-N5-65-05",
            "Declining & Rescheduling Dinner",
            "Tom invites you to dinner tonight, so you politely decline with が/から/ので and reschedule for a better day.",
            "Tom",
            "T",
            "Friend",
            {
                "t1": chat_turn(
                    [chat_msg("今日、夜ご飯を食べにレストランへ行きませんか。", "Do you want to go to a restaurant for dinner tonight?")],
                    prompt="Politely decline tonight using contrast が or から:",
                    options=[
                        chat_opt("o1", "行きたいですが、今日は仕事がたくさんあります。", "I want to go, but I have a lot of work today.", "correct", "t2_work", branch_label="Work (が)", feedback="Classic polite refusal pattern: [wish] ですが、[reason]!"),
                        chat_opt("o2", "すみません、少しかぜですから、今日は家で休みます。", "Sorry, because I have a slight cold, I'll rest at home today.", "correct", "t2_sick", branch_label="Cold (から)", feedback="Clean polite reason から + plan!"),
                        chat_opt("o3", "すみません、頭が痛いから、行きません。", "Blunt refusal.", "wrong", feedback="Soften refusals politely with 行きたいですが or 今日は家で休みます."),
                    ],
                ),
                "t2_work": chat_turn(
                    [chat_msg("そうですか。何時まで働かなければなりませんか。", "I see. Until what time do you have to work?")],
                    prompt="Say until 9:00 PM or 8:00 PM:",
                    options=[
                        chat_opt("o1", "午後九時まで働かなければなりません。", "I have to work until 9:00 PM.", "correct", "t3_check", branch_label="Until 9 PM", feedback="Exact 働く → 働かない → 働かなければなりません!"),
                        chat_opt("o2", "八時ごろまでですが、とてもつかれました。", "Until around 8:00, and I'm very tired.", "correct", "t3_check", branch_label="Until 8 PM", feedback="Natural contrast が + past つかれました!"),
                        chat_opt("o3", "九時まで働きなければなりません。", "Uses ます stem before なければ.", "wrong", feedback="Shift き to か: 働かなければなりません."),
                    ],
                ),
                "t2_sick": chat_turn(
                    [chat_msg("ええ、大丈夫ですか。もう薬を飲みましたか。", "Oh no, are you okay? Did you take medicine already?")],
                    prompt="Answer about medicine and resting:",
                    options=[
                        chat_opt("o1", "はい、飲みましたから、心配しないでください。", "Yes, I took it, so please don't worry.", "correct", "t3_check", branch_label="Took medicine", feedback="Clean reason から + 心配しないでください!"),
                        chat_opt("o2", "まだですが、これから飲んで寝ます。", "Not yet, though I'll take it now and sleep.", "correct", "t3_check", branch_label="Take it soon", feedback="Natural contrast が + て-form chaining!"),
                        chat_opt("o3", "はい、飲まないでください。", "Tells Tom not to take medicine.", "wrong", feedback="Reply about yourself: 飲みましたから、心配しないでください."),
                    ],
                ),
                "t3_check": chat_turn(
                    [chat_msg("むりしないでくださいね。明日はどうですか。明日は急がなくてもいいですか。", "Please don't overdo it. How about tomorrow? Don't you have to rush tomorrow?")],
                    prompt="Respond about tomorrow (accept or suggest the weekend):",
                    options=[
                        chat_opt("o1", "はい、明日は大丈夫です。急がなくてもいいです。", "Yes, tomorrow is fine. I don't have to rush.", "correct", "t4_tomorrow", branch_label="Accept tomorrow", feedback="Natural echo of 〜なくてもいいです!"),
                        chat_opt("o2", "明日も忙しいですが、土曜日はどうですか。", "Tomorrow is busy too, though how about Saturday?", "correct", "t4_sat", branch_label="Suggest Saturday", feedback="Very natural Japanese rescheduling with が!"),
                        chat_opt("o3", "はい、明日は急がなければなりません。", "Contradicts saying tomorrow is relaxed.", "wrong", feedback="Say 大丈夫です or suggest another day with が."),
                    ],
                ),
                "t4_tomorrow": chat_turn(
                    [chat_msg("よかった！何を食べたいですか。カレーですか、ラーメンですか。", "Great! What do you want to eat? Curry or ramen?")],
                    prompt="Pick what you want to eat and give a reason:",
                    options=[
                        chat_opt("o1", "ラーメンがいいです。大好きですから。", "Ramen sounds good, because I love it.", "correct", "t5_place", branch_label="Ramen", feedback="Clean preference + reason から!"),
                        chat_opt("o2", "カレーがいいですが、あまり高くない店がいいです。", "Curry sounds good, though a shop that isn't too expensive is best.", "correct", "t5_place", branch_label="Curry (budget)", feedback="Nice contrast が + negative い-adj 高くない!"),
                        chat_opt("o3", "ラーメンを食べないたいです。", "Incorrect negative with たい.", "wrong", feedback="Use affirmative 食べたいです or ラーメンがいいです."),
                    ],
                ),
                "t4_sat": chat_turn(
                    [chat_msg("土曜日は大丈夫です！私も休みですから、ゆっくり話しますね。", "Saturday works! I'm off too, so we can talk without rushing.")],
                    prompt="Agree and suggest a type of food:",
                    options=[
                        chat_opt("o1", "いいですね！魚と野菜の美味しい店はどうですか。", "Nice! How about a delicious fish and vegetable restaurant?", "correct", "t5_place", branch_label="Fish & veg", feedback="Natural noun modification!"),
                        chat_opt("o2", "いいですね！カレーかラーメンがいいです。", "Nice! Curry or ramen would be great.", "correct", "t5_place", branch_label="Curry or ramen", feedback="Clean alternative particle か!"),
                        chat_opt("o3", "いいえ、土曜日に行きたいです。", "Contradicts いいえ.", "wrong", feedback="Agree enthusiastically with いいですね!"),
                    ],
                ),
                "t5_place": chat_turn(
                    [chat_msg("いいですね！駅の近くの店がいいですか。静かな店がいいですか。", "Sounds good! Do you prefer a place near the station or a quiet place?")],
                    prompt="Answer your preference with ので or から:",
                    options=[
                        chat_opt("o1", "歩きたくないので、駅の近くの店がいいです。", "I don't want to walk, so near the station is good.", "correct", "t6_reserve", branch_label="Near station", feedback="Clean たい negative: 歩きたくない + ので!"),
                        chat_opt("o2", "ゆっくり話したいですから、静かな店がいいです。", "I want to talk calmly, so a quiet place is good.", "correct", "t6_reserve", branch_label="Quiet place", feedback="Natural な-adj 静かな + から!"),
                        chat_opt("o3", "静かい店がいいです。", "Treats 静か as an い-adjective.", "wrong", feedback="静か is a な-adjective: 静かな店."),
                    ],
                ),
                "t6_reserve": chat_turn(
                    [chat_msg("分かりました。じゃあ、私が電話します。", "Got it. I'll call them then.")],
                    prompt="Ask whether you need to pay by cash or card there:",
                    options=[
                        chat_opt("o1", "あそこはお金で払わなければなりませんか。", "Do we have to pay in cash there?", "correct", "t7_pay", branch_label="Ask cash rule", feedback="Clean Godan う → わ: 払わなければなりませんか!"),
                        chat_opt("o2", "カードで払ってもいいですか。", "May we pay by card?", "correct", "t7_pay", branch_label="Ask card rule", feedback="Clean permission question 〜てもいいですか!"),
                        chat_opt("o3", "お金で払あなければなりませんか。", "Wrong vowel shift.", "wrong", feedback="う shifts to わ (not あ): 払わなければなりませんか."),
                    ],
                ),
                "t7_pay": chat_turn(
                    [chat_msg("いいえ、カードで払ってもいいですから、心配しないでください。", "No, paying by card is fine too, so don't worry.")],
                    prompt="Check the meeting time:",
                    options=[
                        chat_opt("o1", "何時に会いますか。午後七時はどうですか。", "What time shall we meet? How about 7:00 PM?", "correct", "t8_time", branch_label="7:00 PM", feedback="Exact clock-time に!"),
                        chat_opt("o2", "少し早いですが、六時半はどうですか。", "A bit early, though how about 6:30?", "correct", "t8_time", branch_label="6:30 PM", feedback="Natural polite contrast が + 半!"),
                        chat_opt("o3", "午後七時で会いますか。", "Uses で instead of に with clock time.", "wrong", feedback="Clock times always take に: 七時に."),
                    ],
                ),
                "t8_time": chat_turn(
                    [chat_msg("いいですね！その時間に駅の前で会いますね。", "Sounds great! I'll meet you in front of the station then.")],
                    prompt="Add a friendly reminder not to be late or forget items:",
                    options=[
                        chat_opt("o1", "はい！遅れないでくださいね。", "Yes! Please don't be late, okay?", "correct", "t9_remind", branch_label="Don't be late", feedback="Clean Ichidan 遅れる → 遅れないでください!"),
                        chat_opt("o2", "はい！スマホを忘れないでください。", "Yes! Don't forget your phone.", "correct", "t9_remind", branch_label="Phone reminder", feedback="Natural friendly reminder!"),
                        chat_opt("o3", "はい、遅れらないでください。", "Wrong conjugation of 遅れる.", "wrong", feedback="遅れる is Ichidan: 遅れないでください."),
                    ],
                ),
                "t9_remind": chat_turn(
                    [chat_msg("ははは、大丈夫です。今日は遅くまで働かないで、早く帰ってくださいね。", "Hahaha, I'll be fine. Don't work late today, go home early, okay?")],
                    prompt="Thank Tom and tell him you'll stay in touch:",
                    options=[
                        chat_opt("o1", "ありがとうございます。またれんらくします。", "Thank you. I'll message you again.", "correct", "t10_close_a", branch_label="Stay in touch", feedback="Polite gratitude!"),
                        chat_opt("o2", "はい、仕事が早く終わりますから、すぐ帰ります。", "Yes, work will finish early, so I'll go home soon.", "correct", "t10_close_b", branch_label="Go home soon", feedback="Clean reason から + plan!"),
                        chat_opt("o3", "はい、早く帰らないでください。", "Tells Tom not to go home early.", "wrong", feedback="Reply about your own plan: 帰ります / ありがとうございます."),
                    ],
                ),
                "t10_close_a": chat_turn(
                    [chat_msg("はい！またれんらくしてくださいね。", "Yes! Let me know anytime.")],
                    prompt="Close the chat warmly:",
                    options=[
                        chat_opt("o1", "分かりました。ありがとうございます！", "Got it. Thank you!", "correct", "end_tomorrow", branch_label="Warm thanks", feedback="Clean closing!"),
                        chat_opt("o2", "はい、楽しみにしています。", "Yes, I'm looking forward to it.", "correct", "end_tomorrow", branch_label="Looking forward", feedback="Natural friendly sign-off!"),
                        chat_opt("o3", "いいえ、行きません。", "Cancels the rescheduled dinner.", "wrong", feedback="Keep it warm: ありがとうございます!"),
                    ],
                ),
                "t10_close_b": chat_turn(
                    [chat_msg("いいですよ！じゃあ、ゆっくり休んでくださいね。", "Sounds good! Rest well tonight then.")],
                    prompt="Say goodbye warmly:",
                    options=[
                        chat_opt("o1", "はい、ありがとうございます。おやすみなさい。", "Yes, thank you. Good night.", "correct", "end_weekend", branch_label="Good night", feedback="Natural polite wrap-up!"),
                        chat_opt("o2", "トムさんも元気でいてください。ありがとうございます。", "You stay healthy too, Tom. Thanks.", "correct", "end_weekend", branch_label="Stay well", feedback="Warm friend-to-friend closing!"),
                        chat_opt("o3", "はい、休みません。", "Refuses to rest.", "wrong", feedback="Say ありがとうございます / おやすみなさい."),
                    ],
                ),
                "end_tomorrow": chat_turn(
                    [chat_msg("じゃあ、またね！", "See you soon!")],
                    is_end=True,
                    end_summary="You politely declined and rescheduled using が, から, ので, and obligation forms!",
                ),
                "end_weekend": chat_turn(
                    [chat_msg("はい、またこんど！", "Yes, see you next time!")],
                    is_end=True,
                    end_summary="Lab 65 complete — plain negative, obligations & reasons mastered!",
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
        pedagogical_focus="5 extended 10-12 turn branching chats synthesizing Nodes 01-64: ない-form, 〜ないでください, 〜なければなりません vs 〜なくてもいい, and から/ので/が.",
        grammar_summary={
            "rule_id": "GR-N5-65",
            "name": "Conversation Lab: Health, Rules & Making Excuses",
            "syntax_pattern": "[V-ない] でください / [V-なく] てもいい・なければなりません / [Clause] から・ので・が",
            "explanation": "Zero new vocabulary or kanji. 5 extended single-topic branching chats strictly limited to Nodes 01-64.",
            "particle_mechanics": "Tests irregular ある→ない, する→しない, 来る→こない, Godan う→わ, and polite contrast が across sustained dialogues.",
        },
        chats=chats,
    )


def build_lab_70() -> Dict[str, Any]:
    """N5-NODE-70: Skills, Hobbies & Future Plans (strictly Nodes 01-69)."""
    chats = [
        # ------------------------------------------------------------------
        # CHAT-N5-70-01: Club & Part-Time Interview (11 turns, 2 endings)
        # ------------------------------------------------------------------
        _chat(
            "CHAT-N5-70-01",
            "Club & Part-Time Interview",
            "Ken is interviewing you for a music and culture club, asking about your abilities, habits, and future plans.",
            "Ken",
            "K",
            "Club leader",
            {
                "t1": chat_turn(
                    [chat_msg("こんにちは！今日はよろしくお願いします。まず、ギターを弾くことができますか。", "Hello! Nice to meet you today. First, can you play the guitar?")],
                    prompt="Answer politely using ことができます or できません:",
                    options=[
                        chat_opt("o1", "はい、少し弾くことができます。", "Yes, I can play a little.", "correct", "t2_guitar", branch_label="Can play guitar", feedback="Clean dictionary form 弾く + ことができます!"),
                        chat_opt("o2", "いいえ、できませんが、ピアノを弾くことができます。", "No, I can't, though I can play the piano.", "correct", "t2_piano", branch_label="Play piano", feedback="Natural contrast が + potential ことができます!"),
                        chat_opt("o3", "はい、少し弾きますことができます。", "Uses polite ます before こと.", "wrong", feedback="Always use plain dictionary form before ことができます: 弾くことができます."),
                    ],
                ),
                "t2_guitar": chat_turn(
                    [chat_msg("すごいですね！どんな歌を弾くことができますか。", "Awesome! What kind of songs can you play?")],
                    prompt="Use a plain dictionary-form noun modifier:",
                    options=[
                        chat_opt("o1", "日本の歌と英語の歌を弾きます。", "I play Japanese and English songs.", "correct", "t3_sing", branch_label="JP & EN songs", feedback="Natural reply!"),
                        chat_opt("o2", "いつも聞く歌を弾くことができます。", "I can play songs that I always listen to.", "correct", "t3_sing", branch_label="Plain mod 聞く歌", feedback="Clean relative clause 聞く歌 + potential!"),
                        chat_opt("o3", "聞きます歌を弾くことができます。", "Uses polite ます inside noun modifier.", "wrong", feedback="Always use plain dictionary form inside noun modifiers: 聞く歌."),
                    ],
                ),
                "t2_piano": chat_turn(
                    [chat_msg("ピアノもいいですね！毎日練習していますか。", "Piano is nice too! Do you practice every day?")],
                    prompt="Answer about your daily practice habit:",
                    options=[
                        chat_opt("o1", "はい、寝る前に毎日練習しています。", "Yes, I practice every day before sleeping.", "correct", "t3_sing", branch_label="Before sleeping", feedback="Exact dictionary form 寝る + 前に!"),
                        chat_opt("o2", "いいえ、毎日ではありませんが、一週間に三回練習します。", "No, not every day, though three times a week.", "correct", "t3_sing", branch_label="3x a week", feedback="Clean frequency に + contrast が!"),
                        chat_opt("o3", "はい、寝ます前に練習します。", "Uses polite ます before 前に.", "wrong", feedback="Use plain dictionary form before 前に: 寝る前に."),
                    ],
                ),
                "t3_sing": chat_turn(
                    [chat_msg("歌うことも好きですか。カラオケにも行きますか。", "Do you like singing too? Do you also go to karaoke?")],
                    prompt="Answer using 歌うこと:",
                    options=[
                        chat_opt("o1", "はい、歌うことが大好きです。カラオケによく行きます。", "Yes, I love singing. I often go to karaoke.", "correct", "t4_sport", branch_label="Love singing", feedback="Clean nominalization 歌うこと + 大好き!"),
                        chat_opt("o2", "あまり上手ではありませんが、歌うことは好きです。", "I'm not very good, though I like singing.", "correct", "t4_sport", branch_label="Modest singer", feedback="Natural polite modesty with 上手ではありません + は!"),
                        chat_opt("o3", "はい、歌うが大好きです。", "Missing こと nominalizer before が.", "wrong", feedback="Turn the verb into a noun with こと: 歌うことが大好きです."),
                    ],
                ),
                "t4_sport": chat_turn(
                    [chat_msg("スポーツはどうですか。泳ぐことができますか。スキーもできますか。", "How about sports? Can you swim? Can you ski too?")],
                    prompt="Answer about your sports ability:",
                    options=[
                        chat_opt("o1", "泳ぐことはできますが、スキーはできません。", "I can swim, though I can't ski.", "correct", "t5_drive", branch_label="Swim yes, ski no", feedback="Great contrast は + potential できます/できません!"),
                        chat_opt("o2", "いいえ、あまり泳ぐことができません。でも、テニスができます。", "No, I can't swim very well. But I can play tennis.", "correct", "t5_drive", branch_label="Tennis", feedback="Clean noun ができます with テニス!"),
                        chat_opt("o3", "はい、泳ぐことをできます。", "Uses を instead of が with できます.", "wrong", feedback="ことができる / できる always takes が (or topic は), never を."),
                    ],
                ),
                "t5_drive": chat_turn(
                    [chat_msg("車の運転ができますか。荷物を運ぶ時、運転があると便利です。", "Can you drive a car? Driving is convenient when carrying luggage.")],
                    prompt="Answer using ができます / できません:",
                    options=[
                        chat_opt("o1", "はい、運転ができます。車もあります。", "Yes, I can drive. I also have a car.", "correct", "t6_pc", branch_label="Can drive", feedback="Exact noun + ができます!"),
                        chat_opt("o2", "いいえ、まだできませんが、今年練習するつもりです。", "No, not yet, though I plan to practice this year.", "correct", "t6_pc", branch_label="Plan to learn", feedback="Great combo of できません + 〜つもりです!"),
                        chat_opt("o3", "はい、運転をできます。", "Uses を instead of が.", "wrong", feedback="Always use が (or は) with できます: 運転ができます."),
                    ],
                ),
                "t6_pc": chat_turn(
                    [chat_msg("パソコンも使えますか。レポートを作ることができますか。", "Can you use a computer too? Can you make reports?")],
                    prompt="Answer about computer and report skills:",
                    options=[
                        chat_opt("o1", "はい、パソコンでレポートを作ることができます。", "Yes, I can make reports on a computer.", "correct", "t7_lang", branch_label="Can make reports", feedback="Instrumental で + 作る + ことができます!"),
                        chat_opt("o2", "はい、簡単なレポートは書くことができます。", "Yes, I can write simple reports.", "correct", "t7_lang", branch_label="Simple reports", feedback="Clean な-adj 簡単な + potential!"),
                        chat_opt("o3", "はい、レポートを作りますことができます。", "Uses ます before こと.", "wrong", feedback="Use plain dictionary form 作る before ことができます."),
                    ],
                ),
                "t7_lang": chat_turn(
                    [chat_msg("日本語の漢字も読むことができますか。", "Can you read Japanese kanji too?")],
                    prompt="Respond modestly using できます or 〜なります:",
                    options=[
                        chat_opt("o1", "少しだけ読むことができます。毎日勉強しています。", "I can read just a little. I study every day.", "correct", "t8_cook", branch_label="Read a little", feedback="Clean 少しだけ + 読むことができます!"),
                        chat_opt("o2", "まだ難しいですが、だんだん上手になります。", "It's still hard, though I'm gradually getting better.", "correct", "t8_cook", branch_label="Getting better", feedback="Clean な-adj state change 上手になります!"),
                        chat_opt("o3", "はい、漢字が読むことができます。", "Unnatural が instead of を before transitive verb.", "wrong", feedback="For 読むことができます, use を or topic は: 漢字を読むことができます."),
                    ],
                ),
                "t8_cook": chat_turn(
                    [chat_msg("パーティーの時に料理も作りますが、料理ができますか。", "We also cook for parties. Can you cook?")],
                    prompt="Share your cooking ability:",
                    options=[
                        chat_opt("o1", "はい、カレーやサラダを作ることができます。", "Yes, I can make things like curry and salad.", "correct", "t9_goal", branch_label="Curry & salad", feedback="Combines partial list や + ことができます!"),
                        chat_opt("o2", "料理はあまりできませんが、食べることは大好きです。", "I can't cook much, though I love eating!", "correct", "t9_goal", branch_label="Love eating", feedback="Playful, natural contrast with 食べること!"),
                        chat_opt("o3", "はい、料理をできます。", "Uses を instead of が.", "wrong", feedback="Say 料理ができます!"),
                    ],
                ),
                "t9_goal": chat_turn(
                    [chat_msg("面白いですね！このグループに入って、何をするつもりですか。", "Interesting! After joining this group, what do you plan to do?")],
                    prompt="Share your intention with 〜つもりです:",
                    options=[
                        chat_opt("o1", "友達とたくさん歌って、ギターが上手になるつもりです。", "I plan to sing with friends and get good at guitar.", "correct", "t10_music", branch_label="Music goal", feedback="Clean dictionary form + な-adj change 上手になる!"),
                        chat_opt("o2", "みんなと料理を作って、元気になりたいです。", "I want to cook with everyone and feel energetic.", "correct", "t10_active", branch_label="Party/cooking goal", feedback="Warm, natural goal!"),
                        chat_opt("o3", "ギターが上手になりますつもりです。", "Uses ます before つもり.", "wrong", feedback="Use plain dictionary form なる before つもりです: 上手になるつもりです."),
                    ],
                ),
                "t10_music": chat_turn(
                    [chat_msg("すばらしいですね！練習の前に、れんらくメールをおくりますね。", "Wonderful! Before practice, I'll send a reminder email.")],
                    prompt="Thank Ken and confirm you'll read it:",
                    options=[
                        chat_opt("o1", "ありがとうございます。練習の前にかならず読みます。", "Thank you. I'll definitely read it before practice.", "correct", "end_music", branch_label="Will read", feedback="Clean noun の前に pattern!"),
                        chat_opt("o2", "はい、メールを読むつもりです。よろしくお願いします。", "Yes, I plan to read the email. Nice to meet you.", "correct", "end_music", branch_label="Plan to read", feedback="Polite club-interview sign-off!"),
                        chat_opt("o3", "はい、練習前にの読みます。", "Misplaced の.", "wrong", feedback="Noun + の + 前に: 練習の前に."),
                    ],
                ),
                "t10_active": chat_turn(
                    [chat_msg("いいですね！来週のパーティーの前に、いっしょに買い物へ行きますね。", "Sounds great! Before next week's party, we'll go shopping together.")],
                    prompt="Confirm warmly:",
                    options=[
                        chat_opt("o1", "はい、パーティーの前に行きます。ありがとうございます。", "Yes, I'll go before the party. Thank you.", "correct", "end_active", branch_label="Before party", feedback="Accurate noun の前に!"),
                        chat_opt("o2", "分かりました。遅れません。楽しみです。", "Got it. I won't be late. I'm excited!", "correct", "end_active", branch_label="Excited", feedback="Friendly club acceptance reply!"),
                        chat_opt("o3", "はい、パーティーに行くつもりではない。", "Plain negative refusing the party.", "wrong", feedback="Keep polite です register: 行くつもりです / 楽しみです!"),
                    ],
                ),
                "end_music": chat_turn(
                    [chat_msg("これからどうぞよろしくお願いします！", "We look forward to working with you!")],
                    is_end=True,
                    end_summary="You nailed potential ことができます, ができます, 〜前に, and 〜つもりです!",
                ),
                "end_active": chat_turn(
                    [chat_msg("はい、よろしくお願いします！", "Yes, looking forward to it!")],
                    is_end=True,
                    end_summary="Great club interview with natural modesty and clear goals!",
                ),
            },
        ),
        # ------------------------------------------------------------------
        # CHAT-N5-70-02: Deep Hobby Swap (11 turns, 2 endings)
        # ------------------------------------------------------------------
        _chat(
            "CHAT-N5-70-02",
            "Deep Hobby Swap",
            "You and Lisa have a relaxed deep chat swapping hobbies, favorite gear, seasonal spots, and future plans.",
            "Lisa",
            "L",
            "Friend",
            {
                "t1": chat_turn(
                    [chat_msg("休みの日は何をしますか。趣味は何ですか。", "What do you do on days off? What is your hobby?")],
                    prompt="Introduce your hobby using 趣味は [V-dict] ことです:",
                    options=[
                        chat_opt("o1", "趣味は写真を撮ることです。", "My hobby is taking photos.", "correct", "t2_photo", branch_label="Photos (こと)", feedback="Exact nominalization: [V-dict] ことです!"),
                        chat_opt("o2", "趣味は山に登ることです。", "My hobby is climbing mountains.", "correct", "t2_mount", branch_label="Mountains (こと)", feedback="Clean dictionary form 登る + ことです!"),
                        chat_opt("o3", "趣味は写真を撮るです。", "Missing こと nominalizer before です.", "wrong", feedback="Always nominalize a verb before です with こと: 撮ることです!"),
                    ],
                ),
                "t2_photo": chat_turn(
                    [chat_msg("きれいですね！どんな写真を撮りますか。", "Pretty! What kinds of photos do you take?")],
                    prompt="Describe them using a plain verb noun modifier:",
                    options=[
                        chat_opt("o1", "春にさく花やきれいな山の写真を撮ります。", "I take photos of flowers blooming in spring and pretty mountains.", "correct", "t3_gear", branch_label="Spring flowers", feedback="Clean relative clause さく花!"),
                        chat_opt("o2", "町を歩く人や古いたてものの写真を撮ります。", "I take photos of people walking in town and old buildings.", "correct", "t3_gear", branch_label="Street photos", feedback="Great plain dictionary-form modifier 歩く人!"),
                        chat_opt("o3", "さきます花の写真を撮ります。", "Uses ます inside noun modifier.", "wrong", feedback="Use plain dictionary form before a noun: さく花."),
                    ],
                ),
                "t2_mount": chat_turn(
                    [chat_msg("いいですね！どの山によく登りますか。", "Nice! Which mountains do you often climb?")],
                    prompt="Describe a mountain using a plain verb modifier:",
                    options=[
                        chat_opt("o1", "家から見える小さい山によく登ります。", "I often climb a small mountain visible from my house.", "correct", "t3_gear", branch_label="Local mountain", feedback="Natural plain modifier 見える + 山!"),
                        chat_opt("o2", "秋に赤い木のはがきれいな山に登ります。", "I climb mountains with pretty red leaves in autumn.", "correct", "t3_gear", branch_label="Autumn leaves", feedback="Clean seasonal description with 秋!"),
                        chat_opt("o3", "見えます山に登ります。", "Uses ます inside noun modifier.", "wrong", feedback="Use plain form before nouns: 見える山."),
                    ],
                ),
                "t3_gear": chat_turn(
                    [chat_msg("どんなカメラを使っていますか。スマホですか。", "What kind of camera do you use? Your phone?")],
                    prompt="Answer about your camera or phone:",
                    options=[
                        chat_opt("o1", "小さいカメラを使っています。散歩の時に便利です。", "I use a small camera. It's convenient on walks.", "correct", "t4_lisa", branch_label="Small camera", feedback="Clean な-adj 便利 + 散歩!"),
                        chat_opt("o2", "いつも使うスマホで撮っています。とても簡単です。", "I take them with the phone I always use. It's very simple.", "correct", "t4_lisa", branch_label="Phone", feedback="Plain modifier 使うスマホ + 簡単!"),
                        chat_opt("o3", "いつも使いますスマホです。", "Uses ます inside noun modifier.", "wrong", feedback="Use plain dictionary form: 使うスマホ."),
                    ],
                ),
                "t4_lisa": chat_turn(
                    [chat_msg("私の趣味はコインと古いカードを集めることです。", "My hobby is collecting coins and old cards.")],
                    prompt="React warmly and ask about her collection:",
                    options=[
                        chat_opt("o1", "面白いですね！どのくらい集めていますか。", "That's interesting! About how many have you collected?", "correct", "t5_more", branch_label="Ask how many", feedback="Natural ongoing/resultant state 集めています!"),
                        chat_opt("o2", "コインを集めることは楽しいですね。どこで買いますか。", "Collecting coins is fun! Where do you buy them?", "correct", "t5_more", branch_label="Ask where", feedback="Accurate nominalization 集めること!"),
                        chat_opt("o3", "コインを集めるは楽しいです。", "Missing こと nominalizer before は.", "wrong", feedback="Nominalize the verb with こと: 集めることは楽しいです."),
                    ],
                ),
                "t5_more": chat_turn(
                    [chat_msg("もう百枚ぐらいあります！旅行で買うことが多いです。ほかに趣味はありますか。", "I have about 100 already! I often buy them when traveling. Do you have other hobbies?")],
                    prompt="Share a second hobby using 〜ことです:",
                    options=[
                        chat_opt("o1", "音楽を聞くことと、本を読むことです。", "Listening to music and reading books.", "correct", "t6_read", branch_label="Music & reading", feedback="Parallel nominalization with と!"),
                        chat_opt("o2", "川の近くを散歩することです。", "Taking walks near the river.", "correct", "t6_walk", branch_label="River walks", feedback="Clean 散歩 + こと!"),
                        chat_opt("o3", "本を読むと音楽を聞くです。", "Missing こと before です.", "wrong", feedback="Add こと after dictionary-form verbs: 本を読むことです."),
                    ],
                ),
                "t6_read": chat_turn(
                    [chat_msg("どんな本を読みますか。", "What kind of books do you read?")],
                    prompt="Describe with a plain verb modifier:",
                    options=[
                        chat_opt("o1", "日本で買う本や、友達が教える本を読みます。", "I read books I buy in Japan and books friends recommend.", "correct", "t7_skill", branch_label="JP & friend books", feedback="Nice double noun modification: 買う本 / 教える本!"),
                        chat_opt("o2", "寝る前に読む短い本が好きです。", "I like short books I read before sleeping.", "correct", "t7_skill", branch_label="Bedtime books", feedback="Combines 寝る前に + modifier 読む短い本!"),
                        chat_opt("o3", "寝ます前に読む本です。", "Uses ます before 前に.", "wrong", feedback="Use plain form before 前に: 寝る前に."),
                    ],
                ),
                "t6_walk": chat_turn(
                    [chat_msg("いいですね！朝と夜、いつ散歩しますか。", "Nice! Morning or night, when do you walk?")],
                    prompt="Explain when and how the season affects the walk:",
                    options=[
                        chat_opt("o1", "朝は静かですから、仕事の前に散歩します。", "Mornings are quiet, so I walk before work.", "correct", "t7_skill", branch_label="Morning walk", feedback="Combines quiet な-adj + 仕事の前に!"),
                        chat_opt("o2", "春はあたたかくなりますから、朝散歩します。", "Spring gets warm, so I walk in the morning.", "correct", "t7_skill", branch_label="Spring walk", feedback="Clean state change あたたかくなります!"),
                        chat_opt("o3", "春はあたたかいなります。", "Missing く change on い-adj.", "wrong", feedback="い-adjectives change い → く before なります: あたたかくなります."),
                    ],
                ),
                "t7_skill": chat_turn(
                    [chat_msg("だんだん上手になりますね。日本語も書くことができますか。", "You're steadily getting better. Can you write Japanese too?")],
                    prompt="Answer modestly using ことができます:",
                    options=[
                        chat_opt("o1", "簡単なにっきを少し書くことができます。", "I can write a simple diary a little.", "correct", "t8_plan", branch_label="Simple diary", feedback="Clean potential ことができます!"),
                        chat_opt("o2", "はい、少しできますが、もっと練習するつもりです。", "Yes, a little, though I plan to practice more.", "correct", "t8_plan", branch_label="Plan to practice", feedback="Natural modesty + 〜つもりです!"),
                        chat_opt("o3", "はい、書くことができませんが、書きます。", "Contradictory ability claim.", "wrong", feedback="Use 少し書くことができます."),
                    ],
                ),
                "t8_plan": chat_turn(
                    [chat_msg("つぎの休みに、どこへ行くつもりですか。", "Where do you plan to go on your next holiday?")],
                    prompt="Share a seasonal outing plan with 〜つもりです:",
                    options=[
                        chat_opt("o1", "秋に京都へ行って、きれいな花とてらの写真を撮るつもりです。", "I plan to go to Kyoto in autumn and photograph pretty flowers and temples.", "correct", "t9_photo_plan", branch_label="Kyoto autumn", feedback="Combines て-chain + 撮るつもりです!"),
                        chat_opt("o2", "春に富士山を見に行くつもりです。", "I plan to go see Mt. Fuji in spring.", "correct", "t9_mount_plan", branch_label="Mt. Fuji spring", feedback="Clean purpose に + 行くつもりです!"),
                        chat_opt("o3", "春に行くますつもりです。", "Uses ます before つもり.", "wrong", feedback="Use plain dictionary form before つもりです: 行くつもりです."),
                    ],
                ),
                "t9_photo_plan": chat_turn(
                    [chat_msg("京都、いいですね！秋は涼しくなりますから、散歩にいいですね。", "Kyoto sounds great! Autumn gets cool, so it's great for walking.")],
                    prompt="Offer to show Lisa your photos afterwards:",
                    options=[
                        chat_opt("o1", "はい、帰ってから、撮る写真を見せますね。", "Yes, after I return, I'll show you the photos.", "correct", "t10_close", branch_label="Show photos", feedback="Warm friend promise!"),
                        chat_opt("o2", "ありがとうございます。リサさんも京都へ行く前にれんらくしてください。", "Thanks! Please message me before you go to Kyoto too.", "correct", "t10_close", branch_label="Message before trip", feedback="Exact dictionary form 行く + 前に!"),
                        chat_opt("o3", "はい、秋は涼しいなりますね。", "Missing く on い-adj.", "wrong", feedback="Drop い and add く: 涼しくなります."),
                    ],
                ),
                "t9_mount_plan": chat_turn(
                    [chat_msg("富士山ですか！さくらと富士山は本当にきれいになりますね。", "Mt. Fuji? Cherry blossoms and Mt. Fuji get really pretty.")],
                    prompt="Agree warmly using 〜なります:",
                    options=[
                        chat_opt("o1", "はい、春はさくらがさいて、とてもきれいになります。", "Yes, in spring cherry blossoms bloom and it becomes very pretty.", "correct", "t10_close", branch_label="Cherry blossoms", feedback="Clean な-adj change きれいになります!"),
                        chat_opt("o2", "はい、いい天気になりますから、写真を撮るつもりです。", "Yes, it'll be nice weather, so I plan to take photos.", "correct", "t10_close", branch_label="Nice weather", feedback="Clean noun + になります!"),
                        chat_opt("o3", "はい、とてもきれいくなります。", "Treats きれい as い-adjective.", "wrong", feedback="きれい is a な-adjective → きれいになります!"),
                    ],
                ),
                "t10_close": chat_turn(
                    [chat_msg("今日、たくさん話して楽しかったです！", "It was fun talking so much today!")],
                    prompt="Wrap up the hobby swap:",
                    options=[
                        chat_opt("o1", "私も楽しかったです。また趣味の話をしたいです。", "Me too! I'd love to talk about hobbies again.", "correct", "end_photo", branch_label="Talk again", feedback="Warm, natural closing!"),
                        chat_opt("o2", "ありがとうございます。つぎの休みにまた会いますね。", "Thank you! See you on the next day off.", "correct", "end_outdoor", branch_label="See you soon", feedback="Friendly wrap-up!"),
                        chat_opt("o3", "はい、楽しいでした。", "Invalid past い-adj form.", "wrong", feedback="Always say 楽しかったです!"),
                    ],
                ),
                "end_photo": chat_turn(
                    [chat_msg("はい！写真、楽しみにしていますね。", "Yes! I look forward to seeing your photos.")],
                    is_end=True,
                    end_summary="You nailed 趣味は〜ことです, plain verb noun modifiers, and seasonal 〜なります!",
                ),
                "end_outdoor": chat_turn(
                    [chat_msg("またね！", "See you!")],
                    is_end=True,
                    end_summary="Natural, deep hobby conversation with real branching!",
                ),
            },
        ),
        # ------------------------------------------------------------------
        # CHAT-N5-70-03: Daily Habits & Prep Sequences (11 turns, 2 endings)
        # ------------------------------------------------------------------
        _chat(
            "CHAT-N5-70-03",
            "Daily Habits & Prep Sequences",
            "You and your roommate Emma compare morning, mealtime, study, and bedtime routines using 前に and dictionary-form modifiers.",
            "Emma",
            "E",
            "Roommate",
            {
                "t1": chat_turn(
                    [chat_msg("毎日、朝起きてからはじめに何をしますか。", "Every day, after waking up, what do you do first?")],
                    prompt="Explain your morning routine using 前に:",
                    options=[
                        chat_opt("o1", "朝ご飯を食べる前に、水を飲みます。", "Before eating breakfast, I drink water.", "correct", "t2_water", branch_label="Drink water (前に)", feedback="Exact dictionary form 食べる + 前に!"),
                        chat_opt("o2", "仕事の前に、かおを洗って、歯をみがきます。", "Before work, I wash my face and brush my teeth.", "correct", "t2_work", branch_label="Wash & brush", feedback="Accurate noun の前に + て-chain!"),
                        chat_opt("o3", "食べるます前に、水を飲みます。", "Uses polite ます before 前に.", "wrong", feedback="Always use plain dictionary form before 前に: 食べる前に."),
                    ],
                ),
                "t2_water": chat_turn(
                    [chat_msg("いいですね！コーヒーも飲みますか。", "Nice! Do you drink coffee too?")],
                    prompt="Answer using a plain verb noun modifier:",
                    options=[
                        chat_opt("o1", "はい、朝飲むコーヒーが大好きです。", "Yes, I love the coffee I drink in the morning.", "correct", "t3_food", branch_label="Morning coffee", feedback="Clean relative clause 飲むコーヒー!"),
                        chat_opt("o2", "いいえ、朝は紅茶か水を飲むことが多いです。", "No, in the morning I often drink black tea or water.", "correct", "t3_food", branch_label="Tea or water", feedback="Clean nominalization 飲むこと!"),
                        chat_opt("o3", "はい、飲みますコーヒーが大好きです。", "Uses ます inside noun modifier.", "wrong", feedback="Use plain dictionary form before nouns: 飲むコーヒー."),
                    ],
                ),
                "t2_work": chat_turn(
                    [chat_msg("毎日早いですね！出かける前に、いつも鞄に何を入れますか。", "So early every day! Before going out, what do you always put in your bag?")],
                    prompt="List what you pack before leaving:",
                    options=[
                        chat_opt("o1", "出かける前に、さいふとスマホと鍵を入れます。", "Before going out, I put in my wallet, phone, and keys.", "correct", "t3_food", branch_label="Daily essentials", feedback="Exact dictionary form 出かける + 前に!"),
                        chat_opt("o2", "雨の日は、出かける前に傘を持ちます。", "On rainy days, I take an umbrella before leaving.", "correct", "t3_food", branch_label="Rainy days", feedback="Natural routine with 前に!"),
                        chat_opt("o3", "出かけ前にの、さいふを入れます。", "Misplaced の after verb.", "wrong", feedback="Verbs go directly in dictionary form before 前に: 出かける前に."),
                    ],
                ),
                "t3_food": chat_turn(
                    [chat_msg("昼ご飯はいつも作りますか。外で買いますか。", "Do you always make lunch or buy it outside?")],
                    prompt="Answer using a plain verb noun modifier:",
                    options=[
                        chat_opt("o1", "近くのコンビニで買うパンやサラダを食べます。", "I eat bread and salad I buy at the nearby store.", "correct", "t4_prep", branch_label="Buy at store", feedback="Clean noun modifier 買うパン!"),
                        chat_opt("o2", "夜、私が作る料理を昼に食べます。", "I eat food I cook at night for lunch.", "correct", "t4_prep", branch_label="Cook at night", feedback="Natural relative clause 作る料理!"),
                        chat_opt("o3", "買いますパンを食べます。", "Uses polite ます before noun.", "wrong", feedback="Always use plain dictionary form before nouns: 買うパン."),
                    ],
                ),
                "t4_prep": chat_turn(
                    [chat_msg("食べる前に手を洗いますか。大事なことですね。", "Do you wash your hands before eating? That's important.")],
                    prompt="Agree and mention another prep step:",
                    options=[
                        chat_opt("o1", "はい、かならず洗います。料理をする前にも洗います。", "Yes, always. I wash them before cooking too.", "correct", "t5_study", branch_label="Before cooking", feedback="Clean dictionary form する + 前にも!"),
                        chat_opt("o2", "はい、洗います。ご飯の前は机もきれいにします。", "Yes, I do. Before meals I also clean the table.", "correct", "t5_study", branch_label="Clean desk", feedback="Exact noun の前 + きれいにします!"),
                        chat_opt("o3", "はい、食べるます前に洗います。", "Uses ます before 前に.", "wrong", feedback="Use plain dictionary form: 食べる前に."),
                    ],
                ),
                "t5_study": chat_turn(
                    [chat_msg("日本へ行く前に、毎日どのくらい勉強しますか。", "Before going to Japan, how much do you study every day?")],
                    prompt="Share your study duration and intention:",
                    options=[
                        chat_opt("o1", "毎日一時間ぐらい勉強するつもりです。", "I plan to study about one hour every day.", "correct", "t6_jp", branch_label="1 hour plan", feedback="Exact する + つもりです!"),
                        chat_opt("o2", "寝る前に、三十分ぐらい漢字を練習します。", "Before sleeping, I practice kanji for about 30 minutes.", "correct", "t6_jp", branch_label="30 min kanji", feedback="Smooth combo of 寝る前に + duration!"),
                        chat_opt("o3", "毎日勉強しますつもりです。", "Uses ます before つもり.", "wrong", feedback="Use plain dictionary form する before つもりです: 勉強するつもりです."),
                    ],
                ),
                "t6_jp": chat_turn(
                    [chat_msg("すごいですね！だんだん漢字が分かるようになりますか。", "Amazing! Are you gradually able to understand kanji?")],
                    prompt="Confirm progress using 〜なります:",
                    options=[
                        chat_opt("o1", "はい、少しずつ分かるようになります。", "Yes, I'm gradually able to understand it.", "correct", "t7_night", branch_label="Get to know kanji", feedback="Natural state change 〜なります!"),
                        chat_opt("o2", "はい、とても読むことが簡単になります。", "Yes, reading is becoming very simple.", "correct", "t7_night", branch_label="Becomes simple", feedback="Clean な-adj change 簡単になります!"),
                        chat_opt("o3", "はい、とても簡単くなります。", "Treats 簡単 as an い-adjective.", "wrong", feedback="簡単 is a な-adjective → 簡単になります!"),
                    ],
                ),
                "t7_night": chat_turn(
                    [chat_msg("夜、寝る前に何をしますか。", "At night, what do you do before going to sleep?")],
                    prompt="Describe your bedtime routine with 前に:",
                    options=[
                        chat_opt("o1", "寝る前に、本を読みます。静かな音楽も聞きます。", "Before sleeping, I read a book and listen to quiet music.", "correct", "t8_bed_a", branch_label="Read & music", feedback="Natural calm bedtime routine!"),
                        chat_opt("o2", "寝る前に、にっきを書くつもりです。でも、スマホは見ないつもりです。", "Before sleeping, I plan to write a diary, and not look at my phone.", "correct", "t8_bed_b", branch_label="Diary, no phone", feedback="Great pair of V-dict + V-ない つもりです!"),
                        chat_opt("o3", "寝ます前に、本を読みます。", "Uses polite ます before 前に.", "wrong", feedback="Use plain dictionary form: 寝る前に."),
                    ],
                ),
                "t8_bed_a": chat_turn(
                    [chat_msg("いいですね！静かな音楽を聞くと、よく寝ることができますか。", "Nice! When you listen to quiet music, can you sleep well?")],
                    prompt="Confirm using ことができます or 〜なります:",
                    options=[
                        chat_opt("o1", "はい、早く寝ることができます。", "Yes, I can fall asleep quickly.", "correct", "t9_weekend", branch_label="Sleep fast", feedback="Exact dictionary form 寝る + ことができます!"),
                        chat_opt("o2", "はい、とても元気になります。", "Yes, I become very energetic.", "correct", "t9_weekend", branch_label="Feel energetic", feedback="Clean な-adj change 元気になります!"),
                        chat_opt("o3", "はい、早く寝ますことができます。", "Uses ます before こと.", "wrong", feedback="Use dictionary form: 寝ることができます."),
                    ],
                ),
                "t8_bed_b": chat_turn(
                    [chat_msg("スマホを見ないのはいいことですね！私もそうするつもりです。", "Not looking at your phone is a great habit! I plan to do that too.")],
                    prompt="Encourage Emma using 〜なります:",
                    options=[
                        chat_opt("o1", "はい、目も楽になりますよ。", "Yes, your eyes feel relaxed too!", "correct", "t9_weekend", branch_label="Easy on eyes", feedback="Clean な-adj change 楽になります!"),
                        chat_opt("o2", "朝、起きるのが早くなりますよ。", "You'll wake up earlier in the morning too!", "correct", "t9_weekend", branch_label="Wake earlier", feedback="Clean い-adj change 早くなります!"),
                        chat_opt("o3", "朝、起きるが早いなります。", "Missing く on い-adj and nominalizer.", "wrong", feedback="Use 早くなります!"),
                    ],
                ),
                "t9_weekend": chat_turn(
                    [chat_msg("休みの日は、友達に会う前に何をしますか。", "On days off, what do you do before meeting friends?")],
                    prompt="Share a weekend prep habit:",
                    options=[
                        chat_opt("o1", "友達に会う前に、部屋をきれいにします。", "Before meeting friends, I clean my room.", "correct", "t10_close", branch_label="Clean room", feedback="Clean dictionary form 会う + 前に!"),
                        chat_opt("o2", "会う前に、シャワーを浴びて、ふくをえらびます。", "Before meeting, I take a shower and pick my clothes.", "correct", "t10_close", branch_label="Shower & dress", feedback="Natural prep sequence with 前に!"),
                        chat_opt("o3", "友達を会う前に、シャワーを浴びます。", "Uses を instead of に with 会う.", "wrong", feedback="Meeting someone always takes に: 友達に会う前に."),
                    ],
                ),
                "t10_close": chat_turn(
                    [chat_msg("明日の朝も早いですから、そろそろ寝る時間ですね。", "Tomorrow morning is early too, so it's almost bedtime.")],
                    prompt="Say good night and mention what you'll do before sleeping:",
                    options=[
                        chat_opt("o1", "はい、寝る前にドアを閉めて寝ます。おやすみなさい。", "Yes, before sleeping I'll close the door. Good night.", "correct", "end_night", branch_label="Night prep", feedback="Clean 前に + て-chain + sign-off!"),
                        chat_opt("o2", "はい、明日は七時に起きるつもりです。おやすみなさい。", "Yes, I plan to wake up at 7:00 tomorrow. Good night.", "correct", "end_morning", branch_label="Wake at 7", feedback="Exact 〜つもりです!"),
                        chat_opt("o3", "はい、起きるつもりではない。", "Plain negative fragment.", "wrong", feedback="Close warmly with polite です: 起きるつもりです。おやすみなさい。"),
                    ],
                ),
                "end_night": chat_turn(
                    [chat_msg("おやすみなさい！いいゆめを。", "Good night! Sweet dreams.")],
                    is_end=True,
                    end_summary="You kept dictionary form razor-sharp before 前に, こと, and nouns!",
                ),
                "end_morning": chat_turn(
                    [chat_msg("おやすみなさい。また明日！", "Good night. See you tomorrow!")],
                    is_end=True,
                    end_summary="Natural daily-routine chat with zero untaught grammar!",
                ),
            },
        ),
        # ------------------------------------------------------------------
        # CHAT-N5-70-04: Seasonal Changes & Travel Plans (11 turns, 2 endings)
        # ------------------------------------------------------------------
        _chat(
            "CHAT-N5-70-04",
            "Seasonal Changes & Travel Plans",
            "You and John chat about all four seasons, how towns and weather change, and your seasonal travel plans.",
            "John",
            "J",
            "Friend",
            {
                "t1": chat_turn(
                    [chat_msg("もうすぐ冬ですね。冬はだんだん寒くなりますね。", "It's almost winter. It gradually gets cold in winter, doesn't it?")],
                    prompt="Respond about winter or spring using い→くなります:",
                    options=[
                        chat_opt("o1", "はい、冬は寒いですが、春はあたたかくなります。", "Yes, winter is cold, though spring gets warm.", "correct", "t2_spring", branch_label="Spring warms", feedback="Clean contrast が + い→くなります!"),
                        chat_opt("o2", "はい、冬は寒くなりますが、スキーをすることができます。", "Yes, winter gets cold, though we can ski.", "correct", "t2_winter", branch_label="Winter skiing", feedback="Natural contrast + スキー + ことができます!"),
                        chat_opt("o3", "はい、冬は寒いなりますね。", "Missing く change on い-adj.", "wrong", feedback="い-adjectives change い → く before なります: 寒くなります."),
                    ],
                ),
                "t2_spring": chat_turn(
                    [chat_msg("春はいいですね！町はどうなりますか。", "Spring is nice! How does the town become?")],
                    prompt="Describe spring changes using 〜なります:",
                    options=[
                        chat_opt("o1", "さくらがさいて、町がとてもきれいになります。", "Cherry blossoms bloom and the town becomes very pretty.", "correct", "t3_spring_plan", branch_label="Pretty town", feedback="Clean さくら + な-adj change きれいになります!"),
                        chat_opt("o2", "人がふえて、少し賑やかになります。", "More people come and it becomes a little lively.", "correct", "t3_spring_plan", branch_label="Lively town", feedback="Clean な-adj change 賑やかになります!"),
                        chat_opt("o3", "町がとてもきれいくなります。", "Treats きれい as an い-adjective.", "wrong", feedback="きれい is a な-adjective → きれいになります!"),
                    ],
                ),
                "t2_winter": chat_turn(
                    [chat_msg("私はスキーができません。冬の旅行はどこへ行きますか。", "I can't ski. Where do you go on winter trips?")],
                    prompt="Talk about winter travel plans using 〜つもりです:",
                    options=[
                        chat_opt("o1", "雪が多い山へ行くつもりです。", "I plan to go to a mountain with lots of snow.", "correct", "t3_winter_plan", branch_label="Snow mountain", feedback="Exact dictionary form 行く + つもりです!"),
                        chat_opt("o2", "冬はあまり出かけないで、あたたかい家で本を読むつもりです。", "In winter I plan not to go out much and to read at home.", "correct", "t3_winter_plan", branch_label="Cozy winter", feedback="Clean negative 〜ないで + 読むつもりです!"),
                        chat_opt("o3", "雪の山へ行きますつもりです。", "Uses ます before つもり.", "wrong", feedback="Use plain dictionary form: 行くつもりです."),
                    ],
                ),
                "t3_spring_plan": chat_turn(
                    [chat_msg("さくらを見る人がふえますね。駅はこみますか。", "More people come to see cherry blossoms. Does the station get crowded?")],
                    prompt="Confirm crowds and mention when you go:",
                    options=[
                        chat_opt("o1", "はい、昼はとてもこみますから、朝早く行くつもりです。", "Yes, daytime gets very crowded, so I plan to go early.", "correct", "t4_summer", branch_label="Go early", feedback="Clean reason から + 行くつもりです!"),
                        chat_opt("o2", "夜は少し静かになりますから、夜に見るつもりです。", "Night gets a bit quiet, so I plan to view them at night.", "correct", "t4_summer", branch_label="Night view", feedback="Clean な-adj change 静かになります!"),
                        chat_opt("o3", "はい、夜はとても静かくなります。", "Treats 静か as an い-adjective.", "wrong", feedback="静か is a な-adjective → 静かになります!"),
                    ],
                ),
                "t3_winter_plan": chat_turn(
                    [chat_msg("冬はスキーの前に、コートや靴を買わなければなりませんね。", "Before skiing in winter, you have to buy coats and shoes.")],
                    prompt="Respond about winter shopping with 前に:",
                    options=[
                        chat_opt("o1", "はい、行く前に買うつもりです。", "Yes, I plan to buy them before going.", "correct", "t4_summer", branch_label="Buy before trip", feedback="Exact 行く前に + 買うつもりです!"),
                        chat_opt("o2", "いいえ、もう持っているので、買わないつもりです。", "No, I already have them, so I plan not to buy any.", "correct", "t4_summer", branch_label="Not buying", feedback="Clean negative intention V-ない つもりです!"),
                        chat_opt("o3", "はい、行きます前に買います。", "Uses ます before 前に.", "wrong", feedback="Always use dictionary form before 前に: 行く前に."),
                    ],
                ),
                "t4_summer": chat_turn(
                    [chat_msg("夏はどうですか。夏はとても暑くなりますね。", "What about summer? Summer gets very hot, right?")],
                    prompt="Share a summer plan using 〜つもりです:",
                    options=[
                        chat_opt("o1", "はい、暑いので、海で泳ぐつもりです。", "Yes, it's hot, so I plan to swim in the sea.", "correct", "t5_sea", branch_label="Swim in sea", feedback="Clean 泳ぐ + つもりです!"),
                        chat_opt("o2", "夏は高い山へ登るつもりです。山の上は涼しいですから。", "I plan to climb a high mountain in summer, because it's cool up there.", "correct", "t5_sea", branch_label="Cool mountain", feedback="Clean reason から + 登るつもりです!"),
                        chat_opt("o3", "夏はとても暑いなります。", "Missing く on い-adj.", "wrong", feedback="Change い to く before なります: 暑くなります."),
                    ],
                ),
                "t5_sea": chat_turn(
                    [chat_msg("川や海で泳ぐことができますか。", "Can you swim in rivers or the sea?")],
                    prompt="Answer using potential ことができます:",
                    options=[
                        chat_opt("o1", "はい、泳ぐことができます。とても好きです。", "Yes, I can swim. I like it a lot.", "correct", "t6_autumn", branch_label="Can swim", feedback="Clean 泳ぐことができます!"),
                        chat_opt("o2", "あまり上手ではありませんが、少し泳ぐことができます。", "I'm not very good, though I can swim a little.", "correct", "t6_autumn", branch_label="Swim a little", feedback="Natural modest potential!"),
                        chat_opt("o3", "はい、泳いでことができます。", "Uses て-form before こと.", "wrong", feedback="Use dictionary form: 泳ぐことができます."),
                    ],
                ),
                "t6_autumn": chat_turn(
                    [chat_msg("秋は涼しくなりますね。秋の食べ物は何が好きですか。", "Autumn gets cool, doesn't it? What autumn foods do you like?")],
                    prompt="Mention autumn food and color changes:",
                    options=[
                        chat_opt("o1", "果物と野菜が好きです。木のはが赤くなりますね。", "I like fruit and vegetables. The leaves turn red, right?", "correct", "t7_photos", branch_label="Red leaves", feedback="Clean color い-adj change 赤くなります!"),
                        chat_opt("o2", "美味しい食べ物がふえますから、秋が大好きです。", "Delicious food increases, so I love autumn.", "correct", "t7_photos", branch_label="More food", feedback="Clean seasonal reason から!"),
                        chat_opt("o3", "木のはが赤いなりますね。", "Missing く change on い-adj.", "wrong", feedback="Drop い and add く: 赤くなります."),
                    ],
                ),
                "t7_photos": chat_turn(
                    [chat_msg("旅行で写真を撮るのも楽しいですね。", "Taking photos on trips is fun too, right?")],
                    prompt="Respond about your travel photos with noun modification:",
                    options=[
                        chat_opt("o1", "はい、旅行で見る花や川の写真を撮るつもりです。", "Yes, I plan to photograph flowers and rivers I see on the trip.", "correct", "t8_trans", branch_label="Nature photos", feedback="Clean relative clause 見る花 + 撮るつもりです!"),
                        chat_opt("o2", "私の趣味は写真を撮ることですから、カメラをかならず持ちます。", "My hobby is taking photos, so I'll definitely bring a camera.", "correct", "t8_trans", branch_label="Hobby link", feedback="Recycles 趣味は〜ことです cleanly!"),
                        chat_opt("o3", "趣味は写真を撮るですから、カメラを持ちます。", "Missing こと nominalizer.", "wrong", feedback="Add こと: 写真を撮ることです."),
                    ],
                ),
                "t8_trans": chat_turn(
                    [chat_msg("旅行の時は、電車で行きますか。運転して行きますか。", "When traveling, do you go by train or drive?")],
                    prompt="Answer about transport and driving ability:",
                    options=[
                        chat_opt("o1", "運転ができますから、車で行くつもりです。", "I can drive, so I plan to go by car.", "correct", "t9_prep", branch_label="Drive by car", feedback="Clean ができます + 行くつもりです!"),
                        chat_opt("o2", "運転はできませんが、電車は便利です。", "I can't drive, though the train is convenient.", "correct", "t9_prep", branch_label="Take train", feedback="Accurate contrast は + できません!"),
                        chat_opt("o3", "運転をできますから、車で行きます。", "Uses を instead of が with できます.", "wrong", feedback="Always use が (or は) with できます: 運転ができます."),
                    ],
                ),
                "t9_prep": chat_turn(
                    [chat_msg("旅行の前に、ホテルは早くきめますか。", "Before the trip, do you decide on the hotel early?")],
                    prompt="Say why you book early using から or 前に:",
                    options=[
                        chat_opt("o1", "遅い時は高くなりますから、早くきめます。", "It gets expensive when it's late, so I decide early.", "correct", "t10_close", branch_label="Gets expensive", feedback="Clean い→くなります + reason から!"),
                        chat_opt("o2", "旅行の一かげつ前にきめるつもりです。", "I plan to decide one month before the trip.", "correct", "t10_close", branch_label="1 month before", feedback="Exact noun の前に + きめるつもりです!"),
                        chat_opt("o3", "遅い時は高いなります。", "Missing く on い-adj.", "wrong", feedback="Use 高くなります!"),
                    ],
                ),
                "t10_close": chat_turn(
                    [chat_msg("いいですね！旅行の後で、また写真を見せてください。", "Nice! Please show me the photos again after your trip.")],
                    prompt="Promise to show photos and say goodbye:",
                    options=[
                        chat_opt("o1", "はい、かならず見せます。またれんらくしますね。", "Yes, I definitely will. I'll message you again.", "correct", "end_spring_aut", branch_label="Will show", feedback="Natural, friendly closing!"),
                        chat_opt("o2", "はい、また話すつもりです。ありがとうございます。", "Yes, I plan to talk again. Thank you.", "correct", "end_summer_win", branch_label="Talk soon", feedback="Clean wrap-up using 〜つもりです!"),
                        chat_opt("o3", "いいえ、見せません。", "Bluntly refuses after agreeing.", "wrong", feedback="Accept warmly: はい、かならず見せます!"),
                    ],
                ),
                "end_spring_aut": chat_turn(
                    [chat_msg("ありがとうございます！楽しみにしています。", "Thanks! I'm looking forward to it.")],
                    is_end=True,
                    end_summary="You nailed seasonal state changes (い→くなります / な→になります) and travel plans!",
                ),
                "end_summer_win": chat_turn(
                    [chat_msg("はい！またね。", "Yes! See you!")],
                    is_end=True,
                    end_summary="Great seasonal travel chat across all four seasons!",
                ),
            },
        ),
        # ------------------------------------------------------------------
        # CHAT-N5-70-05: Future Plans After University (11 turns, 2 endings)
        # ------------------------------------------------------------------
        _chat(
            "CHAT-N5-70-05",
            "Future Plans After University",
            "Tanaka asks about your graduation plans, career goals, life in Japan, and how you will keep improving.",
            "Tanaka-san",
            "T",
            "Advisor",
            {
                "t1": chat_turn(
                    [chat_msg("こんにちは。大学が終わって、しょうらい何をするつもりですか。", "Hello. After university finishes, what do you plan to do in the future?")],
                    prompt="Share your main goal using 〜つもりです:",
                    options=[
                        chat_opt("o1", "日本へ旅行して、それから働くつもりです。", "I plan to travel to Japan, and then work.", "correct", "t2_japan", branch_label="Travel to Japan", feedback="Clean て-chain + dictionary form 働くつもりです!"),
                        chat_opt("o2", "会社員になるつもりです。日本で働きたいです。", "I plan to become a company employee. I want to work in Japan.", "correct", "t2_career", branch_label="Become employee", feedback="Exact noun + になるつもりです!"),
                        chat_opt("o3", "会社員になりますつもりです。", "Uses ます before つもり.", "wrong", feedback="Use plain dictionary form なる before つもりです: なるつもりです."),
                    ],
                ),
                "t2_japan": chat_turn(
                    [chat_msg("いいですね！日本のどこへ行くつもりですか。", "Nice! Where in Japan do you plan to go?")],
                    prompt="Name cities and places you plan to visit:",
                    options=[
                        chat_opt("o1", "東京と京都と大阪へ行くつもりです。", "I plan to go to Tokyo, Kyoto, and Osaka.", "correct", "t3_lang", branch_label="Big 3 cities", feedback="Clean list と + 行くつもりです!"),
                        chat_opt("o2", "静かな町や、富士山がある所へ行くつもりです。", "I plan to go to quiet towns and places where Mt. Fuji is.", "correct", "t3_lang", branch_label="Quiet & Fuji", feedback="Natural plain modifier ある所!"),
                        chat_opt("o3", "東京へ行きますつもりです。", "Uses ます before つもり.", "wrong", feedback="Use dictionary form: 行くつもりです."),
                    ],
                ),
                "t2_career": chat_turn(
                    [chat_msg("すごいですね！どんな会社で働きたいですか。", "Awesome! What kind of company do you want to work at?")],
                    prompt="Describe the company using a plain modifier or adjective:",
                    options=[
                        chat_opt("o1", "日本語を使う会社で働きたいです。", "I want to work at a company that uses Japanese.", "correct", "t3_lang", branch_label="Uses Japanese", feedback="Clean plain verb modifier 使う会社!"),
                        chat_opt("o2", "外国の人が多い会社で働くつもりです。", "I plan to work at a company with many international people.", "correct", "t3_lang", branch_label="International", feedback="Accurate relative clause 多い会社!"),
                        chat_opt("o3", "日本語を使います会社です。", "Uses ます inside noun modifier.", "wrong", feedback="Always use plain dictionary form before a noun: 使う会社."),
                    ],
                ),
                "t3_lang": chat_turn(
                    [chat_msg("今、日本語で話すことができますか。", "Right now, can you speak in Japanese?")],
                    prompt="Answer modestly using ことができます:",
                    options=[
                        chat_opt("o1", "はい、少し話すことができます。", "Yes, I can speak a little.", "correct", "t4_skill", branch_label="Speak a little", feedback="Exact dictionary form 話す + ことができます!"),
                        chat_opt("o2", "まだあまりできませんが、だんだん上手になります。", "Not much yet, though I'm gradually getting better.", "correct", "t4_skill", branch_label="Improving", feedback="Natural contrast が + な-adj change 上手になります!"),
                        chat_opt("o3", "はい、少し話しますことができます。", "Uses ます before こと.", "wrong", feedback="Use dictionary form 話すことができます."),
                    ],
                ),
                "t4_skill": chat_turn(
                    [chat_msg("書くことや読むことはどうですか。", "How about writing and reading?")],
                    prompt="Answer about reading and writing using ことができます:",
                    options=[
                        chat_opt("o1", "メールを書くことはできますが、長い本を読むことはまだ難しいです。", "I can write emails, though reading long books is still hard.", "correct", "t5_job", branch_label="Emails ok", feedback="Great contrast of two nominalized こと clauses!"),
                        chat_opt("o2", "簡単な漢字は読むことができます。", "I can read simple kanji.", "correct", "t5_job", branch_label="Simple kanji", feedback="Clean な-adj + potential!"),
                        chat_opt("o3", "長い本を読むは難しいです。", "Missing こと nominalizer before は.", "wrong", feedback="Always add こと before は/が/です: 読むことは難しいです."),
                    ],
                ),
                "t5_job": chat_turn(
                    [chat_msg("あなたの家族は何の仕事をしていますか。弟さんもいますか。", "What jobs do your family members have? Do you have a younger brother too?")],
                    prompt="Share a family member's job or future plan:",
                    options=[
                        chat_opt("o1", "父は会社員で、弟はいしゃになるつもりです。", "My father is an office worker, and my younger brother plans to become a doctor.", "correct", "t6_study", branch_label="Brother -> doctor", feedback="Clean noun + になるつもりです!"),
                        chat_opt("o2", "母は先生です。弟は英語を勉強しています。", "My mother is a teacher. My younger brother is studying English.", "correct", "t6_study", branch_label="Mom -> teacher", feedback="Clean progressive state 勉強しています!"),
                        chat_opt("o3", "弟はいしゃになりたいです。", "Uses first-person 〜たい for a third person.", "wrong", feedback="In Japanese, 〜たいです describes your own desire; for another person's plan use 〜つもりです."),
                    ],
                ),
                "t6_study": chat_turn(
                    [chat_msg("仕事の前に、毎日勉強するつもりですか。", "Before work, do you plan to study every day?")],
                    prompt="Confirm using 前に:",
                    options=[
                        chat_opt("o1", "はい、仕事の前に新聞を読むつもりです。", "Yes, I plan to read the newspaper before work.", "correct", "t7_live", branch_label="Read newspaper", feedback="Exact noun の前に!"),
                        chat_opt("o2", "はい、朝、家を出る前に漢字を練習します。", "Yes, in the morning before leaving home I practice kanji.", "correct", "t7_live", branch_label="Before leaving", feedback="Clean dictionary form 出る + 前に!"),
                        chat_opt("o3", "はい、仕事前にの読みます。", "Misplaced の.", "wrong", feedback="Put の between noun and 前に: 仕事の前に."),
                    ],
                ),
                "t7_live": chat_turn(
                    [chat_msg("しょうらい、どこに住むつもりですか。", "In the future, where do you plan to live?")],
                    prompt="Answer with 〜つもりです and a reason:",
                    options=[
                        chat_opt("o1", "便利ですから、東京に住むつもりです。", "Because it's convenient, I plan to live in Tokyo.", "correct", "t8_hobby", branch_label="Tokyo", feedback="Clean reason から + 住むつもりです!"),
                        chat_opt("o2", "静かな町に住むつもりです。賑やかな所はつかれますから。", "I plan to live in a quiet town, since lively places are tiring.", "correct", "t8_hobby", branch_label="Quiet town", feedback="Natural な-adj 静かな + 住むつもりです!"),
                        chat_opt("o3", "東京に住みますつもりです。", "Uses ます before つもり.", "wrong", feedback="Use plain dictionary form 住む before つもりです."),
                    ],
                ),
                "t8_hobby": chat_turn(
                    [chat_msg("仕事の後も、趣味をつづけますか。", "After work too, will you keep up your hobby?")],
                    prompt="Answer using 趣味は〜ことです:",
                    options=[
                        chat_opt("o1", "はい、趣味は音楽を聞くことですから、夜に聞きます。", "Yes, my hobby is listening to music, so I'll listen at night.", "correct", "t9_health", branch_label="Music", feedback="Clean nominalization 聞くこと + から!"),
                        chat_opt("o2", "はい、趣味は散歩することです。元気になりますから。", "Yes, my hobby is walking, because it makes me energetic.", "correct", "t9_health", branch_label="Walking", feedback="Combines 趣味は〜ことです + 元気になります!"),
                        chat_opt("o3", "はい、趣味は散歩するです。", "Missing こと nominalizer.", "wrong", feedback="Add こと: 散歩することです."),
                    ],
                ),
                "t9_health": chat_turn(
                    [chat_msg("忙しい仕事はつかれますからね。元気でいることは大事ですね。", "Busy jobs get tiring. Staying healthy is important.")],
                    prompt="Share a concrete next step for this week:",
                    options=[
                        chat_opt("o1", "今週、先生に日本語の勉強を聞くつもりです。", "This week, I plan to ask the teacher about studying Japanese.", "correct", "t10_end_jp", branch_label="Ask teacher", feedback="Exact dictionary form 聞く + つもりです!"),
                        chat_opt("o2", "今週、図書館で本をかりて、毎日読むつもりです。", "This week, I plan to borrow books and read every day.", "correct", "t10_end_car", branch_label="Borrow & read", feedback="Smooth て-chain + 読むつもりです!"),
                        chat_opt("o3", "今週、毎日寝ないつもりです。", "Says you plan not to sleep every day.", "wrong", feedback="Choose a realistic plan like 毎日読むつもりです."),
                    ],
                ),
                "t10_end_jp": chat_turn(
                    [chat_msg("いい計画ですね！日本でがんばってください。", "That's a great plan! Do your best in Japan.")],
                    prompt="Thank Tanaka politely:",
                    options=[
                        chat_opt("o1", "ありがとうございます。がんばります！", "Thank you. I'll do my best!", "correct", "end_japan", branch_label="Do my best", feedback="Warm, natural closing!"),
                        chat_opt("o2", "はい、またれんらくします。ありがとうございます。", "Yes, I'll stay in touch. Thank you.", "correct", "end_japan", branch_label="Keep in touch", feedback="Polite wrap-up!"),
                        chat_opt("o3", "いいえ、がんばりません。", "Blunt negative.", "wrong", feedback="Close positively: ありがとうございます!"),
                    ],
                ),
                "t10_end_car": chat_turn(
                    [chat_msg("毎日つづけると、上手になりますよ。おうえんしています。", "If you keep it up every day, you'll get good. I'm cheering for you!")],
                    prompt="Close with gratitude:",
                    options=[
                        chat_opt("o1", "どうもありがとうございます。これからもがんばります。", "Thank you very much. I'll keep doing my best.", "correct", "end_career", branch_label="Grateful", feedback="Respectful closing!"),
                        chat_opt("o2", "ありがとうございます。仕事も勉強もがんばるつもりです。", "Thank you. I plan to work hard at both work and study.", "correct", "end_career", branch_label="Work & study", feedback="Ties back cleanly to 〜つもりです!"),
                        chat_opt("o3", "はい、あまり上手になります。", "Uses あまり with affirmative.", "wrong", feedback="あまり only pairs with negatives! Close with ありがとうございます."),
                    ],
                ),
                "end_japan": chat_turn(
                    [chat_msg("はい、また来てくださいね。", "Yes, please come talk again soon!")],
                    is_end=True,
                    end_summary="You nailed future plans, abilities, hobbies, and prep sequences!",
                ),
                "end_career": chat_turn(
                    [chat_msg("はい、ありがとうございました。", "Yes, thank you.")],
                    is_end=True,
                    end_summary="Lab 70 complete — dictionary form, potential, こと, つもり, 前に, and なります mastered!",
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
        pedagogical_focus="5 extended 10-12 turn branching chats synthesizing Nodes 01-69: dictionary form, ことができる, 趣味は〜ことです, 〜つもりです, 〜前に, and 〜なります.",
        grammar_summary={
            "rule_id": "GR-N5-70",
            "name": "Conversation Lab: Skills, Hobbies & Future Plans",
            "syntax_pattern": "[V-dict] ことができる / ことです / つもりです / 前に / [Adj] くなります・になります",
            "explanation": "Zero new vocabulary or kanji. 5 extended single-topic branching chats strictly limited to Nodes 01-69.",
            "particle_mechanics": "Reinforces plain dictionary form across potential, nominalization, intention, prep sequencing, and noun modification.",
        },
        chats=chats,
    )


def build_lab_75() -> Dict[str, Any]:
    """N5-NODE-75: Capstone — Full N5 Real-World Fluency (strictly Nodes 01-74)."""
    chats = [
        # ------------------------------------------------------------------
        # CHAT-N5-75-01: Travel Experiences & Weekend Recaps (12 turns, 2 endings)
        # ------------------------------------------------------------------
        _chat(
            "CHAT-N5-75-01",
            "Travel Experiences & Weekend Recaps",
            "Maria and you catch up on Mt. Fuji, hot springs, weekend 〜たり〜たり activities, and favorite travel spots.",
            "Maria",
            "M",
            "Friend",
            {
                "t1": chat_turn(
                    [chat_msg("こんにちは！富士山に登ったことがありますか。", "Hello! Have you ever climbed Mt. Fuji?")],
                    prompt="Answer using 〜たことがあります / ことがありません:",
                    options=[
                        chat_opt("o1", "はい、一度登ったことがあります。", "Yes, I've climbed it once.", "correct", "t2_fuji", branch_label="Climbed Fuji", feedback="Exact pattern [V-た] ことがあります!"),
                        chat_opt("o2", "いいえ、ありません。でも、温泉に入ったことがあります。", "No, I haven't. But I've been to a hot spring.", "correct", "t2_onsen", branch_label="Hot spring exp", feedback="Smooth pivot using 入ったことがあります!"),
                        chat_opt("o3", "はい、登るたことがあります。", "Wrong た-form of 登る.", "wrong", feedback="Godan る → った: 登ったことがあります."),
                    ],
                ),
                "t2_fuji": chat_turn(
                    [chat_msg("すごいですね！いつ登りましたか。たいへんでしたか。", "Awesome! When did you climb it? Was it tough?")],
                    prompt="Share when and use a plain past modifier or past い-adj:",
                    options=[
                        chat_opt("o1", "去年の夏に登りました。寒かったですが、とても楽しかったです。", "I climbed it last summer. It was cold, though very fun.", "correct", "t3_photo", branch_label="Last summer", feedback="Clean past い-adj + contrast が!"),
                        chat_opt("o2", "上から見た山は一番きれいでした。", "The mountain I saw from the top was the prettiest!", "correct", "t3_photo", branch_label="View from top", feedback="Clean plain past modifier 見た山 + 一番!"),
                        chat_opt("o3", "去年登ったことがありました。", "Unnatural past ありました for a specific year.", "wrong", feedback="For a specific past event (last year), use plain past 登りました."),
                    ],
                ),
                "t2_onsen": chat_turn(
                    [chat_msg("温泉、いいですね！どこの温泉に行きましたか。", "Hot springs sound lovely! Which hot spring did you go to?")],
                    prompt="Answer with a past trip memory:",
                    options=[
                        chat_opt("o1", "去年の冬に山の温泉に行きました。とてもあたたかかったです。", "I went to a mountain hot spring last winter. It was very warm.", "correct", "t3_photo", branch_label="Mountain onsen", feedback="Clean past い-adj あたたかかったです!"),
                        chat_opt("o2", "静かな島の温泉に入りました。雪も見ました。", "I bathed in a quiet island hot spring and saw snow too.", "correct", "t3_photo", branch_label="Island onsen", feedback="Natural past travel storytelling!"),
                        chat_opt("o3", "とてもあたたかいでした。", "Invalid past い-adj form.", "wrong", feedback="Always say あたたかかったです!"),
                    ],
                ),
                "t3_photo": chat_turn(
                    [chat_msg("その時の写真、ありますか。", "Do you have photos from that time?")],
                    prompt="Answer using a plain past た-form noun modifier:",
                    options=[
                        chat_opt("o1", "はい、撮った写真をスマホで見せましょうか。", "Yes, shall I show you the photos I took on my phone?", "correct", "t4_weekend", branch_label="Show photos (ましょうか)", feedback="Plain past modifier 撮った写真 + polite offer 〜ましょうか!"),
                        chat_opt("o2", "はい、友達が撮ってくれた写真があります。", "Yes, I have photos my friend took for me.", "correct", "t4_weekend", branch_label="Friend's photos", feedback="Great combo of 〜てくれた + modifier!"),
                        chat_opt("o3", "はい、撮りました写真があります。", "Uses polite ました inside noun modifier.", "wrong", feedback="Use plain past た-form before a noun: 撮った写真."),
                    ],
                ),
                "t4_weekend": chat_turn(
                    [chat_msg("わあ、きれいですね！ところで、せんしゅうまつは何をしましたか。", "Whoa, pretty! By the way, what did you do last weekend?")],
                    prompt="List sample weekend actions using 〜たり〜たりしました:",
                    options=[
                        chat_opt("o1", "掃除をしたり、洗濯をしたりしました。", "I did things like cleaning and laundry.", "correct", "t5_chore", branch_label="Chores (たり〜たり)", feedback="Exact pattern: tense lives ONLY on final しました!"),
                        chat_opt("o2", "カフェで本を読んだり、友達に会ったりしました。", "I read books at a cafe, met friends, and so on.", "correct", "t5_hangout", branch_label="Relaxing (たり〜たり)", feedback="Clean んだ / ったた-form endings!"),
                        chat_opt("o3", "掃除をしてり、洗濯をしてりしました。", "Uses てり instead of たり.", "wrong", feedback="Always build 〜たり from た-form: したり, 読んだり, 会ったり."),
                    ],
                ),
                "t5_chore": chat_turn(
                    [chat_msg("家の仕事もえらいですね！その後で出かけましたか。", "Nice job doing housework! Did you go out after that?")],
                    prompt="Answer using plain past or 〜たり〜たり:",
                    options=[
                        chat_opt("o1", "はい、スーパーで買い物をしたり、映画を見たりしました。", "Yes, I shopped at the supermarket, watched a movie, and so on.", "correct", "t6_food", branch_label="Shop & movie", feedback="Clean 〜たり〜たりしました!"),
                        chat_opt("o2", "いいえ、つかれていましたから、家で休みました。", "No, I was tired, so I rested at home.", "correct", "t6_food", branch_label="Rested home", feedback="Natural reason から + past 休みました!"),
                        chat_opt("o3", "はい、映画を見たしたりしました。", "Wrong extra し after 見た.", "wrong", feedback="Use たり right after た-form: 見たりしました."),
                    ],
                ),
                "t5_hangout": chat_turn(
                    [chat_msg("楽しそうですね！友達と何を食べましたか。", "Sounds fun! What did you eat with your friend?")],
                    prompt="Mention food and compare with 〜より or 〜の方が:",
                    options=[
                        chat_opt("o1", "ラーメンとすしを食べました。すしの方が美味しかったです。", "We ate ramen and sushi. The sushi was tastier.", "correct", "t6_food", branch_label="Ramen vs sushi", feedback="Exact comparison の方が + past い-adj!"),
                        chat_opt("o2", "カレーを食べました。前の店より安かったです。", "We ate curry. It was cheaper than the previous shop.", "correct", "t6_food", branch_label="Cheaper (より)", feedback="Accurate comparison 〜より + 安かったです!"),
                        chat_opt("o3", "ラーメンのよりすしが美味しいです。", "Unnatural particle のより.", "wrong", feedback="Put より directly after the noun: ラーメンよりすしの方が美味しいです."),
                    ],
                ),
                "t6_food": chat_turn(
                    [chat_msg("日本料理の中で、一番好きな食べ物はどれですか。", "Among Japanese foods, which food do you like the best?")],
                    prompt="Answer using 一番〜です:",
                    options=[
                        chat_opt("o1", "すしが一番好きです。", "I like sushi the best.", "correct", "t7_season", branch_label="Sushi #1", feedback="Clean superlative 一番!"),
                        chat_opt("o2", "ラーメンが一番好きです。寒い冬にとても美味しいです。", "I like ramen the best. It's delicious in cold winter.", "correct", "t7_season", branch_label="Ramen #1", feedback="Natural superlative + detail!"),
                        chat_opt("o3", "すしより一番好きです。", "Mixes より and 一番.", "wrong", feedback="Use 一番 without より for superlatives: すしが一番好きです."),
                    ],
                ),
                "t7_season": chat_turn(
                    [chat_msg("旅行は春と秋とどちらが好きですか。", "For traveling, which do you prefer, spring or autumn?")],
                    prompt="Compare using 〜より / の方が or どちらも:",
                    options=[
                        chat_opt("o1", "春より秋の方が好きです。涼しいですから。", "I like autumn more than spring, because it's cool.", "correct", "t8_trans", branch_label="Autumn > spring", feedback="Exact A より B の方が pattern!"),
                        chat_opt("o2", "どちらも好きです。春はさくらがきれいですから。", "I like both, since spring has pretty cherry blossoms.", "correct", "t8_trans", branch_label="Both", feedback="Natural どちらも reply!"),
                        chat_opt("o3", "秋の方が春がより好きです。", "Double が and broken より.", "wrong", feedback="Say 春より秋の方が好きです."),
                    ],
                ),
                "t8_trans": chat_turn(
                    [chat_msg("新幹線にのったことがありますか。", "Have you ever ridden the bullet train?")],
                    prompt="Answer with 〜たことがあります / ことがありません:",
                    options=[
                        chat_opt("o1", "はい、東京から京都までのったことがあります。", "Yes, I've ridden it from Tokyo to Kyoto.", "correct", "t9_compare", branch_label="Ridden Shinkansen", feedback="Clean のる → のったことがあります!"),
                        chat_opt("o2", "いいえ、まだのったことがありません。", "No, I haven't ridden it yet.", "correct", "t9_compare", branch_label="Not yet", feedback="Exact negative experience ことがありません!"),
                        chat_opt("o3", "はい、のりたことがあります。", "Uses ます stem before た.", "wrong", feedback="Godan る → った: のったことがあります."),
                    ],
                ),
                "t9_compare": chat_turn(
                    [chat_msg("新幹線とバスとどちらが速いですか。", "Which is faster, the bullet train or the bus?")],
                    prompt="Compare speed using 〜より:",
                    options=[
                        chat_opt("o1", "新幹線はバスより速いです。", "The bullet train is faster than the bus.", "correct", "t10_invite", branch_label="Train faster", feedback="Accurate A は B より 速い!"),
                        chat_opt("o2", "バスは新幹線より遅いですが、安いです。", "The bus is slower than the bullet train, though cheaper.", "correct", "t10_invite", branch_label="Bus slower/cheaper", feedback="Clean reverse より + contrast が!"),
                        chat_opt("o3", "新幹線よりバスが速いです。", "Factually flipped comparison.", "wrong", feedback="Say 新幹線はバスより速いです!"),
                    ],
                ),
                "t10_invite": chat_turn(
                    [chat_msg("つぎの休みに、一緒に温泉か海へ行きませんか。", "On our next day off, won't you go to a hot spring or the sea together?")],
                    prompt="Accept warmly with 〜ましょう:",
                    options=[
                        chat_opt("o1", "いいですね！行きましょう！美味しい物を食べたり、温泉に入ったりしたいです。", "Sounds great! Let's go! I want to eat great food and visit hot springs.", "correct", "t11_close_a", branch_label="Accept (温泉)", feedback="Capstone combo: ましょう + たり〜たり + たい!"),
                        chat_opt("o2", "ぜひ行きましょう！海で泳いだり、写真を撮ったりしましょう。", "Definitely let's go! Let's swim in the sea and take photos.", "correct", "t11_close_b", branch_label="Accept (海)", feedback="Clean voiced いだ / った in たり〜たり!"),
                        chat_opt("o3", "いいえ、行きましょう。", "Contradicts いいえ.", "wrong", feedback="Accept warmly with いいですね、行きましょう!"),
                    ],
                ),
                "t11_close_a": chat_turn(
                    [chat_msg("やった！じゃあ、ホテルを一緒に見ましょうね。", "Yay! Let's look at hotels together then.")],
                    prompt="Close enthusiastically:",
                    options=[
                        chat_opt("o1", "はい、楽しみにしています。またれんらくします！", "Yes, I'm looking forward to it. I'll message you!", "correct", "end_onsen", branch_label="Contact soon", feedback="Warm capstone close!"),
                        chat_opt("o2", "はい、ありがとうございます！", "Yes, thank you!", "correct", "end_onsen", branch_label="Warm thanks", feedback="Simple, friendly wrap-up."),
                        chat_opt("o3", "はい、行きません。", "Cancels right after accepting.", "wrong", feedback="Stay consistent: 楽しみにしています!"),
                    ],
                ),
                "t11_close_b": chat_turn(
                    [chat_msg("いいですね！じゃあ、またしゅうまつに話しましょう。", "That sounds great! Let's talk again on the weekend.")],
                    prompt="Agree with 〜ましょう:",
                    options=[
                        chat_opt("o1", "はい、話しましょう！またね。", "Yes, let's talk! See you.", "correct", "end_fuji", branch_label="Let's talk", feedback="Natural 〜ましょう echo!"),
                        chat_opt("o2", "分かりました！楽しみにしています。", "Got it! I'm looking forward to it.", "correct", "end_fuji", branch_label="Excited", feedback="Friendly sign-off!"),
                        chat_opt("o3", "はい、話しません。", "Contradicts agreeing.", "wrong", feedback="Use 話しましょう!"),
                    ],
                ),
                "end_onsen": chat_turn(
                    [chat_msg("またね！", "See you soon!")],
                    is_end=True,
                    end_summary="You nailed 〜たことがある, 〜たり〜たり, より/一番 comparisons, and 〜ませんか/ましょう!",
                ),
                "end_fuji": chat_turn(
                    [chat_msg("はい、またしゅうまつに！", "Yes, see you this weekend!")],
                    is_end=True,
                    end_summary="Full N5 capstone travel conversation mastered!",
                ),
            },
        ),
        # ------------------------------------------------------------------
        # CHAT-N5-75-02: Weekend Movie & Dinner Outing (12 turns, 2 endings)
        # ------------------------------------------------------------------
        _chat(
            "CHAT-N5-75-02",
            "Weekend Movie & Dinner Outing",
            "Ken invites you out for a movie and dinner. You negotiate days, compare theaters and foods, offer help, and finalize logistics.",
            "Ken",
            "K",
            "Friend",
            {
                "t1": chat_turn(
                    [chat_msg("こんしゅうまつ、一緒に映画を見ませんか。", "This weekend, won't you watch a movie together?")],
                    prompt="Accept with 〜ましょう or reschedule using contrast が:",
                    options=[
                        chat_opt("o1", "いいですね、見ましょう！土曜日がいいですか。", "Sounds great, let's watch one! Is Saturday good?", "correct", "t2_sat", branch_label="Accept Saturday", feedback="Warm acceptance with 〜ましょう!"),
                        chat_opt("o2", "すみません、土曜日は忙しいですが、日曜日はどうですか。", "Sorry, Saturday is busy, though how about Sunday?", "correct", "t2_sun", branch_label="Reschedule Sunday", feedback="Textbook polite rescheduling with が!"),
                        chat_opt("o3", "いいえ、見ましょう。", "Contradicts いいえ.", "wrong", feedback="Pair acceptance with いいですね / はい."),
                    ],
                ),
                "t2_sat": chat_turn(
                    [chat_msg("土曜日は大丈夫です！東京駅の近くと静かな町、どちらがいいですか。", "Saturday works! Near Tokyo Station or a quiet town, which is better?")],
                    prompt="Compare two places using より / の方が:",
                    options=[
                        chat_opt("o1", "東京駅の近くの方が近いですから、いいですね。", "Near Tokyo Station is closer, so that's good.", "correct", "t3_movie", branch_label="Closer (の方が)", feedback="Exact comparison 〜の方が!"),
                        chat_opt("o2", "賑やかな所より静かな所の方が好きです。", "I like quiet places more than lively ones.", "correct", "t3_movie", branch_label="Quiet > lively", feedback="Accurate A より B の方が!"),
                        chat_opt("o3", "東京駅の方がより近いです。", "Double comparison marker.", "wrong", feedback="Use either B の方が OR A より B の方が, not の方がより."),
                    ],
                ),
                "t2_sun": chat_turn(
                    [chat_msg("日曜日も大丈夫です！日曜日は午後がいいですか。", "Sunday works too! Is Sunday afternoon good?")],
                    prompt="Confirm Sunday afternoon:",
                    options=[
                        chat_opt("o1", "はい、午後は大丈夫です。何時に会いますか。", "Yes, afternoon works. What time shall we meet?", "correct", "t3_movie", branch_label="Afternoon ok", feedback="Natural scheduling question!"),
                        chat_opt("o2", "朝より午後の方がいいですから、午後に行きましょう。", "Afternoon is better than morning, so let's go then.", "correct", "t3_movie", branch_label="PM > AM", feedback="Clean combo of より + の方が + ましょう!"),
                        chat_opt("o3", "はい、午後に行きません。", "Contradicts はい.", "wrong", feedback="Match はい with affirmative: 大丈夫です / 行きましょう."),
                    ],
                ),
                "t3_movie": chat_turn(
                    [chat_msg("もう新しい映画を見ましたか。どの映画が一番面白いですか。", "Have you seen the new movie yet? Which movie is most interesting?")],
                    prompt="Answer using 〜たことがある or 一番:",
                    options=[
                        chat_opt("o1", "いいえ、まだ見たことがありません。それを見ましょう。", "No, I haven't seen it yet. Let's watch that one.", "correct", "t4_time", branch_label="Haven't seen yet", feedback="Clean negative experience + 〜ましょう!"),
                        chat_opt("o2", "先週見た映画は一番面白かったですよ。", "The movie I saw last week was the most interesting!", "correct", "t4_time", branch_label="Past modifier + #1", feedback="Plain past modifier 見た映画 + 一番 + かったです!"),
                        chat_opt("o3", "先週見ました映画が一番です。", "Uses polite ました inside noun modifier.", "wrong", feedback="Use plain past た-form before a noun: 見た映画."),
                    ],
                ),
                "t4_time": chat_turn(
                    [chat_msg("いいですね！映画は午後二時からです。何時に駅で会いましょうか。", "Great! The movie starts at 2:00 PM. What time shall we meet at the station?")],
                    prompt="Suggest a meeting time using に:",
                    options=[
                        chat_opt("o1", "一時半に東京駅で会いましょう。", "Let's meet at Tokyo Station at 1:30.", "correct", "t5_ticket", branch_label="1:30 PM", feedback="Clock time に + place で + 〜ましょう!"),
                        chat_opt("o2", "一時ごろに会って、コーヒーを飲みませんか。", "Won't we meet around 1:00 and grab coffee?", "correct", "t5_ticket", branch_label="1:00 + coffee", feedback="Natural て-chain + invitation 〜ませんか!"),
                        chat_opt("o3", "一時半で会いましょう。", "Uses で on clock time.", "wrong", feedback="Clock times always take に: 一時半に."),
                    ],
                ),
                "t5_ticket": chat_turn(
                    [chat_msg("チケットはどうしますか。私が先に買いましょうか。", "What about tickets? Shall I buy them first?")],
                    prompt="Respond politely to Ken's 〜ましょうか offer:",
                    options=[
                        chat_opt("o1", "ありがとうございます！お願いします。後でお金を払います。", "Thank you! Yes, please. I'll pay you later.", "correct", "t6_dinner", branch_label="Accept offer", feedback="Warm, polite way to accept 〜ましょうか!"),
                        chat_opt("o2", "いいえ、一緒に買いましょう。すぐ着きますから。", "No, let's buy them together. I'll arrive soon.", "correct", "t6_dinner", branch_label="Buy together", feedback="Clean 一緒に + 〜ましょう!"),
                        chat_opt("o3", "はい、買わないでください。", "Contradicts accepting with はい.", "wrong", feedback="Accept with お願いします, or suggest 買いましょう."),
                    ],
                ),
                "t6_dinner": chat_turn(
                    [chat_msg("分かりました！映画の後は、すしとラーメンとどちらが食べたいですか。", "Got it! After the movie, which do you want to eat, sushi or ramen?")],
                    prompt="Compare using どちら / より / の方が:",
                    options=[
                        chat_opt("o1", "ラーメンよりすしの方が食べたいです。", "I want to eat sushi more than ramen.", "correct", "t7_place", branch_label="Sushi > ramen", feedback="Exact comparison with 食べたいです!"),
                        chat_opt("o2", "どちらもいいですが、あついラーメンがいいです。", "Either is fine, though hot ramen sounds good.", "correct", "t7_place", branch_label="Ramen", feedback="Clean どちらも + contrast が!"),
                        chat_opt("o3", "すしのよりラーメンがいい。", "Unnatural particle のより.", "wrong", feedback="Say すしよりラーメンの方がいいです."),
                    ],
                ),
                "t7_place": chat_turn(
                    [chat_msg("いいですね！駅の近くの店は、安くて美味しいです。でも、雨がふりますね。", "Great! The shop near the station is cheap and delicious. It's going to rain, though.")],
                    prompt="Respond about how to get there and umbrellas:",
                    options=[
                        chat_opt("o1", "歩いて行きますから、傘を持って行きましょう。", "We'll walk there, so let's bring umbrellas.", "correct", "t8_bag", branch_label="Walk + umbrella", feedback="Natural suggestion with 〜ましょう!"),
                        chat_opt("o2", "雨の時は、バスより電車の方が便利ですね。", "When it rains, the train is more convenient than the bus.", "correct", "t8_bag", branch_label="Train > bus", feedback="Clean comparison with より!"),
                        chat_opt("o3", "雨の時、傘を忘れないましょう。", "Invalid negative ましょう.", "wrong", feedback="Use 持って行きましょう or 忘れないでください."),
                    ],
                ),
                "t8_bag": chat_turn(
                    [chat_msg("あなたの鞄、重いですか。持ちましょうか。", "Is your bag heavy? Shall I carry it?")],
                    prompt="Accept or politely decline using 軽い / 重い:",
                    options=[
                        chat_opt("o1", "いいえ、軽いですから、大丈夫です。ありがとうございます。", "No, it's light, so I'm fine. Thank you.", "correct", "t9_after", branch_label="Light, decline", feedback="Clean reason から using 軽い!"),
                        chat_opt("o2", "少し重いですから、お願いします。ありがとうございます。", "It's a bit heavy, so yes please. Thank you.", "correct", "t9_after", branch_label="Heavy, accept", feedback="Polite acceptance with 重い!"),
                        chat_opt("o3", "はい、持ちません。", "Awkward refusal.", "wrong", feedback="Politely decline with 大丈夫です or accept with お願いします."),
                    ],
                ),
                "t9_after": chat_turn(
                    [chat_msg("ご飯の後で、カフェへ行ったり、カラオケへ行ったりしませんか。", "After dinner, won't we go to a cafe or karaoke?")],
                    prompt="Accept with 〜ましょう or suggest an activity:",
                    options=[
                        chat_opt("o1", "いいですね！歌ったり、ケーキを食べたりしましょう。", "Sounds great! Let's sing, eat cake, and so on.", "correct", "t10_remind", branch_label="Sing & cake", feedback="Capstone combo: たり〜たり + ましょう!"),
                        chat_opt("o2", "カフェでお茶を飲んだり、ゆっくり話したりしたいです。", "I want to drink tea at a cafe and talk calmly.", "correct", "t10_remind", branch_label="Cafe chat", feedback="Clean たり〜たり + たい!"),
                        chat_opt("o3", "歌ってり、食べてりしましょう。", "Uses てり instead of たり.", "wrong", feedback="Build 〜たり from た-form: 歌ったり, 食べたり."),
                    ],
                ),
                "t10_remind": chat_turn(
                    [chat_msg("楽しみですね！遅れないでくださいね。", "Exciting! Please don't be late, okay?")],
                    prompt="Promise warmly and confirm which day you're meeting:",
                    options=[
                        chat_opt("o1", "はい、土曜日は遅れません！またれんらくします。", "Yes, I won't be late on Saturday! I'll message you.", "correct", "t11_bye_a", branch_label="Saturday ok", feedback="Clean polite negative!"),
                        chat_opt("o2", "はい、日曜日に東京駅で会いましょう！", "Yes, let's meet at Tokyo Station on Sunday!", "correct", "t11_bye_b", branch_label="Sunday ok", feedback="Consistent scheduling + 〜ましょう!"),
                        chat_opt("o3", "はい、遅れますから、待ってください。", "Says you will be late.", "wrong", feedback="Promise to be on time: 遅れません / 会いましょう!"),
                    ],
                ),
                "t11_bye_a": chat_turn(
                    [chat_msg("はい！土曜日が楽しみですね。", "Yes! I'm excited for Saturday.")],
                    prompt="Sign off warmly:",
                    options=[
                        chat_opt("o1", "私もです！では、また土曜日。", "Me too! See you Saturday then.", "correct", "end_saturday", branch_label="See you Sat", feedback="Warm, natural goodbye!"),
                        chat_opt("o2", "ありがとうございます！またね。", "Thanks! See you!", "correct", "end_saturday", branch_label="Short", feedback="Friendly sign-off."),
                        chat_opt("o3", "いいえ、行きません。", "Cancels right at the end.", "wrong", feedback="Keep it warm: 私もです / また土曜日!"),
                    ],
                ),
                "t11_bye_b": chat_turn(
                    [chat_msg("はい！日曜日、よろしくお願いします。", "Yes! Looking forward to Sunday.")],
                    prompt="Sign off politely:",
                    options=[
                        chat_opt("o1", "はい、楽しみにしています！また日曜日。", "Yes, looking forward to it! See you Sunday.", "correct", "end_sunday", branch_label="See you Sun", feedback="Warm wrap-up!"),
                        chat_opt("o2", "ありがとうございます！気をつけて来てくださいね。", "Thanks! Take care coming over.", "correct", "end_sunday", branch_label="Warm care", feedback="Natural friendly reminder."),
                        chat_opt("o3", "はい、日曜日に行きません。", "Contradicts meeting Sunday.", "wrong", feedback="Say また日曜日 / 楽しみにしています!"),
                    ],
                ),
                "end_saturday": chat_turn(
                    [chat_msg("またね！", "See you!")],
                    is_end=True,
                    end_summary="You nailed 〜ませんか, 〜ましょう, 〜ましょうか, and comparisons while planning an outing!",
                ),
                "end_sunday": chat_turn(
                    [chat_msg("はい、またね！", "Yes, see you!")],
                    is_end=True,
                    end_summary="Smooth rescheduling and full N5 logistics chat!",
                ),
            },
        ),
        # ------------------------------------------------------------------
        # CHAT-N5-75-03: Birthday Gifts & Giving/Receiving (12 turns, 2 endings)
        # ------------------------------------------------------------------
        _chat(
            "CHAT-N5-75-03",
            "Birthday Gifts & Giving/Receiving",
            "Lisa admires your gift and chats about who gave what to whom, party prep, and comparing presents.",
            "Lisa",
            "L",
            "Friend",
            {
                "t1": chat_turn(
                    [chat_msg("その時計、とてもきれいですね！誕生日のプレゼントですか。", "That watch is so pretty! Is it a birthday present?")],
                    prompt="Tell Lisa a friend gave it TO YOU (use くれました or もらいました):",
                    options=[
                        chat_opt("o1", "はい、友達がくれました。", "Yes, my friend gave it to me.", "correct", "t2_friend", branch_label="くれる direction", feedback="Use くれる when someone gives something TO YOU!"),
                        chat_opt("o2", "はい、友達にもらいました。", "Yes, I received it from my friend.", "correct", "t2_got", branch_label="もらう direction", feedback="Use もらう with に/から when YOU are the receiver!"),
                        chat_opt("o3", "はい、友達が私にあげました。", "Wrong giving direction.", "wrong", feedback="Never use あげる when YOU receive — use くれる or もらう!"),
                    ],
                ),
                "t2_friend": chat_turn(
                    [chat_msg("わあ、優しい友達ですね！軽いですか。重いですか。", "Whoa, what a kind friend! Is it light or heavy?")],
                    prompt="Describe the gift using 軽い or 重い:",
                    options=[
                        chat_opt("o1", "とても軽くて、使いやすいです。", "It's very light and easy to use.", "correct", "t3_mom", branch_label="Light", feedback="Clean い-adj て-form 軽くて!"),
                        chat_opt("o2", "少し重いですが、いろがとてもきれいです。", "It's a bit heavy, though the color is very pretty.", "correct", "t3_mom", branch_label="Heavy, pretty", feedback="Natural contrast が + 重い!"),
                        chat_opt("o3", "軽いじゃありません。", "Invalid negative for い-adj.", "wrong", feedback="Say 軽くて or 軽くないです."),
                    ],
                ),
                "t2_got": chat_turn(
                    [chat_msg("どこの店で買ったか知っていますか。", "Do you know which shop they bought it at?")],
                    prompt="Answer using 知っています / 知りません (remember the exception!):",
                    options=[
                        chat_opt("o1", "いいえ、知りません。", "No, I don't know.", "correct", "t3_mom", branch_label="知りません", feedback="Critical N5 rule: negative of 知っています is ALWAYS 知りません!"),
                        chat_opt("o2", "はい、知っています。駅の近くのデパートの時計です。", "Yes, I know. It's a watch from the department store near the station.", "correct", "t3_mom", branch_label="知っています", feedback="Accurate resultant state 知っています!"),
                        chat_opt("o3", "いいえ、知っていません。", "Common error.", "wrong", feedback="NEVER say 知っていません — always 知りません!"),
                    ],
                ),
                "t3_mom": chat_turn(
                    [chat_msg("ほかの人からもプレゼントをもらいましたか。", "Did you receive presents from other people too?")],
                    prompt="Answer with からもらいました or くれました:",
                    options=[
                        chat_opt("o1", "はい、母からもらいました。青いシャツをくれました。", "Yes, from my mother too. She gave me a blue shirt.", "correct", "t4_gave", branch_label="From mom", feedback="Great combo of もらいました and くれました!"),
                        chat_opt("o2", "はい、父が新しい鞄をくれました。", "Yes, my father gave me a new bag.", "correct", "t4_gave", branch_label="From dad", feedback="Exact directionality: father → me = くれました!"),
                        chat_opt("o3", "はい、父が私に鞄をあげました。", "Wrong direction for receiving.", "wrong", feedback="Use くれました (or もらいました) when family gives TO YOU!"),
                    ],
                ),
                "t4_gave": chat_turn(
                    [chat_msg("いいですね！あなたは家族に何かあげましたか。", "Nice! Did you give anything to your family?")],
                    prompt="Say what you gave using あげました:",
                    options=[
                        chat_opt("o1", "はい、母の日に母に赤い花をあげました。", "Yes, on Mother's Day I gave red flowers to my mom.", "correct", "t5_lisa_gift", branch_label="Gave mom flowers", feedback="Exact directionality: I → mom = あげました!"),
                        chat_opt("o2", "父にコーヒーと本をあげました。", "I gave coffee and a book to my father.", "correct", "t5_lisa_gift", branch_label="Gave dad book", feedback="Clean recipient に + あげました!"),
                        chat_opt("o3", "母に赤い花をくれました。", "Wrong direction for 'I gave mom'.", "wrong", feedback="When YOU give to someone else, always use あげました!"),
                    ],
                ),
                "t5_lisa_gift": chat_turn(
                    [chat_msg("いいですね！来週、ケンさんの誕生日があります。一緒にプレゼントを買いませんか。", "Nice! Next week is Ken's birthday. Won't you buy a present together?")],
                    prompt="Accept with 〜ましょう:",
                    options=[
                        chat_opt("o1", "いいですね、一緒に買いましょう！何がいいですか。", "Sounds great, let's buy one together! What would be good?", "correct", "t6_compare", branch_label="Accept shopping", feedback="Clean 一緒に + 〜ましょう!"),
                        chat_opt("o2", "ぜひ買いましょう！ケンさんは何が一番好きですか。", "Definitely let's buy one! What does Ken like best?", "correct", "t6_compare", branch_label="Ask #1 like", feedback="Natural superlative 一番!"),
                        chat_opt("o3", "いいえ、買いましょう。", "Contradicts いいえ.", "wrong", feedback="Accept with いいですね / ぜひ買いましょう!"),
                    ],
                ),
                "t6_compare": chat_turn(
                    [chat_msg("本とシャツとどちらがいいですか。", "Which is better, a book or a shirt?")],
                    prompt="Compare using 〜より / の方が:",
                    options=[
                        chat_opt("o1", "シャツより本の方がいいですよ。ケンさんは読むことが好きですから。", "A book is better than a shirt, since Ken likes reading.", "correct", "t7_book", branch_label="Book > shirt", feedback="Combines より/の方が + nominalization 読むこと!"),
                        chat_opt("o2", "本よりシャツの方がいいです。毎日着ることができますから。", "A shirt is better than a book, since he can wear it every day.", "correct", "t7_shirt", branch_label="Shirt > book", feedback="Combines より/の方が + ことができます!"),
                        chat_opt("o3", "本のよりシャツがいいです。", "Unnatural particle のより.", "wrong", feedback="Say 本よりシャツの方がいいです."),
                    ],
                ),
                "t7_book": chat_turn(
                    [chat_msg("そうですね！私が前に読んだ面白い本があります。それをあげましょうか。", "True! There's an interesting book I read before. Shall I give him that?")],
                    prompt="Respond politely:",
                    options=[
                        chat_opt("o1", "いいですね！ケンさんはきっと好きですよ。", "Nice! Ken will surely like it!", "correct", "t8_party", branch_label="Great idea", feedback="Warm agreement!"),
                        chat_opt("o2", "新しい本の方がいいですから、一緒に本屋で買いましょう。", "A new book is better, so let's buy one together at the bookstore.", "correct", "t8_party", branch_label="Buy new book", feedback="Clean の方が + 〜ましょう!"),
                        chat_opt("o3", "それをくれましょう。", "Invalid use of くれる.", "wrong", feedback="Keep it simple: いいですね / 一緒に買いましょう."),
                    ],
                ),
                "t7_shirt": chat_turn(
                    [chat_msg("青と白と、どちらのいろが一番好きですか。", "Blue or white, which color does he like best?")],
                    prompt="Choose and suggest shopping together:",
                    options=[
                        chat_opt("o1", "白より青の方が好きですから、青いシャツをあげましょう。", "He likes blue more than white, so let's give a blue shirt.", "correct", "t8_party", branch_label="Blue shirt", feedback="Combines より/の方が + あげましょう!"),
                        chat_opt("o2", "どちらもいいですから、デパートでえらびましょう。", "Either is fine, so let's choose at the department store.", "correct", "t8_party", branch_label="Choose at store", feedback="Natural どちらも + 〜ましょう!"),
                        chat_opt("o3", "青いシャツをくれましょう。", "Wrong direction for giving to Ken.", "wrong", feedback="Giving to someone else uses あげる: あげましょう!"),
                    ],
                ),
                "t8_party": chat_turn(
                    [chat_msg("パーティーもしますよ！誰をよびますか。", "We're having a party too! Who should we invite?")],
                    prompt="Suggest inviting friends with よびませんか / よびましょう:",
                    options=[
                        chat_opt("o1", "トムさんとマリアさんもよびませんか。", "Won't we invite Tom and Maria too?", "correct", "t9_cake", branch_label="Invite friends", feedback="Clean invitation 〜ませんか!"),
                        chat_opt("o2", "クラスの友達をみんなよびましょう！賑やかになります。", "Let's invite all our classmates! It'll get lively.", "correct", "t9_cake", branch_label="Invite class", feedback="Combines 〜ましょう + な-adj change 賑やかになります!"),
                        chat_opt("o3", "友達をよんではいけません。", "Says you must not invite friends.", "wrong", feedback="Use よびませんか or よびましょう."),
                    ],
                ),
                "t9_cake": chat_turn(
                    [chat_msg("いいですね！ケーキとリンゴと飲み物は誰が買いますか。", "Great! Who will buy the cake, apples, and drinks?")],
                    prompt="Offer to help using 〜ましょうか:",
                    options=[
                        chat_opt("o1", "私がケーキと飲み物を買いましょうか。", "Shall I buy the cake and drinks?", "correct", "t10_prep", branch_label="Buy cake (ましょうか)", feedback="Clean polite offer 〜ましょうか!"),
                        chat_opt("o2", "重い飲み物は私が持ちましょうか。", "Shall I carry the heavy drinks?", "correct", "t10_prep", branch_label="Carry drinks", feedback="Great use of 重い + 持ちましょうか!"),
                        chat_opt("o3", "私が買いませんか。", "Awkward to ask 'won't I buy?' instead of offering.", "wrong", feedback="For offering to do something yourself, use 〜ましょうか!"),
                    ],
                ),
                "t10_prep": chat_turn(
                    [chat_msg("ありがとうございます！パーティーの前に、掃除をしたり、料理を作ったりしますね。", "Thank you! Before the party, I'll clean and cook.")],
                    prompt="Offer to help with prep:",
                    options=[
                        chat_opt("o1", "私も早く行って、手伝いましょうか。", "Shall I come early and help too?", "correct", "t11_bye_a", branch_label="Offer help", feedback="Polite offer 〜ましょうか!"),
                        chat_opt("o2", "ありがとうございます！テーブルをきれいにしたり、椅子をおいたりします。", "Thanks! I'll clean the table and put out chairs.", "correct", "t11_bye_b", branch_label="Set table", feedback="Natural 〜たり〜たり!"),
                        chat_opt("o3", "パーティーの前に掃除をしてりします。", "Uses てり instead of たり.", "wrong", feedback="Use た-form + り: したり, 作ったり."),
                    ],
                ),
                "t11_bye_a": chat_turn(
                    [chat_msg("お願いします！じゃあ、一緒に掃除しましょう。", "Yes please! Let's clean together then.")],
                    prompt="Warm closing:",
                    options=[
                        chat_opt("o1", "はい、分かりました！またれんらくします。", "Yes, got it! I'll message you again.", "correct", "end_gift_given", branch_label="Message soon", feedback="Warm, natural wrap-up!"),
                        chat_opt("o2", "はい、楽しみにしています！", "Yes, I'm looking forward to it!", "correct", "end_gift_given", branch_label="Excited", feedback="Friendly ending."),
                        chat_opt("o3", "いいえ、てつだいません。", "Contradicts offering help.", "wrong", feedback="Close warmly: 分かりました!"),
                    ],
                ),
                "t11_bye_b": chat_turn(
                    [chat_msg("わあ、たすかります！ケンさんもきっとうれしいですよ。", "Whoa, that helps so much! Ken will surely be happy too.")],
                    prompt="Close the chat warmly:",
                    options=[
                        chat_opt("o1", "はい、いいパーティーにしましょう！", "Yes, let's make it a great party!", "correct", "end_party_plan", branch_label="Great party", feedback="Capstone noun + にしましょう!"),
                        chat_opt("o2", "ありがとうございます！また明日。", "Thanks! See you tomorrow.", "correct", "end_party_plan", branch_label="See you", feedback="Polite friend sign-off."),
                        chat_opt("o3", "はい、パーティーに行きません。", "Contradicts planning the party.", "wrong", feedback="Keep it warm: いいパーティーにしましょう!"),
                    ],
                ),
                "end_gift_given": chat_turn(
                    [chat_msg("またね！ありがとうございます。", "See you! Thank you.")],
                    is_end=True,
                    end_summary="You nailed あげる / くれる / もらう directionality with zero mix-ups!",
                ),
                "end_party_plan": chat_turn(
                    [chat_msg("はい！また明日ね。", "Yes! See you tomorrow.")],
                    is_end=True,
                    end_summary="Awesome birthday planning with comparisons, offers, and 〜たり〜たり!",
                ),
            },
        ),
        # ------------------------------------------------------------------
        # CHAT-N5-75-04: Comparing Seasons, Cities & Transport (12 turns, 2 endings)
        # ------------------------------------------------------------------
        _chat(
            "CHAT-N5-75-04",
            "Comparing Seasons, Cities & Transport",
            "You and Tom have a lively friendly debate comparing seasons, Japanese cities, food, and ways to get around.",
            "Tom",
            "T",
            "Friend",
            {
                "t1": chat_turn(
                    [chat_msg("季節の中で、一番好きなのはどれですか。", "Out of the seasons, which one do you like the best?")],
                    prompt="Answer using 一番〜です:",
                    options=[
                        chat_opt("o1", "春が一番好きです。さくらがとてもきれいですから。", "I like spring the best, because cherry blossoms are very pretty.", "correct", "t2_spring", branch_label="Spring #1", feedback="Clean superlative 一番 + reason から!"),
                        chat_opt("o2", "秋が一番好きです。涼しくて、食べ物が美味しいですから。", "I like autumn the best, because it's cool and food is delicious.", "correct", "t2_autumn", branch_label="Autumn #1", feedback="Clean い-adj て-form 涼しくて + 一番!"),
                        chat_opt("o3", "春より一番好きです。", "Mixes より and 一番.", "wrong", feedback="Use より for 2-item comparisons, 一番 for superlatives."),
                    ],
                ),
                "t2_spring": chat_turn(
                    [chat_msg("春はいいですね！夏と冬とどちらが好きですか。", "Spring is nice! Between summer and winter, which do you like?")],
                    prompt="Compare two seasons using より / の方が:",
                    options=[
                        chat_opt("o1", "夏より冬の方が好きです。温泉に入ることができますから。", "I like winter more than summer, because I can go to hot springs.", "correct", "t3_city", branch_label="Winter > summer", feedback="Clean A より B の方が + potential!"),
                        chat_opt("o2", "冬より夏の方が好きです。海で泳ぐことができますから。", "I like summer more than winter, because I can swim in the sea.", "correct", "t3_city", branch_label="Summer > winter", feedback="Natural comparison + ことができます!"),
                        chat_opt("o3", "夏のより冬が好き。", "Unnatural のより.", "wrong", feedback="Say 夏より冬の方が好きです."),
                    ],
                ),
                "t2_autumn": chat_turn(
                    [chat_msg("そうですね！夏と冬、どちらの方が好きですか。", "True! Which do you prefer, summer or winter?")],
                    prompt="Compare using 〜より / の方が or どちらも:",
                    options=[
                        chat_opt("o1", "どちらも好きですが、冬の方が好きです。", "I like both, though I prefer winter.", "correct", "t3_city", branch_label="Both, winter", feedback="Natural どちらも + contrast が + の方が!"),
                        chat_opt("o2", "冬はとても寒いですから、夏の方が好きです。", "Winter is very cold, so I prefer summer.", "correct", "t3_city", branch_label="Summer", feedback="Clean reason から + の方が!"),
                        chat_opt("o3", "冬の方がより好きです。", "Double comparison marker.", "wrong", feedback="Drop より after の方が: 冬の方が好きです."),
                    ],
                ),
                "t3_city": chat_turn(
                    [chat_msg("日本の町で、東京と京都とどちらが好きですか。", "Among Japanese cities, which do you like, Tokyo or Kyoto?")],
                    prompt="Compare Tokyo and Kyoto:",
                    options=[
                        chat_opt("o1", "京都は東京より静かですから、京都の方が好きです。", "Kyoto is quieter than Tokyo, so I like Kyoto more.", "correct", "t4_kyoto", branch_label="Kyoto > Tokyo", feedback="Clean な-adj 静か + より + の方が!"),
                        chat_opt("o2", "東京は京都より賑やかで便利ですから、東京の方が好きです。", "Tokyo is livelier and more convenient than Kyoto, so I prefer Tokyo.", "correct", "t4_tokyo", branch_label="Tokyo > Kyoto", feedback="Accurate な-adj chaining 賑やかで便利!"),
                        chat_opt("o3", "京都は東京より静かなです。", "Extra な before です.", "wrong", feedback="Never put な before です: 静かです!"),
                    ],
                ),
                "t4_kyoto": chat_turn(
                    [chat_msg("京都の古いてらはきれいですね。大阪にも行ったことがありますか。", "Kyoto's old temples are pretty. Have you been to Osaka too?")],
                    prompt="Answer with 〜たことがあります / ことがありません:",
                    options=[
                        chat_opt("o1", "はい、一度行ったことがあります。食べ物が一番美味しい町です。", "Yes, I've been once. It's the town with the most delicious food.", "correct", "t5_region", branch_label="Been to Osaka", feedback="Irregular 行ったことがあります + 一番!"),
                        chat_opt("o2", "いいえ、まだありませんが、行きたいです。", "No, not yet, though I want to go.", "correct", "t5_region", branch_label="Not yet", feedback="Clean negative experience + 行きたいです!"),
                        chat_opt("o3", "はい、行きたことがあります。", "Wrong た-form of 行く.", "wrong", feedback="行く is irregular: always 行ったことがあります!"),
                    ],
                ),
                "t4_tokyo": chat_turn(
                    [chat_msg("東京は大きいですよね！夜も、星はあまり見えませんね。", "Tokyo is huge! You can't really see stars at night either.")],
                    prompt="Respond comparing Tokyo to a smaller town or island:",
                    options=[
                        chat_opt("o1", "でも、島の夜は東京より星がとてもきれいです。", "Still, at night on an island the stars are much prettier than in Tokyo.", "correct", "t5_region", branch_label="Island stars", feedback="Clean comparison with より!"),
                        chat_opt("o2", "はい、静かな町の方が東京より空が広いです。", "Yes, in a quiet town the sky is wider than in Tokyo.", "correct", "t5_region", branch_label="Wide sky", feedback="Clean の方が + より!"),
                        chat_opt("o3", "東京より島の星がきれいくないですか。", "Confusing negative question.", "wrong", feedback="State the comparison cleanly: 島は東京より星がきれいです."),
                    ],
                ),
                "t5_region": chat_turn(
                    [chat_msg("日本の東と西、北と南、どこへ一番行きたいですか。", "East, west, north, or south of Japan: where do you want to go most?")],
                    prompt="Choose a compass direction cleanly:",
                    options=[
                        chat_opt("o1", "南の島へ一番行きたいです。海が青いですから。", "I want to go to a southern island most, because the sea is blue.", "correct", "t6_food", branch_label="South island", feedback="Clean compass direction + 一番!"),
                        chat_opt("o2", "北の町へ行きたいです。冬の雪を見たいですから。", "I want to go to a northern town, because I want to see winter snow.", "correct", "t6_food", branch_label="North snow", feedback="Clean compass direction 北!"),
                        chat_opt("o3", "南の島を一番行きたいです。", "Uses を instead of へ/に with 行く.", "wrong", feedback="Motion verbs take へ or に: 南の島へ行きたいです."),
                    ],
                ),
                "t6_food": chat_turn(
                    [chat_msg("食べ物で、カレーとラーメンとすし、どれが一番好きですか。", "Between curry, ramen, and sushi, which do you like best?")],
                    prompt="Use 一番 for 3+ items:",
                    options=[
                        chat_opt("o1", "三つの中で、すしが一番好きです。", "Out of the three, I like sushi the best.", "correct", "t7_fruit", branch_label="Sushi #1", feedback="Exact 〜の中で一番 pattern!"),
                        chat_opt("o2", "ラーメンが一番好きです。カレーより好きです。", "I like ramen best. More than curry.", "correct", "t7_fruit", branch_label="Ramen #1", feedback="Combines superlative 一番 + comparison より!"),
                        chat_opt("o3", "三つの中で、すしの方が好きです。", "Uses の方が (for 2 items) with 3 items.", "wrong", feedback="For 3+ items, always use 一番: すしが一番好きです."),
                    ],
                ),
                "t7_fruit": chat_turn(
                    [chat_msg("果物は何が一番好きですか。リンゴですか、バナナですか。", "What fruit do you like best? Apples or bananas?")],
                    prompt="Answer comparing fruit:",
                    options=[
                        chat_opt("o1", "バナナよりリンゴの方が好きです。", "I like apples more than bananas.", "correct", "t8_trans", branch_label="Apples > bananas", feedback="Clean リンゴ + より/の方が!"),
                        chat_opt("o2", "リンゴが一番好きです。毎日一つ食べます。", "I like apples best. I eat one every day.", "correct", "t8_trans", branch_label="Apple a day", feedback="Clean counter 一つ + 一番!"),
                        chat_opt("o3", "バナナのよりリンゴがいい。", "Unnatural のより.", "wrong", feedback="Say バナナよりリンゴの方がいいです."),
                    ],
                ),
                "t8_trans": chat_turn(
                    [chat_msg("遠くへ旅行する時、新幹線とバスと飛行機、どれが一番いいですか。", "When traveling far, which is best: bullet train, bus, or plane?")],
                    prompt="Compare speed or price using より / 一番:",
                    options=[
                        chat_opt("o1", "飛行機が一番速いです。でも、新幹線も便利です。", "Planes are the fastest. Though the bullet train is also convenient.", "correct", "t9_luggage", branch_label="Plane fastest", feedback="Accurate superlative 一番速い!"),
                        chat_opt("o2", "バスは新幹線より遅いですが、一番安いです。", "The bus is slower than the bullet train, though the cheapest.", "correct", "t9_luggage", branch_label="Bus cheapest", feedback="Combines より + 一番!"),
                        chat_opt("o3", "バスは新幹線より速いです。", "Factually flipped.", "wrong", feedback="Say バスは新幹線より遅いです (or 新幹線はバスより速いです)."),
                    ],
                ),
                "t9_luggage": chat_turn(
                    [chat_msg("旅行の鞄、軽い方が便利ですか。", "Is a lighter travel bag more convenient?")],
                    prompt="Agree using 軽い / 重い:",
                    options=[
                        chat_opt("o1", "はい、重い鞄より軽い鞄の方がとても便利です。", "Yes, a light bag is much more convenient than a heavy bag.", "correct", "t10_invite", branch_label="Light > heavy", feedback="Clean comparison of 重い vs 軽い!"),
                        chat_opt("o2", "はい、軽いと歩くのが楽になりますから、軽い方が一番です。", "Yes, lighter is easier to walk with, so lighter is best.", "correct", "t10_invite", branch_label="Lighter is best", feedback="Clean 〜なります + の方が!"),
                        chat_opt("o3", "はい、軽いのより重いが便利です。", "Backwards logic and のより.", "wrong", feedback="Say 重いより軽い方が便利です."),
                    ],
                ),
                "t10_invite": chat_turn(
                    [chat_msg("つぎの休み、一緒にどこかへ行きませんか。ふねにものりましょう。", "On our next holiday, won't we go somewhere together? Let's ride a boat too!")],
                    prompt="Accept warmly with 〜ましょう:",
                    options=[
                        chat_opt("o1", "いいですね！ふねにのって、南の島へ行きましょう。", "Sounds great! Let's take a boat and go to a southern island.", "correct", "t11_bye_a", branch_label="Southern island", feedback="Clean て-chain + ふね + 〜ましょう!"),
                        chat_opt("o2", "ぜひ行きましょう！静かな町を散歩したり、写真を撮ったりしたいです。", "Definitely let's go! I want to stroll in a quiet town and take photos.", "correct", "t11_bye_b", branch_label="Quiet town", feedback="Capstone combo: ましょう + たり〜たり + たい!"),
                        chat_opt("o3", "いいえ、行きましょう。", "Contradicts いいえ.", "wrong", feedback="Accept warmly with いいですね、行きましょう!"),
                    ],
                ),
                "t11_bye_a": chat_turn(
                    [chat_msg("いいですね！話すのが楽しみです。", "Awesome! I'm excited to talk more about it.")],
                    prompt="Close the debate warmly:",
                    options=[
                        chat_opt("o1", "はい、私もです！またれんらくします。", "Yes, me too! I'll message you.", "correct", "end_nature", branch_label="Message soon", feedback="Natural friendly ending!"),
                        chat_opt("o2", "ありがとうございます！またね。", "Thanks! See you!", "correct", "end_nature", branch_label="Short", feedback="Clean sign-off."),
                        chat_opt("o3", "いいえ、ふねにのりません。", "Cancels right at the end.", "wrong", feedback="Keep it consistent: 私もです!"),
                    ],
                ),
                "t11_bye_b": chat_turn(
                    [chat_msg("今日、たくさん話して楽しかったですね。", "Talking so much today was fun, wasn't it?")],
                    prompt="Agree using past い-adj 楽しかったです:",
                    options=[
                        chat_opt("o1", "はい、とても楽しかったです！また話しましょう。", "Yes, it was very fun! Let's talk again.", "correct", "end_city", branch_label="Fun + ましょう", feedback="Exact past い-adj + 〜ましょう!"),
                        chat_opt("o2", "はい、面白かったです。ありがとうございます。", "Yes, it was interesting. Thank you.", "correct", "end_city", branch_label="Interesting", feedback="Natural wrap-up!"),
                        chat_opt("o3", "はい、楽しいでした。", "Invalid past い-adj form.", "wrong", feedback="Always say 楽しかったです!"),
                    ],
                ),
                "end_nature": chat_turn(
                    [chat_msg("はい！またね。", "Yes! See you.")],
                    is_end=True,
                    end_summary="You nailed より comparisons, どちらが, 一番 superlatives, and compass/transport fluency!",
                ),
                "end_city": chat_turn(
                    [chat_msg("はい、また話しましょう！", "Yes, let's talk again!")],
                    is_end=True,
                    end_summary="Great lively debate synthesizing all N5 comparison patterns!",
                ),
            },
        ),
        # ------------------------------------------------------------------
        # CHAT-N5-75-05: Celebrating N5 & Planning Japan (12 turns, 2 endings)
        # ------------------------------------------------------------------
        _chat(
            "CHAT-N5-75-05",
            "Celebrating N5 & Planning Japan",
            "You and Emma celebrate finishing all of JLPT N5, reflect on how far you've come, thank each other, and plan a real trip to Japan together!",
            "Emma",
            "E",
            "Study partner",
            {
                "t1": chat_turn(
                    [chat_msg("おめでとうございます！日本語の勉強が終わりましたね。どうでしたか。", "Congratulations! Our Japanese studies are finished! How was it?")],
                    prompt="Reflect using past い-adjectives and future plans:",
                    options=[
                        chat_opt("o1", "とても楽しかったです。これからも勉強するつもりです。", "It was very fun. I plan to keep studying from here too.", "correct", "t2_fun", branch_label="Fun + keep going", feedback="Clean past い-adj + 〜つもりです!"),
                        chat_opt("o2", "少し難しかったですが、とてもよかったです。", "It was a little hard, though very good.", "correct", "t2_hard", branch_label="Hard but good", feedback="Natural contrast が + irregular past よかった!"),
                        chat_opt("o3", "はい、楽しいでした。よかったです。", "Invalid past い-adj form.", "wrong", feedback="Always say 楽しかったです!"),
                    ],
                ),
                "t2_fun": chat_turn(
                    [chat_msg("私も楽しかったです！一番上手になったことは何ですか。", "I had fun too! What improved the most?")],
                    prompt="Answer using 〜こと or 〜ようになりました:",
                    options=[
                        chat_opt("o1", "日本語で話すことが一番上手になりました。", "Speaking in Japanese improved the most.", "correct", "t3_habit", branch_label="Speaking #1", feedback="Clean nominalization こと + 一番 + なりました!"),
                        chat_opt("o2", "漢字をたくさん読むことができるようになりました。", "I became able to read lots of kanji.", "correct", "t3_habit", branch_label="Reading kanji", feedback="Capstone combo: 読むことができる + なりました!"),
                        chat_opt("o3", "日本語で話すは一番上手になりました。", "Missing こと nominalizer.", "wrong", feedback="Add こと: 話すことは / 話すことが."),
                    ],
                ),
                "t2_hard": chat_turn(
                    [chat_msg("漢字は難しかったですね。でも、もうたくさん話すことができますね。", "Kanji were hard, right? Still, you can speak a lot now!")],
                    prompt="Agree warmly using 〜ことができる or 〜から:",
                    options=[
                        chat_opt("o1", "はい、前より速く読むことができます。", "Yes, I can read faster than before.", "correct", "t3_habit", branch_label="Read faster", feedback="Combines 前より + 速く + ことができます!"),
                        chat_opt("o2", "はい、一緒に勉強しましたから、上手になりました。", "Yes, because we studied together, I got better.", "correct", "t3_habit", branch_label="Studied together", feedback="Warm teamwork reply using 一緒に + から!"),
                        chat_opt("o3", "はい、速く読みますことができます。", "Uses ます before こと.", "wrong", feedback="Use plain dictionary form: 読むことができます."),
                    ],
                ),
                "t3_habit": chat_turn(
                    [chat_msg("どうやって毎日勉強しましたか。", "How did you study every day?")],
                    prompt="Share study habits using 〜たり〜たりしました:",
                    options=[
                        chat_opt("o1", "漢字を書いたり、日本語の歌を聞いたりしました。", "I wrote kanji, listened to Japanese songs, and so on.", "correct", "t4_thanks", branch_label="Write & listen", feedback="Clean た-form たり〜たりしました!"),
                        chat_opt("o2", "寝る前に本を読んだり、友達と話したりしました。", "Before sleeping I read books, talked with friends, and so on.", "correct", "t4_thanks", branch_label="Read & talk", feedback="Combines 寝る前に + たり〜たり!"),
                        chat_opt("o3", "漢字を書いてり、歌を聞いてりしました。", "Uses てり instead of たり.", "wrong", feedback="Build 〜たり from た-form: 書いたり, 聞いたり."),
                    ],
                ),
                "t4_thanks": chat_turn(
                    [chat_msg("私もあなたにノートをもらいました。ありがとうございます！", "I received lots of notes from you too. Thank you!")],
                    prompt="Thank Emma back using くれました or もらいました:",
                    options=[
                        chat_opt("o1", "こちらこそ、いつも分かりやすく教えてくれました。ありがとうございます。", "Likewise, you always explained clearly to me. Thank you.", "correct", "t5_invite", branch_label="教えてくれました", feedback="Exact directionality: you → me = くれました!"),
                        chat_opt("o2", "私もエマさんからいい本をもらいました。本当にありがとうございます。", "I also received good books from you, Emma. Thank you so much.", "correct", "t5_invite", branch_label="からもらいました", feedback="Clean receiving pattern から + もらいました!"),
                        chat_opt("o3", "エマさんは私にノートをあげました。", "Wrong giving direction.", "wrong", feedback="Never use あげる when YOU receive — use くれました or もらいました!"),
                    ],
                ),
                "t5_invite": chat_turn(
                    [chat_msg("ねえ、一緒に日本へ旅行しませんか。", "Hey, won't you travel to Japan together?")],
                    prompt="Accept enthusiastically with 〜ましょう:",
                    options=[
                        chat_opt("o1", "ぜひ行きましょう！日本で温泉に入ったり、美味しい物を食べたりしたいです。", "Definitely let's go! I want to visit hot springs and eat great food.", "correct", "t6_onsen", branch_label="Accept (温泉)", feedback="Capstone combo: ましょう + たり〜たり + たい!"),
                        chat_opt("o2", "いいですね、行きましょう！東京や京都をたくさん見たいです。", "Sounds great, let's go! I want to see lots of Tokyo and Kyoto.", "correct", "t6_cities", branch_label="Accept (東京・京都)", feedback="Warm, natural invitation acceptance!"),
                        chat_opt("o3", "いいえ、行きましょう。", "Contradicts いいえ.", "wrong", feedback="Accept warmly with ぜひ / いいですね!"),
                    ],
                ),
                "t6_onsen": chat_turn(
                    [chat_msg("いいですね！富士山も見たことがありますか。", "Awesome! Have you ever seen Mt. Fuji too?")],
                    prompt="Answer using 〜たことがある / がありません:",
                    options=[
                        chat_opt("o1", "いいえ、まだ見たことがありません。一緒に見ましょう！", "No, I haven't seen it yet. Let's see it together!", "correct", "t7_season", branch_label="See together", feedback="Clean negative experience + 〜ましょう!"),
                        chat_opt("o2", "写真だけ見たことがありますが、近くで見たいです。", "I've only seen it in photos, though I want to see it up close.", "correct", "t7_season", branch_label="Seen in photos", feedback="Natural contrast が + たいです!"),
                        chat_opt("o3", "いいえ、見ましたことがありません。", "Uses polite ました before こと.", "wrong", feedback="Use plain past た-form: 見たことがありません."),
                    ],
                ),
                "t6_cities": chat_turn(
                    [chat_msg("京都のてらもとてもきれいですね。いつごろ行くのが一番いいですか。", "Kyoto's temples are so pretty too. When is the best time to go?")],
                    prompt="Recommend a season with 一番 / より:",
                    options=[
                        chat_opt("o1", "夏より春か秋の方がいいですよ。春はさくらが一番きれいですから。", "Spring or autumn is better than summer. Cherry blossoms are prettiest in spring.", "correct", "t7_season", branch_label="Spring/Autumn", feedback="Combines より/の方が + 一番!"),
                        chat_opt("o2", "秋が一番好きです。涼しくて歩きやすいですから。", "I like autumn best. It's cool and easy to walk around.", "correct", "t7_season", branch_label="Autumn", feedback="Clean superlative + reason から!"),
                        chat_opt("o3", "春は夏より一番いいです。", "Mixes より and 一番.", "wrong", feedback="Use より for 2-item comparison, 一番 for superlative."),
                    ],
                ),
                "t7_season": chat_turn(
                    [chat_msg("東京から京都まで、新幹線とバスとどちらで行きましょうか。", "From Tokyo to Kyoto, shall we go by bullet train or bus?")],
                    prompt="Compare transport using より / 速い:",
                    options=[
                        chat_opt("o1", "バスより新幹線の方が速いですから、新幹線にのりましょう。", "The bullet train is faster than the bus, so let's take it.", "correct", "t8_gift", branch_label="Take Shinkansen", feedback="Combines より + の方が + ましょう!"),
                        chat_opt("o2", "時間はかかりますが、バスの方が安いです。", "It takes time, though the bus is cheaper.", "correct", "t8_gift", branch_label="Take bus", feedback="Natural contrast が + の方が!"),
                        chat_opt("o3", "バスは新幹線より速いです。", "Factually flipped.", "wrong", feedback="Say 新幹線はバスより速いです!"),
                    ],
                ),
                "t8_gift": chat_turn(
                    [chat_msg("日本で家族にプレゼントも買いたいですね。何を買いますか。", "We'll want to buy presents for family in Japan too! What will you buy?")],
                    prompt="Share who you'll give gifts to using あげます:",
                    options=[
                        chat_opt("o1", "母にお茶と花をあげたいです。", "I want to give tea and flowers to my mother.", "correct", "t9_prep", branch_label="Gift for mom", feedback="Exact directionality: I → mom = あげる!"),
                        chat_opt("o2", "友達に日本のリンゴや本をあげます。", "I'll give Japanese apples and books to my friends.", "correct", "t9_prep", branch_label="Gifts for friends", feedback="Clean あげます!"),
                        chat_opt("o3", "家族にプレゼントをくれます。", "Wrong direction for 'I give to family'.", "wrong", feedback="When YOU give to family, always use あげる!"),
                    ],
                ),
                "t9_prep": chat_turn(
                    [chat_msg("いいですね！旅行の前に、パスポートを忘れないでくださいね。", "Nice! Before the trip, please don't forget your passport, okay?")],
                    prompt="Confirm and add a cheerful reminder back:",
                    options=[
                        chat_opt("o1", "はい、忘れません！お金もカードも持たなければなりませんね。", "Yes, I won't forget! We must bring cash and cards too.", "correct", "t10_day1", branch_label="Checklist ok", feedback="Recycles 〜なければなりません!"),
                        chat_opt("o2", "心配しないでください！軽い鞄を持って行くつもりです。", "Please don't worry! I plan to bring a light bag.", "correct", "t10_day1", branch_label="Light bag", feedback="Recycles ないでください + 軽い + つもりです!"),
                        chat_opt("o3", "はい、パスポートを忘れらないでください。", "Wrong conjugation of 忘れる.", "wrong", feedback="忘れる is Ichidan → 忘れないでください."),
                    ],
                ),
                "t10_day1": chat_turn(
                    [chat_msg("はじめの日、東京で何をしましょうか。", "On the first day, what shall we do in Tokyo?")],
                    prompt="Plan Day 1 using 〜たり〜たり + 〜ましょう:",
                    options=[
                        chat_opt("o1", "ラーメンを食べたり、写真を撮ったり、買い物をしたりしましょう！", "Let's eat ramen, take photos, go shopping, and so on!", "correct", "t11_bye_a", branch_label="Tokyo fun", feedback="Ultimate N5 sentence: 3x 〜たり + ましょう!"),
                        chat_opt("o2", "静かなてらを見たり、温泉に入ったりしたいです。", "I want to see quiet temples and visit hot springs.", "correct", "t11_bye_b", branch_label="Temples & onsen", feedback="Natural capstone 〜たり〜たり + たい!"),
                        chat_opt("o3", "ラーメンを食べてり、撮ってりしましょう。", "Uses てり instead of たり.", "wrong", feedback="Always use た-form + り: 食べたり, 撮ったり."),
                    ],
                ),
                "t11_bye_a": chat_turn(
                    [chat_msg("いい旅行になりますね！これからも一緒にがんばりましょう。", "It'll be a great trip! Let's keep doing our best together.")],
                    prompt="Celebrate and close warmly:",
                    options=[
                        chat_opt("o1", "はい、がんばりましょう！本当にありがとうございました。", "Yes, let's do our best! Thank you so much.", "correct", "end_tokyo_kyoto", branch_label="Celebrate!", feedback="Heartfelt, natural N5 capstone sign-off!"),
                        chat_opt("o2", "はい、どうぞよろしくお願いします！", "Yes, I look forward to our journey ahead!", "correct", "end_tokyo_kyoto", branch_label="Polite wrap", feedback="Classic respectful Japanese closing!"),
                        chat_opt("o3", "いいえ、がんばりません。", "Blunt negative.", "wrong", feedback="Close warmly: がんばりましょう / ありがとうございました!"),
                    ],
                ),
                "t11_bye_b": chat_turn(
                    [chat_msg("とても楽しみです！またれんらくしますね。", "I'm so excited! I'll message you again soon.")],
                    prompt="Close the capstone chat warmly:",
                    options=[
                        chat_opt("o1", "はい、またれんらくしてください。おやすみなさい！", "Yes, message me anytime. Good night!", "correct", "end_nature_onsen", branch_label="Keep in touch", feedback="Warm, natural wrap-up!"),
                        chat_opt("o2", "はい、ありがとうございます！またね。", "Yes, thank you! See you!", "correct", "end_nature_onsen", branch_label="Warm goodbye", feedback="Simple and sincere."),
                        chat_opt("o3", "はい、旅行に行きません。", "Cancels the trip!", "wrong", feedback="Stay cheerful: ありがとうございます / またね!"),
                    ],
                ),
                "end_tokyo_kyoto": chat_turn(
                    [chat_msg("またね！日本へ行く日、楽しみですね。", "See you! I can't wait for the day we go to Japan.")],
                    is_end=True,
                    end_summary="Congratulations! You completed all 15 extended Conversation Labs across JLPT N5!",
                ),
                "end_nature_onsen": chat_turn(
                    [chat_msg("おやすみなさい！本当にありがとう。", "Good night! Thank you so much.")],
                    is_end=True,
                    end_summary="Full N5 mastery achieved — ready for Gateway Exam 05 & the Full JLPT N5 Mock Exam!",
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
        pedagogical_focus="Capstone: 5 extended 11-12 turn branching chats synthesizing all of JLPT N5 (Nodes 01-74) including た-form, experience, 〜たり〜たり, comparisons, invitations, and giving/receiving.",
        grammar_summary={
            "rule_id": "GR-N5-75",
            "name": "Conversation Lab: Full N5 Real-World Fluency",
            "syntax_pattern": "[V-た] ことがある / [V-た] り〜たり / より・一番 / 〜ませんか・ましょう / あげる・くれる・もらう",
            "explanation": "Zero new vocabulary or kanji. 5 extended single-topic capstone chats strictly limited to Nodes 01-74.",
            "particle_mechanics": "Full integration of all N5 particles, verb forms, adjective tenses, directionality, and polite discourse across sustained conversations.",
        },
        chats=chats,
    )
