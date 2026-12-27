# JLPT N5–N1 Verified Sources & Data Reference Guide

Authoritative, verifiable links and open machine-readable datasets for independently generating, cross-checking, and validating complete **JLPT N5, N4, N3, N2, and N1** curriculum plans and mock exams inside the Platypus `3.0.0-hive` architecture.

> **Important Note on "Official" Lists:** The Japan Foundation and JEES stopped publishing official kanji, vocabulary, and grammar lists in 2010. Any N5–N1 list online is compiled from pre-2010 syllabi, past exams, and standard textbooks. The **official** standards you can verify directly against are the **test format, section timing, question types, scoring rules, and JF Can-do descriptors**.

---

## 1. Official JLPT & Japan Foundation Sources

| Resource | URL | What to Verify There |
| :--- | :--- | :--- |
| **JLPT Official Site** | https://www.jlpt.jp/ | Canonical announcements, exam rules, and official updates *(note: main page periodically enters maintenance)* |
| **JEES Test Sections & Answer Time PDF** | https://info.jees-jlpt.jp/wp-content/uploads/2025/02/e14ec2a4741f69dd9ae08f1d34b89188.pdf | Official section names, schedule windows, and exact answer times by level |
| **Official-Format Breakdown** | https://jlptestonline.com/en/guide/test-format/ | Exact question sub-types per level (e.g., *Word Formation* = N2 only; *Kanji Writing* = N5–N2 only, omitted in N1) |
| **Official Passing Score Rules** | https://jlptestonline.com/en/guide/passing-score/ | Scaled 0–180 IRT scoring, overall pass marks, and mandatory sectional minimums |
| **Japan Foundation *Irodori* (Free PDFs + Audio)** | https://www.irodori.jpf.go.jp/en/ | Built on *JF Can-do for Life in Japan*; best verifiable baseline for natural daily-life N5–N4 conversations |
| **Japan Foundation *Marugoto* e-Learning** | https://marugoto.jpf.go.jp/en/e-learning/ | Official JF Standard A1–A2/B1 topic-based vocabulary and culture modules |
| **JF Japanese e-Learning *Minato*** | https://minato-jf.jp/ | Japan Foundation portal linking self-study courses, *Erin's Challenge*, *Hirogaru*, and *Marugoto* |

### Official Exam Timing & Scoring Summary

| Level | Overall Pass Mark | Sectional Minimums | Section 1 | Section 2 | Section 3 | Total Time |
| :--- | :---: | :--- | :--- | :--- | :--- | :---: |
| **N5** | `80 / 180` | Lang+Read `38/120` · Listen `19/60` | Vocab (`20 min`) | Grammar+Reading (`40 min`) | Listening (`30 min`) | \~90 min |
| **N4** | `90 / 180` | Lang+Read `38/120` · Listen `19/60` | Vocab (`25 min`) | Grammar+Reading (`55 min`) | Listening (`35 min`) | \~115 min |
| **N3** | `95 / 180` | Lang `19/60` · Read `19/60` · Listen `19/60` | Vocab (`30 min`) | Grammar+Reading (`70 min`) | Listening (`40 min`) | \~140 min |
| **N2** | `90 / 180` | Lang `19/60` · Read `19/60` · Listen `19/60` | Vocab+Grammar+Reading (`105 min`) | Listening (`50 min`) | *(2-section paper)* | \~155 min |
| **N1** | `100 / 180` | Lang `19/60` · Read `19/60` · Listen `19/60` | Vocab+Grammar+Reading (`110 min`) | Listening (`55 min`) | *(2-section paper)* | \~165 min |

---

## 2. Open Machine-Readable Datasets (For Generating Node JSONs)

Use these directly in Python scripts to populate `core_vocabulary`, `unlocked_kanji_variants`, radicals, stroke counts, readings, and example sentences without manual typing:

| Dataset | URL | Format | Best Use in Platypus | License |
| :--- | :--- | :---: | :--- | :--- |
| **JMdict Project (EDRDG)** | https://www.edrdg.org/jmdict/j_jmdict.html | XML | Canonical Japanese–English dictionary, part of speech, kana-only tags, daily updates | EDRDG License |
| **`jmdict-simplified`** | https://github.com/scriptin/jmdict-simplified | **JSON** | Clean self-contained JSON builds of JMdict, JMnedict, KANJIDIC2, and KRADFILE/RADKFILE (far easier than raw XML) | EDRDG / CC BY-SA 4.0 / MIT (npm) |
| **KanjiVG** | https://kanjivg.tagaini.net/ | **SVG** | Japanese schoolbook stroke order paths & radical trees (`109×109` px) for Kanji Studio | CC BY-SA 3.0 (Ulrich Apel) |
| **KanjiVG SVG Format Spec** | https://kanjivg.tagaini.net/svg-format.html | Docs | `kvg:element`, `kvg:original`, `kvg:radical`, `kvg:StrokePaths` XML spec | Docs |
| **KanjiVG Files Overview** | https://kanjivg.tagaini.net/files.html | Docs | Naming convention (5-digit lowercase hex Unicode `.svg`) and bulk XML downloads | Docs |
| **`open-anki-jlpt-decks`** | https://github.com/jamsinclair/open-anki-jlpt-decks | **CSV** | Editable, open-source N5–N1 vocabulary CSV lists derived from classic `tanos.co.uk` data | MIT License |
| **Jisho.org Search Docs** | https://jisho.org/docs | Web/API | Tag reference (`#jlpt-n5`..`#jlpt-n1`, `#joyo`, `#jinmei`) backed by JMdict & KANJIDIC2 | Web |
| **AnkiWeb JLPT N5–N1 Vocab Deck** | https://ankiweb.net/shared/info/1550984460 | APKG | Cross-check curated JLPT vocab paired with Tatoeba CC-BY example sentences & usually-kana flags | JMdict + Tatoeba (CC-BY) |

---

## 3. Verifiable Grammar Reference Lists (N5–N1)

Use these to audit completeness so zero standard JLPT grammar patterns are skipped when drafting nodes:

| Level | Reference URL | Planning Notes |
| :--- | :--- | :--- |
| **N5 Grammar** | https://jlptsensei.com/jlpt-n5-grammar-list/ | \~80–84 enumerated patterns with structure, conjugations, and example sentences |
| **N4 Grammar** | https://jlptsensei.com/jlpt-n4-grammar-list/ | Enumerated elementary patterns (potential, volitional, conditionals, passive/causative, keigo basics) |
| **N3 Grammar** | https://jlptsensei.com/jlpt-n3-grammar-list/ | Enumerated intermediate patterns (time/aspect nuances, discourse markers, spoken contractions) |
| **N2 / N1 Grammar** | https://jlptsensei.com/ *(select N2/N1 Grammar List)* | Full pre-advanced & advanced inventories including formal written and literary expressions |
| **N5 Study Guide** | https://jlptsensei.com/how-to-pass-jlpt-n5-study-guide/ | Consolidated PDF/category breakdown (nouns, verbs, adjectives, adverbs, particles, katakana) |

---

## 4. Consensus Content Volume Estimates (N5–N1)

*Reference benchmarks compiled from multiple JLPT prep guides (non-official estimates):*

| Level | Cumulative Kanji | Net New Kanji | Cumulative Vocab | Net New Vocab | Primary Study Guide Sources |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **N5** | \~100–110 | \~100–110 | \~800 | \~800 | [PrepMyJapanese](https://www.prepmyjapanese.com/blogs/how-many-kanji-for-each-jlpt-level) · [Nihongo Pass](https://nihongopass.com/blog/jlpt-vocab-count) |
| **N4** | \~300 | \~190–200 | \~1,500 | \~700 | [PrepMyJapanese](https://www.prepmyjapanese.com/blogs/how-many-kanji-for-each-jlpt-level) · [Nihongo Pass](https://nihongopass.com/blog/jlpt-vocab-count) |
| **N3** | \~650 | \~350 | \~3,700–3,750 | \~2,200–2,250 | [PrepMyJapanese](https://www.prepmyjapanese.com/blogs/how-many-kanji-for-each-jlpt-level) · [Nihongo Pass](https://nihongopass.com/blog/jlpt-vocab-count) |
| **N2** | \~1,000 | \~350 | \~6,000 | \~2,250 | [PrepMyJapanese](https://www.prepmyjapanese.com/blogs/how-many-kanji-for-each-jlpt-level) · [Nihongo Pass](https://nihongopass.com/blog/jlpt-vocab-count) |
| **N1** | \~2,000 | \~1,000 | \~10,000 | \~4,000 | [PrepMyJapanese](https://www.prepmyjapanese.com/blogs/how-many-kanji-for-each-jlpt-level) · [Nihongo Pass](https://nihongopass.com/blog/jlpt-vocab-count) |

---

## 5. Gold-Standard Print Textbooks & Workbooks (For Ordering & Difficulty Verification)

Cross-check your node ordering, reading passage lengths, and distractor difficulty against these standard curricula:

* **N5:** *Minna no Nihongo Shokyū I*, *Genki I*, *JLPT Official Practice Workbook Vol. 1 & 2*
* **N4:** *Minna no Nihongo Shokyū II*, *Genki II*, *Shin Kanzen Master N4 (Bunpō & Dokkai)*, *JLPT Official Practice Workbook Vol. 1 & 2*
* **N3:** *Tobira*, *Quartet I*, *Shin Kanzen Master N3*, *Nihongo Sō Matome N3*
* **N2:** *Shin Kanzen Master N2*, *Nihongo Sō Matome N2*, *Try! N2*, *Quartet II*
* **N1:** *Shin Kanzen Master N1*, *Nihongo Sō Matome N1*, *Try! N1*

---

## 6. Open-Source Attribution & Licensing Checklist (For App Release)

Include an in-app **Open-Source & Data Credits** screen covering any dataset you ingest:

* **JMdict / JMnedict / KRADFILE / RADKFILE** — Electronic Dictionary Research and Development Group (EDRDG); preserve EDRDG copyright notice and license terms.
* **KANJIDIC2** — Electronic Dictionary Research and Development Group (EDRDG); **CC BY-SA 4.0** (attribution + share-alike on the dictionary data).
* **KanjiVG** — © Ulrich Apel; attribute KanjiVG and preserve its CC BY-SA license on distributed SVG data.
* **`open-anki-jlpt-decks`** — MIT License (originally derived from `tanos.co.uk` / Jonathan Waller).
* **Tatoeba sentences** (if used) — **CC-BY** license (attribution required).

---

## 7. Quick Pipeline Recipe (Building Your Own Node Plans)

1. **Pull vocab CSVs** from `open-anki-jlpt-decks` (`N5`–`N1`) and enrich POS, usually-kana flags, and primary English glosses from `jmdict-simplified` JSON.
2. **Pull kanji metadata** (stroke count, radical, on/kun readings, grade, Jōyō status) from `kanjidic2` JSON (`jmdict-simplified`) + stroke SVGs from `KanjiVG`.
3. **Group grammar patterns** per level using the JLPT Sensei enumerated list cross-checked against *Minna no Nihongo* / *Shin Kanzen Master* ordering.
4. **Enforce cumulative gating:** Every new node introduces 4–6 vocab items + only the kanji variants used in those words; every 5th node is a **0-new-word Milestone Lab** synthesizing the prior 4 nodes.
5. **Mirror official exams** at the end of each level using the exact section timings, question sub-types, and IRT pass/sectional cutoff rules in Section 1 above.