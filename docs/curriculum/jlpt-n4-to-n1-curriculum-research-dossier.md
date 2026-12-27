# Platypus JLPT N4–N1 Curriculum & Exam Research Dossier (`3.0.0-hive`)

Comprehensive reference dossier containing everything needed to author node-by-node curriculum plans, `generate_batch_XX_v3.py` pipelines, Gateway Checkpoint Exams, and Full JLPT Mock Exams for **JLPT N4, N3, N2, and N1** inside the Platypus Hive NoSQL engine.

> **Important Note on Official Counts:** The Japan Foundation and JEES stopped publishing official kanji, vocabulary, and grammar lists in 2010. All character/word counts below are consensus planning estimates used across standard N4–N1 preparation curricula, while test sections, timing, question types, and scoring thresholds reflect official JLPT guidelines.

---

## 1. Cross-Level Benchmarks & Official Exam Matrix (N5 Reference + N4–N1)

### 1.1 Cumulative Content Scale & Scoring Rules

Every JLPT level is scored on a scaled **0–180** scale using Item Response Theory (IRT). Passing requires clearing **both** the overall pass mark **and** every individual sectional minimum.

| Level | Cumulative Kanji (Net New) | Cumulative Vocab (Net New) | Core Grammar Patterns (Est.) | Overall Pass Mark | Scoring Sections & Minimums | Total Test Time | Typical Study Time (Post-Prev) |
| :--- | :---: | :---: | :---: | :---: | :--- | :---: | :---: |
| **N5** *(Baseline)* | \~100–110 | \~800 | \~80 | **80 / 180** | Lang+Read: `38 / 120` · Listen: `19 / 60` | \~90 min | \~6 mo from zero |
| **N4** | \~300 (`+190–200`) | \~1,500 (`+700`) | \~80–120 new | **90 / 180** | Lang+Read: `38 / 120` · Listen: `19 / 60` | \~115 min | 6–12 mo |
| **N3** | \~650 (`+350`) | \~3,700–3,750 (`+2,200`) | \~150–200 new | **95 / 180** | Lang: `19 / 60` · Read: `19 / 60` · Listen: `19 / 60` | \~140 min | \~1 yr |
| **N2** | \~1,000 (`+350`) | \~6,000 (`+2,250`) | \~180–220 new | **90 / 180** | Lang: `19 / 60` · Read: `19 / 60` · Listen: `19 / 60` | \~155 min | 1–2 yr |
| **N1** | \~2,000 (`+1,000`) | \~10,000 (`+4,000`) | \~200–250+ new | **100 / 180** | Lang: `19 / 60` · Read: `19 / 60` · Listen: `19 / 60` | \~165 min | 1–2 yr |

*Key Exam Fact:* **N3's pass mark (95) is numerically higher than N2's (90)** because pass marks are calibrated independently per level using IRT scaling. Also note that **N4** still bundles Language Knowledge + Reading into one 120-point scoring bucket (just like N5), while **N3–N1** split Language Knowledge (60), Reading (60), and Listening (60) into three separate minimum cutoffs.

### 1.2 Official Test Section Timing

| Level | Section 1 | Section 2 | Section 3 |
| :--- | :--- | :--- | :--- |
| **N4** | Vocabulary (`25 min`) | Grammar & Reading (`55 min`) | Listening (`35 min`) |
| **N3** | Vocabulary (`30 min`) | Grammar & Reading (`70 min`) | Listening (`40 min`) |
| **N2** | Vocabulary, Grammar & Reading (`105 min`) | Listening (`50 min`) | *(2-section paper)* |
| **N1** | Vocabulary, Grammar & Reading (`110 min`) | Listening (`55 min`) | *(2-section paper)* |

*Note:* Listening durations vary slightly depending on audio length in each administration.

---

## 2. Official Question-Type Matrix & Platypus Screen Mapping

The JLPT is 100% multiple choice (no speaking or handwritten production). Map every real exam sub-type to Platypus screen types when designing nodes and mock exams:

| Domain | Official Question Sub-Type | Tested Levels | Platypus Screen Type / Schema Adaptation |
| :--- | :--- | :---: | :--- |
| **Vocab** | Kanji Reading (`漢字読み`) | N5–N1 | `EXERCISE_MULTIPLE_CHOICE` (Kanji prompt → pure hiragana options) |
| **Vocab** | Orthography / Kanji Writing (`表記`) | N5–N2 *(not N1)* | `EXERCISE_MULTIPLE_CHOICE` (Kana prompt → Kanji options) |
| **Vocab** | **Word Formation (`語形成`)** | **N2 only** | `EXERCISE_CLOZE` (prefix/suffix/compound completion: `不-`, `未-`, `-的`, `-化`, `-性`) |
| **Vocab** | Context-Defined Expressions (`文脈規定`) | N5–N1 | `EXERCISE_CLOZE` (semantic collocation/adverb/verb discrimination) |
| **Vocab** | Paraphrases (`言い換え類義`) | N5–N1 | `EXERCISE_MULTIPLE_CHOICE` (closest synonym/register match) |
| **Vocab** | Usage (`用法`) | N4–N1 | `EXERCISE_MULTIPLE_CHOICE` (4 full sentences; pick natural usage) |
| **Grammar** | Sentence Grammar / Selecting Form (`文法形式の判断`) | N5–N1 | `EXERCISE_CLOZE` (core L4 modality) |
| **Grammar** | **Sentence Composition / Star Order (`文の組み立て ★`)** | N5–N1 | `EXERCISE_WORD_BANK` (4 scrambled slots; record token at `★` index) |
| **Grammar** | Text Grammar / Discourse Cloze (`文章の文法`) | N5–N1 | Multi-blank passage `EXERCISE_CLOZE` (conjunctions, tense consistency, sentence-ending stance) |
| **Reading** | Short Passages (`短文`) | N5–N1 | `READING_PASSAGE_MC` (emails, memos, notices, short essays) |
| **Reading** | Mid-Size Passages (`中文`) | N5–N1 | `READING_PASSAGE_MC` (3–4 linked questions per passage) |
| **Reading** | Long Passages / Thematic (`長文`) | N3–N1 | `READING_PASSAGE_MC` (opinion/critique/author intent) |
| **Reading** | **Integrated Comprehension (`統合理解` — Compare Texts A & B)** | **N2–N1** | `DUAL_PASSAGE_MC` (2 opposing/related texts; synthesis questions) |
| **Reading** | Information Retrieval (`情報検索`) | N5–N1 | `INFO_RETRIEVAL_MC` (structured table/schedule/flyer payload) |
| **Listening** | Task-Based Comprehension (`課題理解`) | N5–N1 | `LISTENING_TTS_MC` (multi-speaker TTS + immediate next-action question) |
| **Listening** | Key-Point Comprehension (`ポイント理解`) | N5–N1 | `LISTENING_TTS_MC` (why/what changed/main takeaway) |
| **Listening** | General Outline (`概要理解`) | N3–N1 | `LISTENING_TTS_MC` (speaker's overall opinion/topic; no pre-printed options) |
| **Listening** | Verbal Expressions (`発話表現`) | N5–N3 | `CAPSTONE_ROLEPLAY_DIALOGUE` (situation cue → natural utterance) |
| **Listening** | Quick Response (`即時応答`) | N5–N1 | `LISTENING_TTS_MC` (1-turn rapid utterance → 3-option natural reply) |
| **Listening** | **Integrated Comprehension (`統合理解`)** | **N2–N1** | `LISTENING_TTS_MC` (long multi-speaker meeting/radio debate + 2 questions) |

---

## 3. Recommended `3.0.0-hive` Architecture Extensions for N4–N1

Because N4–N1 transition from basic sentence syntax to discourse nuance, register switching, and speed reading, extend the base N5 Hive schema with these backward-compatible fields:

1. **Progressive Furigana / Romaji Scaffolding Policy (`scaffolding_policy`):**
   * **N5:** Romaji toggle ON by default; Kana/Kanji toggle available.
   * **N4:** Kana/Furigana ON by default; Romaji toggle OFF by default (available in settings).
   * **N3:** Furigana only on **newly unlocked** N3 kanji; N5–N4 kanji rendered bare.
   * **N2–N1:** Bare Kanji by default (tap-to-reveal furigana dictionary tooltip only).
2. **TTS Speech Rate Scaling (`tts_config.speech_rate`):**
   * N5: `0.92` · N4: `0.98` · N3: `1.02` · N2: `1.08` · N1: `1.12` (approaching natural broadcast/conversation speed).
   * Support **multi-voice speaker tags** (`speaker_id: "VOICE_A" | "VOICE_B" | "ANNOUNCER"`) for N3–N1 listening dialogues.
3. **Register & Politeness Tagging (`register`):**
   * Add `"register": "plain" | "polite" | "sonkeigo" | "kenjougo" | "written_formal" | "literary_archaic" | "colloquial_contraction"` on every target sentence and grammar rule (essential for N4 Keigo through N1 literary grammar).
4. **Extended `modality` & `screen_type` Enums:**
   * Keep the 5-lesson × 15-screen cycle for core grammar nodes, adding optional `READING_PASSAGE_MC`, `DUAL_PASSAGE_MC`, `INFO_RETRIEVAL_MC`, and `STAR_ORDER_WB` (`star_position_index`) support for L5 mastery, Milestone Labs, and Batch/Final Exam payloads.
5. **Cross-Level Cumulative Registry (`level_prefix`):**
   * Namespacing IDs strictly prevents collisions: `N4-NODE-01`..`N4-NODE-XX`, `VOCAB-N4-001`.., `KANJI-N4-XXX-V1`.. (plus cross-referencing N5 IDs in `prerequisite_vocab_refs` / `prerequisite_kanji_refs`).
6. **Suggested Node & Batch Scaling (5 Nodes per Batch = 4 Grammar + 1 Milestone Lab):**
   * **N4:** **80 nodes** (`16` curriculum batches + `1` exam batch) → \~800 core vocab entries introduced + recycled N5, \~190–200 new kanji.
   * **N3:** **100 nodes** (`20` curriculum batches + `1` exam batch) → \~1,000 core lesson vocab + dedicated compound-kanji SRS pack (\~1,200 extra), \~350 new kanji.
   * **N2:** **120 nodes** (`24` curriculum batches + `1` exam batch) → \~1,200 core lesson vocab + business/news/word-formation pack, \~350 new kanji.
   * **N1:** **120–140 nodes** (`24–28` curriculum batches + `1` exam batch) → literary/abstract/idiomatic core + \~1,000 new kanji via radical-family studios.

---

## 4. JLPT N4 Research Blueprint (Elementary / Daily Life Independence)

### 4.1 Proficiency Profile & Primary Exam Traps

* **Core Goal:** Understand everyday conversations at slightly slower-than-natural speed, read short coherent passages on familiar topics, and navigate daily life/workplace basics (benchmark for Japan's SSW visa / JFT-Basic).
* **Top 4 N4 Traps to Drill:**
  1. **Transitive vs. Intransitive Verb Pairs** (`開ける/開く`, `閉める/閉まる`, `消す/消える`, `つける/つく`, `始める/始まる`, `壊す/壊れる`) + `〜てあります` (intentional state) vs `〜ています` (natural/resultant state).
  2. **The 4 Conditionals** (`〜と`, `〜ば`, `〜たら`, `〜なら`) — exact nuance restrictions (e.g., `〜と` cannot take requests/volition in the result clause).
  3. **Giving & Receiving (`あげる・くれる・もらう`)** — speaker perspective (`内`/`外` in-group vs out-group) + `〜てあげる・〜てくれる・〜てもらう`.
  4. **Keigo Basics (`敬語`)** — strict separation of Honorific (`尊敬語`: `いらっしゃる/おっしゃる/召し上がる/ご覧になる`) vs Humble (`謙譲語`: `参る/申す/いただく/拝見する/伺う`).

### 4.2 Complete N4 Grammar Taxonomy (Suggested 16 Batches / 80 Nodes)

| Cluster | Batches | Grammar Families & Core Patterns |
| :--- | :---: | :--- |
| **1. Potential & Volitional** | `01–02` | Potential verb forms (Group 1/2/3: `行ける・食べられる・できる・来られる`), `〜が聞こえる/見える`, Volitional (`〜よう/〜おう`), `〜ようと思う/思っている`, `〜つもり` vs `〜予定` |
| **2. Transitive/Intransitive & Aspect** | `03–04` | Core trans/intrans pairs (`を` vs `が`), `〜てしまう` (completion/regret), `〜てある` (prepared state), `〜ておく` (preparation in advance), `〜てみる` (trying), `〜ていく/てくる` (spatial/temporal) |
| **3. Conditionals (All 4)** | `05–06` | `〜と` (natural/automatic), `〜ば` (hypothetical/general), `〜たら` (sequential/specific/past discovery), `〜なら` (contextual/advice), `〜ても` (concessive "even if"), `〜のに` (unexpected contrast) |
| **4. Quotation, Hearsay & Conjecture** | `07–08` | Plain-form quotation (`〜と思う/〜と言う`), Embedded questions (`〜かどうか`, `〜[QW]か`), `〜そう` (looks like — adj/verb stem), `〜そう` (hearsay — plain), `〜よう/みたい` (resemblance), `〜らしい` (evidence/hearsay), `〜かもしれない` / `〜はず` / `〜でしょう` |
| **5. Passive, Causative & Causative-Passive** | `09–10` | Passive (`〜られる`: direct, indirect/suffering, impersonal), Causative (`〜させる`: make/let + `〜させてください`), Causative-passive (`〜させられる`: forced to do) |
| **6. Giving/Receiving & Favors** | `11–12` | `あげる/くれる/もらう`, `さしあげる/くださる/いただく`, `〜てあげる/〜てくれる/〜てもらう`, `〜ていただけませんか` / `〜てくれませんか` |
| **7. Advice, Nominalization & Clauses** | `13–14` | `〜たほうがいい/〜ないほうがいい`, `〜べき` preview, `〜の` vs `〜こと` nominalization, `〜ために` (purpose/cause), `〜ように` (goal/indirect request), `〜すぎる` (excess), `〜やすい/〜にくい`, `〜ながら`, `〜し〜し` |
| **8. Keigo Basics & Discourse** | `15–16` | Honorific (`お+V-stem+になる`, `おっしゃる・いらっしゃる・召し上がる・なさる`), Humble (`お+V-stem+する`, `申す・参る・いたす・いただく・拝見する・伺う`), Polite requests (`お/ご〜ください`), Connectors (`それで・そこで・すると・しかし・ところが`), Gateway Exams & Final N4 Mock |

### 4.3 N4 Kanji & Vocabulary Priorities

* **Kanji (\~190–200 new → \~300 total):** Verbs of motion/transfer/communication (`届・運・送・借・貸・建・集・始・終・動・止・働・変・考・答・試・験`), society/daily life (`会・社・員・院・病・薬・堂・館・場・所・意・味・経・験・計・画・予・定・都・合`), nature/seasons/travel (`海・池・林・森・風・雪・雲・旅・船・橋・道・町・村・市・京`), abstract modifiers (`重・軽・強・弱・暗・明・広・狭・太・細・特・別・普・通・正・急`).
* **Vocab (+700 new → \~1,500 total):** Trans/intrans verb pairs, compound verbs (`始める/終わる`, `〜出す`, `〜込む`), abstract nouns (`経験・予定・理由・計画・質問・説明・相談・連絡・予約`), frequency/degree adverbs (`ずっと・すっかり・ほとんど・必ず・絶対に・たまに・すぐ・やっと`).

### 4.4 N4 Exam Blueprint (`MOCK-N4-FINAL`)

* **Vocabulary (`25 min`, \~28–30 items):** Kanji Reading (8), Orthography (6), Context (8), Paraphrase (5), Usage (5).
* **Grammar & Reading (`55 min`, \~35 items):** Sentence Grammar (15), `★` Composition (5), Text Grammar (5), Short Passages (4), Mid Passage (4), Info Retrieval (2).
* **Listening (`35 min`, \~21–28 items):** Task-Based (8), Key-Point (7), Verbal Expressions (5), Quick Response (8).

---

## 5. JLPT N3 Research Blueprint (Intermediate Bridge)

### 5.1 Proficiency Profile & Primary Exam Traps

* **Core Goal:** Bridge everyday elementary Japanese and real-world native media (NHK Easy News, casual speech, workplace emails, opinion essays). **The biggest jump in JLPT** — vocabulary more than doubles (`~1,500 → ~3,750`).
* **Top 4 N3 Traps to Drill:**
  1. **Colloquial Spoken Contractions** (heavily tested in Listening & dialogue): `〜ちゃう/〜じゃう` (`〜てしまう`), `〜とく` (`〜ておく`), `〜てる` (`〜ている`), `〜なきゃ/〜なくちゃ` (`〜なければならない`), `〜って` (`と言う`/`とは`).
  2. **Look-Alike Grammar Nuances:** `〜おかげで` (positive cause) vs `〜せいで` (negative blame); `〜ばかり` (just did / only) vs `〜ところ` (just about to / in the middle of / just finished); `〜ことにする` (speaker decides) vs `〜ことになる` (external/system decision); `〜ようになる` (gradual change) vs `〜ようにする` (conscious effort).
  3. **Compound Kanji & Polysemous Reading Shifts:** High-volume 2-kanji Sino-Japanese (*kango*) nouns (`影響・傾向・環境・確認・調査・改善`).
  4. **Reading Pacing & Discourse Markers:** Distinguishing author opinion (`〜のではないだろうか`, `〜べきだ`, `〜わけだ`) from quoted third-party claims (`〜と言われている`).

### 5.2 Complete N3 Grammar Taxonomy (Suggested 20 Batches / 100 Nodes)

| Domain | Key Patterns to Cover |
| :--- | :--- |
| **Time, Aspect & Completion** | `〜たばかり` vs `〜たところ`, `〜ているところ`, `〜つつある`, `〜てばかりいる`, `〜たびに`, `〜うちに` (while still), `〜間に` vs `〜間`, `〜た途端`, `〜際(に)`, `〜きり`, `〜っぱなし`, `〜ついでに` |
| **Cause, Result & Blame** | `〜おかげで` vs `〜せいで`, `〜ため(に)`, `〜ことから`, `〜によって` (by/due to/depending on), `〜あまり`, `〜だけに`, `〜わけだ` / `〜わけではない` / `〜わけにはいかない` |
| **Contrast, Concession & Conditions** | `〜くせに`, `〜のに`, `〜にもかかわらず`, `〜としても` / `〜といっても`, `〜たとえ〜ても`, `〜限り`, `〜さえ〜ば`, `〜ならともかく`, `〜とは限らない`, `〜どころか`, `〜ばかりでなく` |
| **Purpose, Effort & State Change** | `〜ようにする` vs `〜ようになる`, `〜ことにする` vs `〜ことになる`, `〜ことになっている`, `〜ように` (so that), `〜ために` (volitional purpose), `〜ようとする` (try to) |
| **Conjecture, Evaluation & Stance** | `〜べきだ`, `〜はずだ` / `〜はずがない`, `〜に違いない`, `〜恐れがある`, `〜にちがいない`, `〜っぽい`, `〜がち`, `〜気味`, `〜かけ`, `〜向け` vs `〜向き`, `〜らしい` vs `〜みたい` vs `〜ようだ` |
| **Topic Framing & Emphasis** | `〜について` / `〜に関して`, `〜に対して`, `〜にとって`, `〜として`, `〜を通じて` / `〜を通して`, `〜を中心に`, `〜をはじめ`, `〜にわたって`, `〜だけあって`, `〜ほど〜ない`, `〜こそ` |
| **Spoken Contractions & Keigo** | `〜ちゃう/じゃう`, `〜とく`, `〜なきゃ`, `〜って`, `〜なんか`, `〜んだもん`, `お/ご〜いただく`, `〜させていただく`, `〜てくださる` |

### 5.3 N3 Kanji & Vocabulary Priorities

* **Kanji (+350 new → \~650 total):** Focus on high-frequency semantic components (news, work, emotion, society, nature, movement): `関・係・連・対・象・効・果・原・因・結・論・意・見・感・情・態・度・記・録・報・告・経・済・政・治・環・境・健・康・安・全・危・険・調・査・確・認・改・善`.
* **Vocab (+2,250 new → \~3,750 total):** Pair every node's core vocab with a **kango compound drill** (guess meaning from known kanji radicals), compound verbs (`取り出す`, `打ち合わせる`, `乗り換える`, `引き受ける`), and **onomatopoeia/mimetic adverbs** (`ぴったり・すっきり・がっかり・ほっと・しっかり・きちんと・ふと・つい`).

### 5.4 N3 Exam Blueprint (`MOCK-N3-FINAL`)

* **Vocabulary (`30 min`, \~35 items):** Kanji Reading (8), Orthography (6), Context (11), Paraphrase (5), Usage (5).
* **Grammar & Reading (`70 min`, \~39 items):** Sentence Grammar (13), `★` Composition (5), Text Grammar (5), Short Passages (4), Mid Passages (2×3=6), Long Passage (4), Info Retrieval (2).
* **Listening (`40 min`, \~28 items):** Task-Based (6), Key-Point (6), General Outline (3), Verbal Expressions (4), Quick Response (9).

---

## 6. JLPT N2 Research Blueprint (Pre-Advanced / Workplace & News)

### 6.1 Proficiency Profile & Primary Exam Traps

* **Core Goal:** Read newspapers, editorials, business emails, and critiques; follow natural-speed conversations and broadcasts. Widely recognized benchmark for working professionally in Japanese companies.
* **Top 4 N2 Traps to Drill:**
  1. **Word Formation (`語形成`) — Unique to N2:** Prefix/suffix productivity (`不・未・無・非・反・再・各・当・諸・両・全` + `-的・-性・-化・-感・-力・-率・-費・-料・-代・-賃・-式・-別・-済・-付`).
  2. **Written Formal vs. Spoken Equivalents:** `〜ず(に)` vs `〜ないで`, `〜ざるを得ない`, `〜に際し(て)`, `〜にあたって`, `〜をもって`, `〜を問わず`.
  3. **Reading Speed & Dual-Text Synthesis (`統合理解`):** Comparing two short editorials on a shared issue under strict `105 min` combined timing (Vocab + Grammar + Reading share one clock!).
  4. **Nuance Triplets:** `〜ものの` vs `〜とはいえ` vs `〜にもかかわらず`; `〜かねる` (unable politely) vs `〜かねない` (might cause negative outcome); `〜つつ` vs `〜ながら`; `〜てたまらない` vs `〜てならない` vs `〜てしかたがない`.

### 6.2 Complete N2 Grammar Taxonomy (Suggested 24 Batches / 120 Nodes)

| Domain | Key Patterns to Cover |
| :--- | :--- |
| **Formal Topic, Scope & Basis** | `〜にあたって`, `〜に際して`, `〜に関して`, `〜をめぐって`, `〜にかけては`, `〜に沿って`, `〜に基づいて`, `〜に応じて`, `〜のもとで`, `〜を問わず`, `〜抜きにして`, `〜をはじめ` |
| **Contrast, Concession & Limitation** | `〜ものの`, `〜とはいえ`, `〜にもかかわらず`, `〜反面`, `〜一方(で)`, `〜つつ(も)`, `〜からといって`, `〜わけにはいかない`, `〜にすぎない`, `〜どころではない`, `〜ともなると` |
| **Cause, Consequence & Inevitability** | `〜ことから`, `〜あまり`, `〜あげく`, `〜末(に)`, `〜次第`, `〜だけに`, `〜だからこそ`, `〜ざるを得ない`, `〜かねない` vs `〜かねる`, `〜ほかない`, `〜ないわけにはいかない` |
| **Degree, Tendency & Extreme Emotion** | `〜てたまらない`, `〜てならない`, `〜てしかたがない`, `〜てやまない`, `〜がたい`, `〜づらい`, `〜抜く`, `〜切る`, `〜得る / 〜得ない`, `〜がち`, `〜っぽい`, `〜だらけ`, `〜まみれ` |
| **Temporal & Sequential Precision** | `〜に先立って`, `〜た途端`, `〜次第` (as soon as), `〜や否や` (bridge to N1), `〜かと思うと`, `〜ないうちに`, `〜に連れて`, `〜に従って`, `〜とともに`, `〜たびに`, `〜て以来` |
| **Assertion, Rhetoric & Business Register** | `〜わけだ / 〜というものではない / 〜にほかならない`, `〜に限る`, `〜に限らず`, `〜とは限らない`, `〜というより`, `〜というか`, `〜っけ`, `〜ものだ` (general truth/nostalgia/advice), `〜ことだ` (advice), `〜ことになっている`, Business Keigo (`お〜申し上げる`, `〜いたしかねます`, `〜賜る` preview) |

### 6.3 N2 Kanji & Vocabulary Priorities

* **Kanji (+350 new → \~1,000 total):** Business, law, economics, academia, media, psychology (`企・業・契・約・損・益・収・支・預・債・税・率・値・額・削・減・拡・大・維・持・促・進・把・握・懸・念・是・正・評・価・批・判・提・案・協・議・承・諾`).
* **Vocab (+2,250 new → \~6,000 total):** Productive affix families (`語形成`), abstract Sino-Japanese verbs (`〜する`), transitive/formal pairs (`検討する・把握する・指摘する・実施する・適用する・懸念する`), business collocations & nuanced adverbs (`到底・あえて・むしろ・せめて・一応・いわば・かえって・たちまち`).

### 6.4 N2 Exam Blueprint (`MOCK-N2-FINAL`)

* **Language Knowledge & Reading (`105 min` combined, \~75 items):**
  * *Vocab:* Kanji Reading (5), Orthography (5), **Word Formation (5)**, Context (7), Paraphrase (5), Usage (5).
  * *Grammar:* Sentence Grammar (12), `★` Composition (5), Text Grammar (5).
  * *Reading:* Short Passages (5), Mid Passages (3×3=9), **Integrated Dual Text A/B (2)**, Thematic Long Passage (3), Info Retrieval (2).
* **Listening (`50 min`, \~31 items):** Task-Based (5), Key-Point (6), General Outline (5), Quick Response (11), **Integrated Multi-Speaker (4)**.

---

## 7. JLPT N1 Research Blueprint (Advanced / Near-Native Academic & Literary)

### 7.1 Proficiency Profile & Primary Exam Traps

* **Core Goal:** Read complex abstract essays, editorials, literary passages, and technical/legal texts with nuanced logical flow; follow fast, unscripted debates and lectures.
* **Note on Exam Format:** **No Orthography (`表記`) section** and **no Word Formation (`語形成`) section** — Vocabulary focuses heavily on rare/literary kanji readings, subtle context collocations, close paraphrases, and exact sentence usage.
* **Top 4 N1 Traps to Drill:**
  1. **Classical/Literary Fossil Grammar (`文語由来`):** `〜ずんば`, `〜べく`, `〜んばかり`, `〜まじき`, `〜べからず`, `〜たる`, `〜たりとも`, `〜極まりない`, `〜に足る`, `〜を禁じ得ない`, `〜と相まって`.
  2. **Negative/Double-Negative Nuance:** `〜ないものでもない` (not impossible), `〜なくはない`, `〜ずにはおかない`, `〜ずにはすまない`, `〜ないまでも`, `〜を余儀なくされる`.
  3. **Author Stance & Discourse Traps in Reading:** Subtle hedging, irony, concession-then-rebuttal structure (`確かに〜だが、しかし〜`, `〜とはいえ、必ずしも〜とは言い切れない`).
  4. **Listening Trap — Rapid Opinion Shifts & Hedged Refusals:** Speakers reversing their initial stance mid-conversation or politely declining without saying `いいえ`.

### 7.2 Complete N1 Grammar Taxonomy (Suggested 24–28 Batches / 120–140 Nodes)

| Domain | Key Patterns to Cover |
| :--- | :--- |
| **Extreme Concession & Contrast** | `〜といえども`, `〜であれ〜であれ`, `〜であろうと`, `〜ながらも`, `〜ものを`, `〜とはいえ`, `〜にしてみれば / 〜にしたら`, `〜をよそに`, `〜をものともせず`, `〜はさておき`, `〜ならまだしも`, `〜はおろか` |
| **Inevitable Result & Compulsion** | `〜ずにはおかない`, `〜ずにはすまない`, `〜ないではおかない`, `〜を余儀なくされる`, `〜ざるを得ない`, `〜の至り`, `〜の極み`, `〜てやまない`, `〜きらいがある`, `〜を禁じ得ない` |
| **Time, Immediacy & Simultaneous** | `〜や否や`, `〜が早いか`, `〜そばから`, `〜なり`, `〜てからというもの`, `〜をもって`, `〜を皮切りに`, `〜に至って(は)`, `〜にかかわらず`, `〜かたがた`, `〜かたわら` |
| **Hypothetical, Limit & Boundary** | `〜としたら / 〜とあって`, `〜あっての`, `〜いかんにかかわらず / 〜いかんで`, `〜たりとも`, `〜だに`, `〜すら`, `〜までだ / 〜までのことだ`, `〜ないまでも`, `〜なくして(は)` |
| **Formal Logic, Basis & Comparison** | `〜に即して`, `〜を踏まえて`, `〜に鑑みて`, `〜に照らして`, `〜に則って`, `〜と相まって`, `〜にとどまらず`, `〜にもまして`, `〜はおろか`, `〜ともなれば`, `〜ならではの` |
| **Literary, Archival & Evaluation** | `〜んばかり`, `〜べく / 〜べくもない`, `〜べからざる`, `〜まじき`, `〜ごとき / 〜ごとく`, `〜極まりない`, `〜に足る / 〜に足りない`, `〜のなんのって`, `〜というところだ`, `〜めく / 〜びる / 〜ぶる / 〜じみる` |

### 7.3 N1 Kanji & Vocabulary Priorities

* **Kanji (+1,000 new → \~2,000 total):** Near-full Jōyō kanji coverage (`2,136` characters). Group by **phonetic-radical families** (e.g., `青→清晴静精請情`, `包→抱泡胞砲飽`) rather than grade order so learners decode unknown compounds on sight.
* **Vocab (+4,000 new → \~10,000 total):** Abstract academic/philosophical terms (`概念・本質・根拠・矛盾・妥当・顕著・普遍・網羅`), literary adjectives/verbs (`甚だしい・辛うじて・怠る・憂慮する・凌ぐ・蔑ろにする・損なう`), native idiomatic phrases (`気が置けない・足を引っ張る・目がない・板挟み`), and subtle synonym clusters (e.g., `解消 vs 解決 vs 釈明 vs 弁解`).

### 7.4 N1 Exam Blueprint (`MOCK-N1-FINAL`)

* **Language Knowledge & Reading (`110 min` combined, \~70 items):**
  * *Vocab:* Kanji Reading (6), Context (7), Paraphrase (6), Usage (6). *(No Orthography; no Word Formation.)*
  * *Grammar:* Sentence Grammar (10), `★` Composition (5), Text Grammar (4).
  * *Reading:* Short Passages (4), Mid Passages (3×3=9), Long Passage (4), **Integrated Dual Text A/B (2)**, Thematic Long Essay (3), Info Retrieval (2).
* **Listening (`55 min`, \~36 items):** Task-Based (6), Key-Point (7), General Outline (6), Quick Response (13), **Integrated Multi-Speaker (4)**.

---

## 8. Cross-Level QA & Generation Verification Checklist

Enforce these automated checks in every `generate_batch_XX_v3.py` script from N4 through N1:

1. **Schema & TTS Parity:** `schema_version == "3.0.0-hive"`, zero static audio keys, valid `reading_type` enum, 5-key `grammar_summary`, `modality` (never `lesson_type`), `SYNTAX_FORMULA` (never `SYNTAX_CARD`), `hint` + 3-strike `mistake_policy`.
2. **Pure Hiragana TTS Input:** `ja_to_kana()` longest-match-first table with hard `ValueError` on ASCII (`[A-Za-z]`), `"dont."`, leftover Kanji, or leftover Katakana (allowing `ー` `U+30FC`).
3. **Cumulative Zero-Leak Gating:** Every `vocab_ref` and `kanji_variant_ref` in a screen must trace to the current node, an earlier node in the same level, or a lower level (N5 < N4 < N3 < N2 < N1).
4. **Target-Only Telemetry Guard:** Keep `has_kanji_in_target` guard on `kana_triggers` so homophones inside compounds never create false-positive kanji telemetry refs.
5. **Intra-Lesson Uniqueness:** Zero duplicate `target_sentence_ja` or `prompt` strings within any 15-screen lesson.
6. **Modality Purity:** L3 strictly `1 SYNTAX_FORMULA + 14 EXERCISE_WORD_BANK` (with atomic token splitting and `★` index where applicable); L4 strictly `1 SYNTAX_FORMULA + 14 EXERCISE_CLOZE` (exact `[___]` reconstruction).
7. **Milestone Labs:** Every 5th node (`05, 10, 15, ...`) sets `is_conversation_milestone_lab: true`, `core_vocabulary: []`, `unlocked_kanji_variants: []`.
8. **Exam Blueprint Fidelity:** Every level's final exam batch (`MOCK-N4-FINAL` through `MOCK-N1-FINAL`) includes **both** overall score calculation (`0–180`) and **hard sectional cutoff failure checks** (`38/120` + `19/60` for N4; `19/60` × 3 for N3–N1) plus per-node weak-area remediation links.

---

## 9. Recommended Reference Sources for Content Verification

* **Official JLPT Framework & Results Guidelines:** `jlpt.jp` / JEES test section specifications (timing, item types, IRT scaling, pass marks).
* **N4 Textbooks & Syllabi:** *Minna no Nihongo Shokyū II*, *Genki II*, *Shin Kanzen Master N4 (Bunpō / Dokkai)*.
* **N3 Textbooks & Syllabi:** *Tobira* / *Quartet I*, *Shin Kanzen Master N3*, *Nihongo Sō Matome N3*.
* **N2 Textbooks & Syllabi:** *Shin Kanzen Master N2*, *Nihongo Sō Matome N2*, *Try! N2*, *Quartet II*.
* **N1 Textbooks & Syllabi:** *Shin Kanzen Master N1*, *Nihongo Sō Matome N1*, *Try! N1*.
* **Kanji Decomposition & Stroke Order:** *KanjiVG* (SVG stroke data), Jōyō kanji list (`2,136` characters), phonetic-component radical groupings for N2–N1.