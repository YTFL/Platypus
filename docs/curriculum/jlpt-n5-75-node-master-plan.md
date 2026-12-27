# Platypus JLPT N5 — Master 75-Node Curriculum Plan & Exam Blueprint (`3.0.0-hive`)

Reconstructed authoritative specification covering **all 75 curriculum nodes** across **15 batches** (`N5-NODE-01`–`N5-NODE-75`, 5 nodes/batch), **5 Gateway Checkpoint Exams**, and **1 Full JLPT N5 Mock Exam** (Batch 16). Use this document as the **single source of truth** when regenerating `generate_batch_01_v3.py` through `generate_batch_16_exams.py` from scratch.

## 1. Locked Architectural & Pedagogical Rules (`3.0.0-hive`)

* **Hive Target:** `schema_version: "3.0.0-hive"`, `hive_box_target: "curriculum_nodes_box"`, `hive_document_key == node_id` (`^N5-NODE-[0-9]{2}$`).
* **Audio Policy:** Native Android `TextToSpeech` only (`provider: "ANDROID_NATIVE_TTS"`, `locale: "ja-JP"`, `speech_rate: 0.92`, `pitch: 1.0`, `uses_static_audio_files: false`). Zero `.mp3`/`.ogg`/`audio_uri` fields.
* **Pure Hiragana `target_sentence_kana`:** Longest-match-first `KANJI_TO_KANA_TOKENS` (single kanji at the end). Allows prolonged sound mark `ー` (`U+30FC`). Hard `ValueError` on any ASCII (`[A-Za-z]`), `dont.`, Kanji, or Katakana.
* **Latin Subtext:** Base ASCII Hepburn without macrons (`Hepburn_Base_ASCII_No_Macrons`).
* **Katakana Loanwords:** Standard Katakana in `surface_text` with `kanji: null` (never Hiragana in `surface_text` with Katakana in `kanji`).
* **Strict 5-Lesson × 15-Screen Modality Purity (75 Unique Screens/Node, 5,625 Total Screens):**
  * **L1 (`INTRO_RAW_SYNTAX`):** `N VOCAB_INTRO` (0 in Labs) + 1 `SYNTAX_FORMULA` + 1 `EXERCISE_MATCH_PAIRS` + remaining `EXERCISE_MULTIPLE_CHOICE` = 15.
  * **L2 (`POLARITY_VARIATION`):** 1 `SYNTAX_FORMULA` + 1 `EXERCISE_MATCH_PAIRS` + 13 pure negative/contrastive drills = 15.
  * **L3 (`SYNTACTIC_ASSEMBLY`):** 1 `SYNTAX_FORMULA` + **14 pure `EXERCISE_WORD_BANK`** screens = 15. Atomic morpheme tokens (`田中` + `さん`, `私` + `の`, `僕`/`俺` pronoun injection whenever `私` appears), punctuated & unpunctuated `acceptable_answers`.
  * **L4 (`PARTICLE_CLOZE_DISCRIMINATION`):** 1 `SYNTAX_FORMULA` + **14 pure `EXERCISE_CLOZE`** screens = 15 (zero `EXERCISE_MATCH_PAIRS`, exact `[___]` reconstruction).
  * **L5 (`MASTERY_CHALLENGE` / `CAPSTONE_ROLEPLAY_DIALOGUE`):** 1 `SYNTAX_FORMULA` + 1 `EXERCISE_MATCH_PAIRS` + 13 mixed capstone / multi-turn dialogue screens = 15.
* **Milestone Labs (`05, 10, 15, ..., 75`):** `is_conversation_milestone_lab: true`, `core_vocabulary: []` (0 new words), `unlocked_kanji_variants: []` (0 new kanji). Synthesize strictly prior unlocked content.
* **Telemetry & 3-Strike Policy:** Per-screen `vocab_refs`, `kanji_variant_refs` (target-only, `has_kanji_in_target` guard on `kana_triggers`), `grammar_explanation`, `default_diagnostic`, `hint`, and `mistake_policy: {max_strikes_before_solution: 3, counts_toward_accuracy_after_solution: false}`.
* **Grammar Summary Schema:** 5 keys (`rule_id`, `name`, `syntax_pattern`, `explanation`, `particle_mechanics`). Lesson objects use `modality` (never `lesson_type`). Intro cards use `SYNTAX_FORMULA` (never `SYNTAX_CARD`).
* **Kanji `reading_type` Enum:** Strictly `onyomi`, `kunyomi`, `onyomi_noun`, `kunyomi_rendaku`, `kunyomi_spatial`, `special_jukujikun`, `counter`.

## 2. Complete 75-Node Curriculum Specification (Batches 01–15)

### Batch 01 (`N5-NODE-01`–`N5-NODE-05`): Identity, Questions, Demonstratives & Milestone Lab 1

| Node ID | Slug & Focus | Grammar Pattern | Core Vocab | Kanji Variants Unlocked | Conversational / Trap Focus |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `N5-NODE-01` | `nominal-identity-polite-copula` — **Nominal Identity & Polite Copula** | \[N1\] は \[N2\] です / ではありません | 私, 学生, 先生, 日本人, アメリカ人 | 私 (V1:わたし), 学 (V1:がく), 生 (V1:せい), 先 (V1:せん), 日 (V1:に), 本 (V1:ほん), 人 (V1:じん) | Self-introductions; polite copula; `はじめまして` |
| `N5-NODE-02` | `interrogative-particle-ka-elliptical` — **Interrogative Particle か & Elliptical Queries** | \[S\] ですか / はい、そうです / いいえ、そうではありません | 田中, スミス, はい, いいえ, そう | 田 (V1:た), 中 (V1:なか) | Yes/no questions, binary replies, elliptical `田中さんは？`, softener `ね` |
| `N5-NODE-03` | `demonstrative-pronouns-kore-sore-are` — **Demonstrative Pronouns (これ・それ・あれ・どれ)** | これ/それ/あれ は \[N\] です / どれ が \[N\] ですか | これ, それ, あれ, どれ, 本, ペン | 本 (V2:ほん noun) | Spatial deixis (speaker/listener/distant), focus `が` with `どれ` |
| `N5-NODE-04` | `demonstrative-determiners-kono-sono-ano` — **Demonstrative Determiners (この・その・あの・どの)** | \[この/その/あの/どの\] \[N\] は \[Pred\] / 誰・方 | 辞書, 傘, 時計, 誰, 方 | 時 (V1:と), 計 (V1:けい), 方 (V1:かた) | Prenominal determiners vs standalone pronouns; asking `誰ですか` / `どなたですか` |
| `N5-NODE-05` | `conversation-milestone-lab-01` — **Conversation Milestone Lab 1: Introductions & Belongings** | Synthesis of Nodes 01–04 (0 new words) | — (0 new) | — (0 new) | 5 multi-turn dialogues: first meetings, belongings, aizuchi `ああ、そうですか` |

### Batch 02 (`N5-NODE-06`–`N5-NODE-10`): Possessive の, Spatial Coordinates, Additive も & Milestone Lab 2

| Node ID | Slug & Focus | Grammar Pattern | Core Vocab | Kanji Variants Unlocked | Conversational / Trap Focus |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `N5-NODE-06` | `genitive-particle-no-possession` — **Genitive & Possessive Particle の** | \[N1\] の \[N2\] / 私の / 誰の | 大学, 車, 友達, 私の, 誰の | 大 (V1:だい), 車 (V1:くるま), 友 (V1:とも) | Ownership, affiliation, pronoun substitution (`私のです`) |
| `N5-NODE-07` | `spatial-coordinates-koko-soko-asoko` — **Spatial Coordinates (ここ・そこ・あそこ・どこ)** | \[Entity\] は \[ここ/そこ/あそこ/どこ\] です | ここ, そこ, あそこ, どこ, 教室, 図書館 | 学 (V2:がっ geminate), 校 (V1:こう) | Locating campus facilities; asking directions politely with `すみません` |
| `N5-NODE-08` | `additive-particle-mo` — **Additive Particle も & Cumulative Identity** | \[N\] も \[Pred\] (affirmative & negative parallelism) | も, 会社員, 銀行員, 専門 | 会 (V1:かい), 社 (V1:しゃ), 行 (V1:こう) | `も` replacing `は` for inclusive topics and parallel negatives |
| `N5-NODE-09` | `negative-deixis-polar-discrimination` — **Negative Deixis & Polar Discrimination** | いいえ、違います / \[N\] ではありません | 間違い, 本当, 違います, じゃありません | 間 (V1:ま) | Correcting misconceptions politely; casual negative `じゃありません` |
| `N5-NODE-10` | `conversation-milestone-lab-02` — **Conversation Milestone Lab 2: Campus Locations & Ownership** | Synthesis of Nodes 06–09 (0 new words) | — (0 new) | — (0 new) | 5 multi-turn dialogues: lost-and-found, campus tour, workplace intro |

### Batch 03 (`N5-NODE-11`–`N5-NODE-15`): Existence (あります・います), Spatial Positions & Milestone Lab 3 | **Checkpoint:** Gateway Exam 01 (Nodes 01–15)

| Node ID | Slug & Focus | Grammar Pattern | Core Vocab | Kanji Variants Unlocked | Conversational / Trap Focus |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `N5-NODE-11` | `inanimate-existence-arimasu` — **Inanimate Existence (〜があります / ありません)** | \[Place\] に \[Inanimate N\] があります / ありません | あります, 机, 椅子, 部屋, 鍵 | 机 (V1:つくえ), 部 (V1:へ), 屋 (V1:や) | Existence particle `に` + subject `が`; negative `ありません` |
| `N5-NODE-12` | `animate-existence-imasu` — **Animate Existence (〜がいます / いません)** | \[Place\] に \[Animate N\] がいます / いません | います, 犬, 猫, 男, 女, 子供 | 犬 (V1:いぬ), 猫 (V1:ねこ), 男 (V1:おとこ), 女 (V1:おんな), 子 (V1:こ) | Animate vs inanimate existence contrast (`います` vs `あります`) |
| `N5-NODE-13` | `spatial-positions-above-below-inside` — **Core Spatial Positions (上・下・中・前・後ろ)** | \[Ref\] の \[上/下/中/前/後ろ\] に \[N\] が \[あります/います\] | 上, 下, 中, 前, 後ろ | 上 (V1:うえ), 下 (V1:した), 中 (V2:なか), 前 (V1:まえ), 後 (V1:うし.ろ) | Relative spatial anchoring with genitive `の` |
| `N5-NODE-14` | `adjacency-and-proximity` — **Adjacency & Proximity (右・左・間・隣・近く・外)** | \[Ref\] の \[右/左/隣/近く/外\] / \[A\] と \[B\] の間 | 右, 左, 間, 隣, 近く, 外 | 右 (V1:みぎ), 左 (V1:ひだり), 間 (V2:あいだ), 近 (V1:ちか.く), 外 (V1:そと) | Directional left/right, `間` with `と`, neighborhood proximity |
| `N5-NODE-15` | `conversation-milestone-lab-03` — **Conversation Milestone Lab 3: Describing Rooms & Neighborhoods** | Synthesis of Nodes 11–14 (0 new words) | — (0 new) | — (0 new) | 5 multi-turn dialogues: apartment layout, pet search, landmark directions (+ **Gateway Exam 01**) |

### Batch 04 (`N5-NODE-16`–`N5-NODE-20`): Transitive Verbs (を), Action Location (で) & Milestone Lab 4

| Node ID | Slug & Focus | Grammar Pattern | Core Vocab | Kanji Variants Unlocked | Conversational / Trap Focus |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `N5-NODE-16` | `transitive-marker-o-daily-actions` — **Transitive Marker を & Daily Consumption Verbs** | \[S\] は \[O\] を \[Verb-ます / ません\] | 食べます, 飲みます, 買います, パン, コーヒー | 食 (V1:た.べます), 飲 (V1:の.みます), 買 (V1:か.います) | Direct object `を`; polite non-past affirmative/negative verbs |
| `N5-NODE-17` | `perceptual-and-communication-verbs` — **Perceptual & Communication Verbs (見・聞・読・書・話)** | \[O\] を \[見ます/聞きます/読みます/書きます/話します\] | 見ます, 聞きます, 読みます, 書きます, 話します | 見 (V1:み.ます), 聞 (V1:き.きます), 読 (V1:よ.みます), 書 (V1:か.きます), 話 (V1:はな.します) | Input/output verbs; `何` as direct object (`何を見ますか`) |
| `N5-NODE-18` | `action-location-de` — **Action Location Particle で (vs Existence に)** | \[Place\] で \[Action Verb\] (contrasted with \[Place\] に \[あります/います\]) | 店, 駅, レストラン, 働きます, 勉強します | 店 (V1:みせ), 駅 (V1:えき), 働 (V1:はたら.きます), 勉 (V1:べん), 強 (V1:きょう) | Disambiguating `で` (event/action site) vs `に` (static location) |
| `N5-NODE-19` | `instrumental-de-tools-and-languages` — **Instrumental で (Tools, Media & Languages)** | \[Tool/Language\] で \[Verb\] / 〜で何と言いますか | 箸, 手, 紙, 英語, 電話 | 手 (V1:て), 紙 (V1:かみ), 英 (V1:えい), 語 (V1:ご), 電 (V1:でん) | Means/instruments (`箸で食べます`, `日本語で話します`) |
| `N5-NODE-20` | `conversation-milestone-lab-04` — **Conversation Milestone Lab 4: Cafes, Work & Everyday Verbs** | Synthesis of Nodes 16–19 (0 new words) | — (0 new) | — (0 new) | 5 multi-turn dialogues: cafe ordering, study habits, asking how to say words |

### Batch 05 (`N5-NODE-21`–`N5-NODE-25`): Motion Vectors (へ・に), Transit (で), Accompaniment (と) & Milestone Lab 5

| Node ID | Slug & Focus | Grammar Pattern | Core Vocab | Kanji Variants Unlocked | Conversational / Trap Focus |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `N5-NODE-21` | `motion-vectors-he-ni` — **Motion Vectors (へ・に) with 行きます・来ます・帰ります** | \[Dest\] へ/に \[行きます/来ます/帰ります\] | 行きます, 来ます, 帰ります, 家, 国 | 行 (V2:い.きます), 来 (V1:き.ます), 帰 (V1:かえ.ります), 家 (V1:いえ), 国 (V1:くに) | Directional `へ` vs destination `に`; `どこへも行かない` preview |
| `N5-NODE-22` | `transit-and-means-of-transport` — **Transit & Means of Transport (〜で行きます)** | \[Vehicle\] で / 歩いて \[Dest\] へ \[行きます/来ます\] | 電車, バス, タクシー, 自転車, 歩いて | 車 (V2:しゃ), 歩 (V1:ある.いて) | Exception: `歩いて` (on foot) takes **no `で`**; transfer verbs |
| `N5-NODE-23` | `accompaniment-particle-to` — **Accompaniment Particle と & Meeting Verbs** | \[Person\] と \[Action\] / \[Person\] に会います | 家族, 父, 母, 兄, 姉, 会います | 父 (V1:ちち), 母 (V1:はは), 兄 (V1:あに), 姉 (V1:あね), 会 (V2:あ.います) | `と` for companions vs `に` for `会います`; `一人で` (alone) |
| `N5-NODE-24` | `origin-and-terminus-kara-made` — **Spatial Origin & Terminus (〜から〜まで)** | \[A\] から \[B\] まで \[かかります/歩きます\] | から, まで, 空港, ホテル, どのくらい | 空 (V1:くう), 港 (V1:こう) | Distance/route bounds `家から駅まで`; travel duration question `どのくらい` |
| `N5-NODE-25` | `conversation-milestone-lab-05` — **Conversation Milestone Lab 5: Commuting & Getting Around** | Synthesis of Nodes 21–24 (0 new words) | — (0 new) | — (0 new) | 5 multi-turn dialogues: commuting route, meeting friends, airport directions |

### Batch 06 (`N5-NODE-26`–`N5-NODE-30`): Clock Time (に), Relative Time, Days of Week & Milestone Lab 6 | **Checkpoint:** Gateway Exam 02 (Nodes 16–30)

| Node ID | Slug & Focus | Grammar Pattern | Core Vocab | Kanji Variants Unlocked | Conversational / Trap Focus |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `N5-NODE-26` | `clock-time-particle-ni` — **Clock Time Particle に (〜時・〜分・半)** | \[Time\] に \[Action Verb\] / 今何時ですか | 今, 時, 分, 半, 起きます, 寝ます | 今 (V1:いま), 時 (V2:じ), 分 (V1:ふん/ぷん), 半 (V1:はん), 起 (V1:お.きます), 寝 (V1:ね.ます) | Specific clock time takes `に`; `〜時〜分` reading exceptions (4/7/9時, 1/6/8/10分) |
| `N5-NODE-27` | `relative-time-expressions` — **Relative Time Words (No に Required)** | 今日・明日・昨日・毎日・今年 (zero `に` rule) | 今日, 明日, 昨日, 毎日, 毎朝 | 明 (V1:あした), 昨 (V1:きのう), 毎 (V1:まい), 朝 (V1:あさ) | Contrast: relative time (`今日`, `毎日`) never takes `に` |
| `N5-NODE-28` | `temporal-spans-am-pm` — **Temporal Spans & Daily Schedules (午前・午後・から〜まで)** | 午前/午後 \[Time\] から \[Time\] まで / 休み | 午前, 午後, 昼, 夜, 休み | 午 (V1:ご), 前 (V2:ぜん), 後 (V2:ご), 昼 (V1:ひる), 夜 (V1:よる), 休 (V1:やす.み) | Daily routine windows (`9時から5時まで`); `〜ごろ` approximation |
| `N5-NODE-29` | `days-of-the-week-and-months` — **Days of the Week & Calendar Basics (月〜日・今週)** | \[Day\] 曜日 に / 何曜日ですか / 今週・来週 | 月曜日, 火曜日, 水曜日, 木曜日, 金曜日, 土曜日, 日曜日 | 月 (V1:げつ), 火 (V1:か), 水 (V1:すい), 木 (V1:もく), 金 (V1:きん), 土 (V1:ど), 曜 (V1:よう) | 7 weekdays + `今週/来週/先週` (`毎週` drops `に`, specific day takes `に`) |
| `N5-NODE-30` | `conversation-milestone-lab-06` — **Conversation Milestone Lab 6: Daily Schedules & Appointments** | Synthesis of Nodes 26–29 (0 new words) | — (0 new) | — (0 new) | 5 multi-turn dialogues: scheduling meetings, opening hours, weekly routine (+ **Gateway Exam 02**) |

### Batch 07 (`N5-NODE-31`–`N5-NODE-35`): Numbers, Native & Classifier Counters, Duration & Milestone Lab 7

| Node ID | Slug & Focus | Grammar Pattern | Core Vocab | Kanji Variants Unlocked | Conversational / Trap Focus |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `N5-NODE-31` | `numbers-prices-and-currency` — **Large Numbers, Prices & Currency (百・千・万・円・いくら)** | これは \[Number\] 円です / いくらですか | いくら, 百, 千, 万, 円 | 百 (V1:ひゃく), 千 (V1:せん), 万 (V1:まん), 円 (V1:えん) | Sound shifts: `三百/六百/八百`, `三千/八千`; shopping prices |
| `N5-NODE-32` | `native-counters-hitotsu-to-too` — **Native Japanese Counters (一つ〜十・いくつ)** | \[Item\] を \[一つ/二つ/三つ...\] ください | 一つ, 二つ, 三つ, いくつ, ください | 一 (V1:ひと), 二 (V1:ふた), 三 (V1:みっ), 四 (V1:よっ), 五 (V1:いつ) | Generic object counting 1–10 + polite request `〜をください` |
| `N5-NODE-33` | `classifier-counters-nin-mai-hon-dai` — **Classifier Counters (〜人・〜枚・〜本・〜台・〜冊)** | \[N\] が/を \[Number + Classifier\] あります/います | 人, 枚, 本, 台, 冊, いくつ | 人 (V2:にん), 六 (V1:ろく), 七 (V1:なな), 八 (V1:はち), 九 (V1:きゅう), 十 (V1:じゅう) | People (`一人/二人` irregular), flat (`枚`), cylindrical (`本`), machines (`台`), books (`冊`) |
| `N5-NODE-34` | `duration-and-frequency` — **Duration & Frequency (〜時間・〜週間・〜ヶ月・〜年・〜回)** | \[Duration\] \[Verb\] / \[Period\] に \[N\] 回 | 時間, 週間, 年, 回, だけ | 週 (V1:しゅう), 年 (V1:ねん), 回 (V1:かい), 少 (V1:すこ.し), 多 (V1:おお.い) | Duration takes no `に`; frequency `一週間に二回`; `全部/だけ/たくさん` |
| `N5-NODE-35` | `conversation-milestone-lab-07` — **Conversation Milestone Lab 7: Shopping, Quantities & Frequency** | Synthesis of Nodes 31–34 (0 new words) | — (0 new) | — (0 new) | 5 multi-turn dialogues: bakery/store checkout, group seating, habit frequency |

### Batch 08 (`N5-NODE-36`–`N5-NODE-40`): Past Tense (〜ました・〜ませんでした・〜でした), Lists (や/など) & Milestone Lab 8

| Node ID | Slug & Focus | Grammar Pattern | Core Vocab | Kanji Variants Unlocked | Conversational / Trap Focus |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `N5-NODE-36` | `past-affirmative-mashita` — **Past Affirmative Verbs (〜ました)** | \[Time\] \[O\] を \[Verb-ました\] | 行きました, 食べました, 買いました, 見ました, 映画 | 映 (V1:えい), 画 (V1:が) | Converting `〜ます` to `〜ました`; pairing with `昨日/先週` |
| `N5-NODE-37` | `past-negative-masendeshita` — **Past Negative Verbs (〜ませんでした)** | \[Time\] \[O\] を \[Verb-ませんでした\] | 行きませんでした, 食べませんでした, しませんでした, 音楽, 写真 | 音 (V1:おん), 楽 (V1:がく), 写 (V1:しゃ), 真 (V1:しん) | Denying past actions; `何も〜ませんでした` / `どこへも〜ませんでした` |
| `N5-NODE-38` | `copula-past-deshita` — **Copula Past & Past Negative (〜でした・〜ではありませんでした)** | \[N\] でした / \[N\] ではありませんでした | でした, ではありませんでした, 雨, 天気, 仕事 | 雨 (V1:あめ), 天 (V1:てん), 気 (V1:き), 仕 (V1:し), 事 (V1:ごと) | Past nouns & weather (`昨日は雨でした`); past `じゃありませんでした` |
| `N5-NODE-39` | `exhaustive-vs-partial-lists-ya-nado` — **Exhaustive vs Partial Lists (と vs や〜など)** | \[A\] と \[B\] (exhaustive) vs \[A\] や \[B\] (など) (partial) | や, など, 果物, 野菜, 肉, 魚 | 果 (V1:くだ), 物 (V1:もの), 肉 (V1:にく), 魚 (V1:さかな) | Complete lists (`と`) vs representative examples (`や...など`) |
| `N5-NODE-40` | `conversation-milestone-lab-08` — **Conversation Milestone Lab 8: Weekend Recaps & Past Events** | Synthesis of Nodes 36–39 (0 new words) | — (0 new) | — (0 new) | 5 multi-turn dialogues: talking about yesterday, weekend trips, grocery hauls |

### Batch 09 (`N5-NODE-41`–`N5-NODE-45`): い-Adjectives (Non-Past, Negative, Past, Past Negative) & Milestone Lab 9 | **Checkpoint:** Gateway Exam 03 (Nodes 31–45)

| Node ID | Slug & Focus | Grammar Pattern | Core Vocab | Kanji Variants Unlocked | Conversational / Trap Focus |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `N5-NODE-41` | `i-adjective-non-past-and-prenominal` — **い-Adjective Non-Past & Noun Modification** | \[S\] は \[〜い\] です / \[〜い\] \[Noun\] | 大きい, 小さい, 新しい, 古い, 高い, 安い | 大 (V2:おお.きい), 小 (V1:ちい.さい), 新 (V1:あたら.しい), 古 (V1:ふる.い), 高 (V1:たか.い), 安 (V1:やす.い) | Direct noun modification without `の`; `とても` / `少し` degree modifiers |
| `N5-NODE-42` | `i-adjective-negative-and-ii-irregular` — **い-Adjective Negative (〜くないです) & Irregular いい** | \[〜い\] → \[〜くないです / 〜くありません\] (いい→よくない) | いい, 悪い, 忙しい, 楽しい, あまり | 悪 (V1:わる.い), 忙 (V1:いそが.しい), 楽 (V2:たの.しい) | `いい` → `よくない`; `あまり + negative` mandatory pairing |
| `N5-NODE-43` | `i-adjective-past-katta` — **い-Adjective Past Affirmative (〜かったです)** | \[〜い\] → \[〜かったです\] (いい→よかった) | 暑い, 寒い, 美味しい, 難しい, 優しい | 暑 (V1:あつ.い), 寒 (V1:さむ.い), 難 (V1:むずか.しい) | Past weather/food/exam impressions; `よかったです` |
| `N5-NODE-44` | `i-adjective-past-negative-kunakatta` — **い-Adjective Past Negative (〜くなかったです)** | \[〜い\] → \[〜くなかったです\] (いい→よくなかった) | 広い, 狭い, 長い, 短い, 遠い, 近い | 広 (V1:ひろ.い), 長 (V1:なが.い), 遠 (V1:とお.い), 近 (V2:ちか.い) | Full 4-cell い-adjective matrix consolidated |
| `N5-NODE-45` | `conversation-milestone-lab-09` — **Conversation Milestone Lab 9: Reviews, Weather & Prices** | Synthesis of Nodes 41–44 (0 new words) | — (0 new) | — (0 new) | 5 multi-turn dialogues: restaurant review, weather small talk, hotel comparison (+ **Gateway Exam 03**) |

### Batch 10 (`N5-NODE-46`–`N5-NODE-50`): な-Adjectives, Likes/Desires & Competence (〜が好き・欲しい・上手) & Milestone Lab 10

| Node ID | Slug & Focus | Grammar Pattern | Core Vocab | Kanji Variants Unlocked | Conversational / Trap Focus |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `N5-NODE-46` | `na-adjectives-full-matrix` — **な-Adjectives (4-Cell Matrix & きれい Exception)** | \[〜な\] \[N\] / \[〜\] です・ではありません・でした・ではありませんでした | 静か, 賑やか, 便利, 有名, きれい, 元気 | 静 (V1:しず.か), 便 (V1:べん), 有 (V1:ゆう), 名 (V1:めい), 元 (V1:げん) | `きれい` & `有名` are **な-adjectives** despite ending in い |
| `N5-NODE-47` | `likes-and-dislikes-ga-suki-kirai` — **Likes & Dislikes (〜が好き・嫌い・大好き)** | \[N\] が \[好き/嫌い/大好き\] です (never を) | 好き, 嫌い, 大好き, スポーツ, 料理 | 好 (V1:す.き), 嫌 (V1:きら.い), 料 (V1:りょう), 理 (V1:り) | Topic `は` + liked/disliked object `が`; `どんな [N] が好きですか` |
| `N5-NODE-48` | `desires-hoshii-and-tai` — **Wants & Desires (〜が欲しい & 〜たいです)** | \[N\] が欲しいです / \[V-stem\] たいです (+ negative) | 欲しい, 食べ物, 飲み物, 買い物, 旅行 | 欲 (V1:ほ.しい), 旅 (V1:りょ), 行 (V3:こう) | `〜たい` conjugates like an い-adjective (`〜たくない/〜たかった`) |
| `N5-NODE-49` | `competence-and-understanding` — **Competence & Understanding (上手・下手・分かる)** | \[Skill/Lang\] が \[上手/下手/分かります/分かりません\] | 上手, 下手, 分かります, 漢字, 歌 | 上 (V2:じょう), 手 (V2:ず), 分 (V2:わ.かります), 漢 (V1:かん), 字 (V1:じ), 歌 (V1:うた) | Particle `が` (never `を`) with ability/competence; `あまり分かりません` |
| `N5-NODE-50` | `conversation-milestone-lab-10` — **Conversation Milestone Lab 10: Hobbies, Wishes & City Life** | Synthesis of Nodes 46–49 (0 new words) | — (0 new) | — (0 new) | 5 multi-turn dialogues: hobby chat, travel wishes, describing hometown |

### Batch 11 (`N5-NODE-51`–`N5-NODE-55`): て-Form Conjugation (Godan, Ichidan, Irregular) & Requests (〜てください) & Milestone Lab 11

| Node ID | Slug & Focus | Grammar Pattern | Core Vocab | Kanji Variants Unlocked | Conversational / Trap Focus |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `N5-NODE-51` | `godan-te-form-part-1` — **Godan て-Form I (う・つ・る → って / む・ぶ・ぬ → んで)** | Group 1 verb stem transformations (`買って・待って・飲んで`) | 待ちます, 持ちます, 帰ります, 遊びます, 死にます | 待 (V1:ま.ちます), 持 (V1:も.ちます), 遊 (V1:あそ.びます) | Consonant-stem sound rules; chaining actions with `〜て` |
| `N5-NODE-52` | `godan-te-form-part-2` — **Godan て-Form II (く→いて・ぐ→いで・す→して & 行く→行って)** | Group 1 velar/sibilant rules + `行く → 行って` exception | 急ぎます, 泳ぎます, 貸します, 出します, 消します | 急 (V1:いそ.ぎます), 泳 (V1:およ.ぎます), 出 (V1:だ.します) | High-frequency irregular `行く → 行って` (never `行いて`) |
| `N5-NODE-53` | `ichidan-and-irregular-te-form` — **Ichidan & Irregular て-Form (食べて・して・来て)** | Group 2 drop `ます` + `て`; Group 3 `する→して`, `来る→来て` | 開けます, 閉めます, 教えます, 降ります, つけます | 開 (V1:あ.けます), 閉 (V1:し.めます), 教 (V1:おし.えます), 降 (V1:ふ.ります) | All three verb groups' `て`-form consolidated |
| `N5-NODE-54` | `polite-requests-te-kudasai-and-sequencing` — **Polite Requests (〜てください) & Action Sequencing (〜て、〜)** | \[V-て\] ください / \[V1-て\]、\[V2-ます\] | ゆっくり, もう一度, 名前, 住所, 窓 | 窓 (V1:まど), 住 (V1:じゅう), 所 (V1:しょ) | Asking politely (`待ってください`, `見せてください`); sequential `朝起きて、ご飯を食べて...` |
| `N5-NODE-55` | `conversation-milestone-lab-11` — **Conversation Milestone Lab 11: Classroom, Cafe & Street Requests** | Synthesis of Nodes 51–54 (0 new words) | — (0 new) | — (0 new) | 5 multi-turn dialogues: classroom requests, taxi directions, multi-step errands |

### Batch 12 (`N5-NODE-56`–`N5-NODE-60`): Permission (〜てもいい), Prohibition (〜てはいけない), Progressive (〜ている) & Milestone Lab 12 | **Checkpoint:** Gateway Exam 04 (Nodes 46–60)

| Node ID | Slug & Focus | Grammar Pattern | Core Vocab | Kanji Variants Unlocked | Conversational / Trap Focus |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `N5-NODE-56` | `permission-te-mo-ii` — **Asking & Granting Permission (〜てもいいですか)** | \[V-て\] もいいですか / はい、\[V-て\] もいいです | 入ります, 座ります, 撮ります, 使います, 質問 | 入 (V1:はい.ります), 座 (V1:すわ.ります), 使 (V1:つか.います), 質 (V1:しつ), 問 (V1:もん) | Polite permission inquiries (`写真を撮ってもいいですか`) |
| `N5-NODE-57` | `prohibition-te-wa-ikenai` — **Prohibition & Rules (〜てはいけません)** | \[V-て\] はいけません / ここでは \[V-て\] はだめです | 触ります, 吸います, 走ります, 駐車, 禁煙 | 走 (V1:はし.ります), 止 (V1:と.まります), 立 (V1:た.ちます) | Rules & signs (`ここに入ってはいけません`); refusal pairing with `〜てもいいですか` |
| `N5-NODE-58` | `progressive-aspect-te-iru` — **Progressive Aspect (〜ています Ongoing Action)** | \[V-て\] います / 今何をしていますか | 作ります, 洗います, 歌います, 練習, 音楽を聞く | 作 (V1:つく.ります), 洗 (V1:あら.います), 練 (V1:れん), 習 (V1:しゅう) | Ongoing action right now (`今、本を読んでいます`) |
| `N5-NODE-59` | `resultant-state-te-iru` — **Resultant State & Habits (〜ています State / Habit)** | 結婚しています・住んでいます・知っています (〜ません) | 結婚します, 住みます, 知ります, 持ちます, 着ます | 知 (V1:し.っています), 着 (V1:き.ます), 婚 (V1:こん) | Negative exception: `知っています` ↔ **`知りません`** (not `知っていません`) |
| `N5-NODE-60` | `conversation-milestone-lab-12` — **Conversation Milestone Lab 12: Rules, Museums & Living Updates** | Synthesis of Nodes 56–59 (0 new words) | — (0 new) | — (0 new) | 5 multi-turn dialogues: museum rules, phone call check-in, roommate status (+ **Gateway Exam 04**) |

### Batch 13 (`N5-NODE-61`–`N5-NODE-65`): Plain Negative (ない-Form), Obligation & Reasons (から・ので・が) & Milestone Lab 13

| Node ID | Slug & Focus | Grammar Pattern | Core Vocab | Kanji Variants Unlocked | Conversational / Trap Focus |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `N5-NODE-61` | `plain-negative-nai-form` — **Plain Negative (ない-Form) Across All 3 Groups** | Godan `あ`-row+`ない` (`う→わない`, `ある→ない`) / Ichidan `ない` / `しない・こない` | 忘れます, なくします, 返します, 急ぎません, 危ない | 忘 (V1:わす.れます), 返 (V1:かえ.します), 危 (V1:あぶ.ない) | High-frequency irregulars: `ある → ない`, `する → しない`, `来る → こない` |
| `N5-NODE-62` | `negative-requests-nai-de-kudasai` — **Negative Requests (〜ないでください)** | \[V-ない\] でください | 触らないで, 言います, 心配します, パスポート, 靴 | 言 (V1:い.います), 心 (V1:しん), 配 (V1:ぱい), 靴 (V1:くつ) | Asking someone **not** to do something (`忘れないでください`, `心配しないでください`) |
| `N5-NODE-63` | `obligation-and-non-obligation` — **Obligation (〜なければならない) & Exemption (〜なくてもいい)** | \[V-なく\] てはいけません・なければなりません / \[V-なく\] てもいいです | 払います, 出かけます, 薬, 病気, 宿題 | 払 (V1:はら.います), 病 (V1:びょう), 宿 (V1:しゅく), 題 (V1:だい) | `must do` vs `don't have to do` contrast |
| `N5-NODE-64` | `reasons-and-contrast-kara-node-ga` — **Reasons & Clause Connectors (〜から・〜ので・〜が)** | \[Reason\] から、\[Result\] / \[Clause 1\] が、\[Clause 2\] | なぜ, どうして, 遅れます, 頭, 痛い | 頭 (V1:あたま), 痛 (V1:いた.い), 遅 (V1:おそ.れます) | Explaining reasons (`時間がないので`), polite contrast `が`/`けど` |
| `N5-NODE-65` | `conversation-milestone-lab-13` — **Conversation Milestone Lab 13: Health, Rules & Making Excuses** | Synthesis of Nodes 61–64 (0 new words) | — (0 new) | — (0 new) | 5 multi-turn dialogues: clinic visit, deadline reminders, explaining being late |

### Batch 14 (`N5-NODE-66`–`N5-NODE-70`): Dictionary Form, Potential (ことができる), Nominalization & Intentions & Milestone Lab 14

| Node ID | Slug & Focus | Grammar Pattern | Core Vocab | Kanji Variants Unlocked | Conversational / Trap Focus |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `N5-NODE-66` | `plain-dictionary-form-and-noun-mod` — **Plain Dictionary Form (る-Form) & Noun Modification** | Godan/Ichidan/Irregular dictionary forms + `[Plain V] [Noun]` | 登ります, 撮ります, 弾きます, 山, 川, 花 | 山 (V1:やま), 川 (V1:かわ), 花 (V1:はな), 空 (V2:そら) | Plain verb citations; modifying nouns (`私が読む本`) |
| `N5-NODE-67` | `potential-koto-ga-dekiru` — **Potential Ability (〜ことができます / できます)** | \[N\] ができます / \[V-dict\] ことができます | できます, 運転, ギター, 料理, 泳ぐ | 運 (V1:うん), 転 (V1:てん) | Expressing capability (`漢字を読むことができます`, `運転ができます`) |
| `N5-NODE-68` | `nominalization-koto-and-hobbies` — **Nominalization with こと & Hobbies (趣味は〜ことです)** | 趣味は \[N / V-dict こと\] です | 趣味, 集めます, 散歩, 練習, 歌う | 耳 (V1:みみ), 目 (V1:め), 口 (V1:くち), 足 (V1:あし) | Turning verbs into noun phrases (`写真を撮ること`); self-intro expansion |
| `N5-NODE-69` | `intentions-tsumori-and-before-mae-ni` — **Intentions (〜つもりです) & Sequencing (〜前に / 〜なる)** | \[V-dict\] つもりです / \[V-dict\] 前に / \[い→く/な→に\] なります | つもり, 前に, なります, 冬, 夏, 春, 秋 | 春 (V1:はる), 夏 (V1:なつ), 秋 (V1:あき), 冬 (V1:ふゆ) | Future plans (`日本へ行くつもりです`), `食べる前に手を洗います`, state change `暖かくなります` |
| `N5-NODE-70` | `conversation-milestone-lab-14` — **Conversation Milestone Lab 14: Skills, Hobbies & Future Plans** | Synthesis of Nodes 66–69 (0 new words) | — (0 new) | — (0 new) | 5 multi-turn dialogues: job/club interview, hobby swap, seasonal vacation planning |

### Batch 15 (`N5-NODE-71`–`N5-NODE-75`): Plain Past (た-Form), Experience, Comparisons, Invitations & Capstone Lab 15 | **Checkpoint:** Gateway Exam 05 (Nodes 61–75) + Full JLPT N5 Mock Exam (Batch 16)

| Node ID | Slug & Focus | Grammar Pattern | Core Vocab | Kanji Variants Unlocked | Conversational / Trap Focus |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `N5-NODE-71` | `plain-past-ta-form` — **Plain Past (た-Form) Across All 3 Verb Groups** | Mirror of `て`-form (`って→った`, `んで→んだ`, `いて→いた`, `した`, `来た`) | 会った, 食べた, 行った, 見た, した, 来た | 東 (V1:ひがし), 西 (V1:にし), 南 (V1:みなみ), 北 (V1:きた) | Building `た`-form cleanly from `て`-form; casual past + noun mod (`昨日見た映画`) |
| `N5-NODE-72` | `experience-ta-koto-ga-aru-and-tari` — **Life Experience (〜たことがある) & Non-Exhaustive Actions (〜たり〜たりする)** | \[V-た\] ことがあります / \[V1-た\] り、\[V2-た\] りします | ことがあります, 富士山, 温泉, 掃除, 洗濯 | 富 (V1:ふ), 士 (V1:じ), 白 (V1:しろ.い), 黒 (V1:くろ.い), 赤 (V1:あか.い), 青 (V1:あお.い) | Past experience (`日本へ行ったことがあります`); representative weekend actions (`〜たり〜たりします`) |
| `N5-NODE-73` | `comparisons-and-superlatives` — **Comparisons & Superlatives (〜より・どちら・一番)** | \[A\] は \[B\] より \[Adj\] / \[A\] と \[B\] とどちらが \[Adj\] / \[Group\] で一番 \[Adj\] | より, どちら, 一番, 速い, 遅い, 重い, 軽い | 速 (V1:はや.い), 番 (V1:ばん), 重 (V1:おも.い), 軽 (V1:かる.い) | Two-way comparisons, `どちらも`, superlative `季節の中で春が一番好きです` |
| `N5-NODE-74` | `invitations-and-giving-receiving` — **Invitations & Giving/Receiving (〜ませんか・〜ましょう・あげる/くれる/もらう)** | 一緒に \[V-ませんか / V-ましょう / V-ましょうか\] / あげる・くれる・もらう | ませんか, ましょう, あげます, くれます, もらいます, プレゼント | 力 (V1:ちから), 気 (V2:き), 光 (V1:ひかり) | Polite invites, offers of help (`持ちましょうか`), directionality of `あげる/くれる/もらう` |
| `N5-NODE-75` | `conversation-milestone-lab-15` — **Capstone Milestone Lab 15: Full N5 Real-World Fluency** | Synthesis of Nodes 01–74 (0 new words) | — (0 new) | — (0 new) | 5 extended multi-turn capstones: trip planning, restaurant & shopping, cultural exchange, clinic & directions (+ **Gateway Exam 05 & Full Mock Exam**) |

## 3. Batch 16: Exams & JLPT N5 Readiness Gateways

All exams live in `generate_batch_16_exams.py` (`hive_box_target: "exams_box"`) using native Android TTS for all listening/audio prompts.

### 3.1 Gateway Checkpoint Exams (5 Mini-Exams)

| Exam ID | Unlocks After | Scope | Questions | Time Limit | Pass Threshold | Sections Tested |
| :--- | :--- | :--- | :---: | :---: | :---: | :--- |
| `GW-N5-01` | `N5-NODE-15` | Batches 01–03 (`01–15`) | 30 | 20 min | 75% | Vocab/Kanji (10), Grammar/Particles `は/が/の/も/に` (10), Mini-Dialogues (10) |
| `GW-N5-02` | `N5-NODE-30` | Batches 04–06 (`16–30`) | 35 | 25 min | 75% | Transitive `を`/Location `で`/Motion `へ・に` (12), Time & Weekdays (13), Reading/TTS (10) |
| `GW-N5-03` | `N5-NODE-45` | Batches 07–09 (`31–45`) | 40 | 30 min | 75% | Counters & Prices (10), Past `〜ました/でした` & Lists (12), *i*-Adjective 4-cell Matrix (18) |
| `GW-N5-04` | `N5-NODE-60` | Batches 10–12 (`46–60`) | 40 | 30 min | 75% | *na*-Adj/Likes/Wants/Abilities (12), *te*-Form All 3 Groups (14), `〜てもいい/はいけない/ている` (14) |
| `GW-N5-05` | `N5-NODE-75` | Batches 13–15 (`61–75`) | 45 | 35 min | 80% | `ない`-Form & Obligation (12), Dict/Potential/Intentions (13), `た`-Form/Experience/Comparisons/Giving (20) |

### 3.2 Full JLPT N5 Mock Exam (`MOCK-N5-FINAL`)

Mirrors the official JLPT N5 exam structure, section weighting, and scoring scale (**0–180 total**, **overall pass ≥ 80/180**, **minimum sectional pass ≥ 38/120 Language Knowledge+Reading and ≥ 19/60 Listening**):

| Section | Official JLPT Time | Items | Question Sub-Types |
| :--- | :---: | :---: | :--- |
| **1. Language Knowledge (Vocabulary)** | 20 min | 35 | Kanji Reading (12), Orthography (8), Context-Defined Expressions (10), Paraphrases (5) |
| **2. Language Knowledge (Grammar) & Reading** | 40 min | 32 | Sentence Grammar/Particles (16), Star-Order Sentence Composition `★` (5), Short Passages (3), Mid Passage (2×4=8), Info Retrieval Poster/Schedule (2) |
| **3. Listening (Native Android TTS)** | 30 min | 24 | Task-Based Comprehension (7), Key-Point Comprehension (6), Verbal Expressions/Aisatsu (5), Quick Response (6) |
| **Total** | **90 min** | **91** | Full readiness score + per-node diagnostic weak-point map linking directly back to `N5-NODE-XX` |

## 4. JLPT N5 Completeness Checklist (Zero-Gap Audit)

* **Total Nodes:** `75` (`60` grammar nodes + `15` Milestone Labs across 15 batches)
* **Total Lessons & Screens:** `375` lessons × `15` screens = `5,625` unique screens
* **Unique Core Vocabulary Planned:** `~318` primary entries (plus set phrases, counters, and recycled compounds)
* **Particles Covered:** `は`, `が`, `を`, `に`, `で` (location & instrument & transit), `へ`, `と` (exhaustive & companion), `も`, `の`, `か`, `から` (time/space & reason), `まで`, `や`, `など`, `ね`, `よ`, `より`, `ので`
* **Verb Forms Covered:** `〜ます / 〜ません / 〜ました / 〜ませんでした`, `〜たい`, `〜てください`, `〜て` (all 3 groups + `行く→行って`), `〜てもいい`, `〜てはいけない`, `〜ている` (progressive & resultant state + `知っています/知りません`), `ない`-form (`ある→ない`, `する→しない`, `来る→こない`), `〜ないでください`, `〜なければならない / 〜なくてもいい`, dictionary form + noun mod, `〜ことができる`, `〜つもり`, `〜前に`, `た`-form, `〜たことがある`, `〜たり〜たりする`, `〜ませんか / 〜ましょう / 〜ましょうか`, `あげる / くれる / もらう`
* **Adjective Forms Covered:** Full 4-cell matrix for both *i*-adjectives (including irregular `いい → よくない / よかった / よくなかった`) and *na*-adjectives (including `きれい` / `有名`), degree modifiers (`とても / あまり / 少し`), state change (`〜く/に なります`), comparisons (`より / どちら / 一番`)
* **Core Kanji Coverage:** Progressive multi-reading unlocks spanning JLPT N5 (\~100+ base characters across numbers, time/weekdays, people/family, directions/positions, places/nature, colors/sizes, core verbs, and adjectives), unlocked strictly in or before the node where they appear.
* **Regeneration Sequence:** `Batch 01` → `Batch 15` (5 nodes/script, strict `validate_node_payload()` gate) → `Batch 16` (`GW-N5-01`–`05` + `MOCK-N5-FINAL`).