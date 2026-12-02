# AUDIT.md — Style profile audit (v1 → v2)

Every quantitative claim in the v1 README was re-measured against the uploaded writing samples.
All numbers come from [`tools/measure_style.py`](tools/measure_style.py); raw output is in [`data/metrics.json`](data/metrics.json).

## 1. Corpus actually available

| Source | Content | Size |
|---|---|---|
| `নির্বাচিত কথামালা ড্রাফট ১.docx` | 43 essays, raw, unedited | 16,185 Bengali words |
| `ভাবনার চৌকাঠে.pdf` | published book, 93 pages | ≈16,500 words by OCR — **83.3% of its 5-word sequences also occur in the essay draft; 85.0% of the draft occurs in the book** |
| `Book_Draft_2_Poem_.docx` (*Rafkhata*) | 21 poems, 485 lines | 2,751 words |
| `Book_Draft_3.docx` | 11 English reflections | 1,438 words |
| `Author_Analysis…v2.md`, extraction guide | analysis / method, not writing | excluded |

**Unique corpus ≈ 21,000 words** (v1 stated ~39,000). The book is the same essays after light copy-editing
(plus a preface and one extra essay, ≈590 words), so counting both files counted each essay twice.
Evidence of the double count: v1's rare-phrase tallies are exactly 2× the essay counts —
তথাকথিত 10 (=2×5), ভুলে গেলে চলবে না 8 (=2×4), কারণে-অকারণে 8 (=2×4), আজ হোক বা কাল 6 (=2×3);
ভীষণ 31 (=2×13 + 5 in poems); একটু একটু করে 29 (=2×13 + 3); "!" 156 ≈ 2×64 + 26 + 1.

Copy-editing changed little: dialect forms, signature phrases and punctuation rates are within a few percent
between draft and book. The book **did** change titles (draft `;` → book ` : `), and fixed some spellings.

## 2. Method

1. Source files read as-is; the PDF's text layer is garbled (legacy font: "চিন্তা" → "ক্ষিন্তা"), so all 93 pages were **OCR'd with Tesseract (Bengali)**. OCR text is used only for overlap and
   draft-vs-book comparison, never for spelling or English-token counts (OCR adds Latin noise: 791 vs 362 tokens).
2. **Unicode NFC normalisation** of text *and* patterns. Without it, searches silently miss words
   (`ছেড়ে`, `হয়তো` returned 0 before normalisation).
3. Essays split into 43 pieces by title; every rule checked for **dispersion** (how many pieces show it), not just totals.
4. Poems read from the .docx structure (Heading 2 = title; empty paragraph = stanza break).
5. Every quoted example in v1 searched verbatim (whitespace/punctuation-insensitive).

## 3. Claim-by-claim results

✔ confirmed · ≈ roughly right, number revised · ✖ not supported · ? source not in uploads

| v1 claim | Measured | Verdict |
|---|---|---|
| Avg sentence 17 words | essays 15.8 (median 15, SD 7.2); poems 17.3; English 15.1 | ≈ |
| ≤6-word sentences ~5% / ≥25 words ~14% | 7.5% / 11.8% | ≈ |
| 5.4 questions per 100 sentences | 4.6 (essays), 6.3 (English) | ≈ |
| Avg paragraph ~48 words | 49.6 | ✔ |
| 156 exclamation marks, 1 per ~14 sentences | essays: 64 → 1 per 16 sentences (156 is double-counted) | ≈ |
| **English: 1 Latin token per 20–25 Bengali words; test "20–25 per 500 words"** | essays: 362 tokens = **1 per 44.7 words (11 per 500)**, all inside 15 multi-word passages in **4 of 43 essays**; single Latin words in running Bengali = **0**. v1's figure came from adding the all-English Book Draft 3 (1,438 words) to a Bengali denominator: 362 + 1,438 + 40 = 1,840 ≈ v1's 1,833 | ✖ |
| Dialect "0–3 forms per paragraph" | 164 forms, 0.5 per paragraph; present in 19/43 essays; **3 essays hold 54%** | ✖ (clustered, not spread) |
| Rule: long sentence → short punch sentence | P(≤6 words) after a ≥20-word sentence = 7.7% vs 7.2% baseline (n=260) | ✖ |
| Rule: endings may be a challenge-question | final sentence is a question in **0/43**; 35 end "।", 8 end "!" | ✖ |
| Rule: closing imperative stack | ≥2 formal imperatives in last 6 sentences: 2/43 | ✖ |
| Rule: hedges (হয়তো, বোধহয়, মনে হয়) give human uncertainty | 15 hedges in 16,185 words (≈1 per 1,000); বোধহয় = 0 | ✖ (rare) |
| Rule: every essay has a personal anecdote with place/date | place/time anecdote markers in 8/43 | ✖ → optional |
| Signature phrases (7 listed) | all exist; true counts are half of v1's; আজ হোক বা কাল is in **1** essay, পাত্রভেদে 1, অবাক কাণ্ড 1 | ≈ / weak |
| First-person narrator | আমরা 202 > আমি 86; আপনি 234, তুমি 62 | ≈ (collective "we" dominates) |
| Switch আপনি→তুমি at emotional peaks | 22 essays আপনি-only, 5 তুমি-only, **4 mixed**, 12 neither → register is chosen per essay | ≈ |
| Poems: stanzas 4–7 lines, 3–8 stanzas | 89% of stanzas 4–7 lines (60% exactly 4); 4–8 stanzas per poem | ✔ |
| Poems: ~52 আমার/আমাকে in 521 lines | 56 আমি-family in 485 lines | ✔ |
| Poems: parallel repetition is a key device | adjacent lines sharing first word: 6 | ✖ (weak) |
| Poems: end on outburst "আমাকে বাঁচতেই হবে!" | 10/21 end on "!"; phrase absent (title poem is "তোমাকে বাঁচতেই হবে") | ≈ |
| Poems: rhyme | **not addressed in v1**: 0 of 67 quatrains have AABB/ABAB → unrhymed free verse | new |
| English prose: numbered "(1),(2)…" | numbering is "1." … "11." | ✖ |
| English prose: non-native grammar, question openers, hope closers | all verified verbatim | ✔ |
| Title form "antithesis : image" | drafts: 0 colons, 4 semicolon two-clause titles, 5 questions; colons were introduced by the book's editor | ≈ |
| Gold quote "আমাকে ছেড়ে গেছে, ছেড়ে গেছে সবাই" | real line: "আমায় ছেড়ে গেছে রঙিলা আকাশ…" | ✖ |
| Gold quotes: "মানুষ আসলে বাঁশ…", "রুমির কাতার", "এত আমর্গ কেন ভাই", "কইমা যাইতা…", "নরমিয়ে" | not found in any upload | ? |
| Gold quote "নাটাইহীন ঘুড়িও কিন্তু স্বাধীন…" | in the book only, not the draft (note: spelled **স্বধীন** in the current main-branch README/STYLE.md — a typo for স্বাধীন) | ≈ |

## 4. Things v1 missed (added in v2)

- **Pronoun division of labour:** "আমরা" diagnoses, "আপনি" instructs, "আমি" tells anecdotes.
- **Connectors:** "আর" 162 vs "এবং" 21; "অথচ" 25 across 17 essays; "আসলে" 31 across 16.
- **New signature phrases:** সত্যি বলতে (6 essays), ম্যাটার করে, আদতে, দিনের পর দিন.
- **Loanwords in Bengali script** (46; ম্যাটার, ফ্লেক্সিবিলিটি, রেস্পন্সিবিলিটি…) are the main English-mixing device.
- **Closing types:** hand-back ("এখন দেখেন, আপনি যা ভালো মনে করেন"), values line ("…ম্যাটার করে"), English/transliterated line.
- **Orthography:** Bengali digits only, no emoji; draft spelling slips (কিভাবে, ঘন্টা, প্রতিযোগীতা) — not style, not to be imitated.
- **Poems:** no end-rhyme; তুমি 52 vs আপনি 7; hyphenated pairs 26.

## 5. Downstream files that still carry v1 numbers (not edited — another agent is working there)

> ✅ **Reconciled 2026-11-30:** every item below has been fixed in the v1.3 pass — `STYLE.md` v1.3, `SKILL.md`, `prompts/bengali-essay.md`, `prompts/english-musing.md`, `prompts/bengali-poem.md`, `style-extraction-guide.md`. The list is kept for history. The Facebook social branch (§10b) keeps its own measured figures (not re-derived from this corpus), and the 2026 drift set was measured into `data/metrics.json` → `blog_2026` (0 Latin tokens, Bengali digits only, clustered-no-dialect analytical body, imperative stack in the column close — confirming the v2 scoping).

Keyword scan of the main branch (commit `65e6646`):

| File | Stale / conflicting items found |
|---|---|
| `STYLE.md` | English-density figures (5 hits), long→short punch rule (5), question-ending (1), hedging rule (8), "0–3 dialect per paragraph" (2), "(1)/(2)" numbering (1), "39,000" (3), mandatory anecdote (2), **স্বধীন** typo (2) |
| `prompts/bengali-essay.md` | English density (4), punch (1), question ending (1), hedging (4), dialect 0–3 (1), anecdote (2) |
| `SKILL.md` | English density (2), punch (1), question ending (1), dialect 0–3 (2) |
| `style-extraction-guide.md` | English density (1), punch (2), question ending (1) |
| `prompts/english-musing.md` | hedging (1), dialect 0–3 (1), "(1)" numbering (1) |
| `prompts/bengali-poem.md` | mentions rhyme (1) — check against "unrhymed free verse" |

Branch `style/social-voice-v1.2` (commit `566af84`, "integrate Facebook social-corpus as social-bn mode") was **not audited**:
no Facebook data was available to this audit, so its figures cannot be verified here.

## 6. Limitations

- ~21k unique words, one genre (essays) and one year (2025): **no time-drift test** and no informal-writing sample.
- Essays are an unedited draft; spelling noise is present. Poems are a published edition.
- Sentence splitting uses "।", "?", "!" and blank lines; Bengali abbreviations and quotes can shift counts by a few percent.
- Pronoun, dialect and hedge lexicons are hand-written; a missed variant undercounts.
- "[E]" items in the README (triplets, ask-answer, metaphors, hyperbole) are confirmed to **exist** but their frequency is unmeasured.
- The README's blind-tone test (#9) has **not** been run.

## 7. Next steps

1. ~~Reconcile §5 files with README v2 (one pass, one author, to avoid conflicts).~~ → **done 2026-11-30 (v1.3 reconciliation).**
2. ~~Add 2026 writing (Facebook posts via "Download your information", blog) to test **drift** and the social-post mode; re-run `tools/measure_style.py`.~~ → **first drift test done 2026-11-30:** a full 2026 published blog column measured (`data/metrics.json` → `blog_2026`); deeper Facebook pull still needs the author's "Download your information" export.
3. Measure the [E] items automatically (triplet detection, question→answer adjacency).
4. Run the blind test: generate 3 new essays from the prompt, mix with 3 real unseen ones, have a reader pick.

Reproduce: `python3 tools/measure_style.py ESSAYS.md POEMS.docx ENGLISH.md [BOOK_OCR.txt] > data/metrics.json`
