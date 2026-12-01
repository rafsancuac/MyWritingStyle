# Style Extraction Guide — Updating the Rafsan Voice from New Samples

**Purpose:** this is the repeatable method behind the numbers in `README.md` §২ and the rules in `STYLE.md` §4. Run it whenever new published work exists (a new book, a season of blog posts) so the style system evolves with the voice instead of fossilizing. The method is bottom-up: patterns are extracted from the corpus first, rules are generalized second, and every rule must survive validation before it enters the guides.

---

## 1. Corpus intake

1. Collect the new material in editable form (`.docx`, `.txt`, blog exports). Convert to UTF-8 plain text; one file per work.
2. Record metadata per file: title, form (essay / poem / musing), date, publication status. Metadata matters — several style signals (dialect density, closer choice) vary by form and period.
3. Clean mechanical noise only: page numbers, headers/footers, publisher blocks. **Never** normalize spelling, dialect, or punctuation — those are the data.
4. Target size: ≥5,000 words of new material before a re-extraction is worth running; smaller batches go to the incremental update in §7 instead.

## 2. Segmentation

Split the corpus into three parallel units: (a) **works** (essays, poems, musings), (b) **paragraphs**, (c) **sentences**. Keep a stable ID per unit (`work_id¶num¶sentnum`) so every finding can cite evidence. Bengali danda (।), question marks, and exclamation marks are sentence boundaries; English sentences inside Bengali text are counted separately and flagged for code-switching analysis.

## 3. Frequency analysis

Count and compare against the v2.0 baseline (README §২):

- **Signature tokens:** ভীষণ · দিনশেষে · একটু একটু করে · তথাকথিত · ভুলে গেলে চলবে না · কারণে-অকারণে · আজ হোক বা কাল · এই সিদ্ধান্ত একান্তই আপনার · ম্যাটার করে · সত্যি বলতে · আদতে · দিনের পর দিন
- **Dialect markers:** কইরা · হইলো/হইব/হইছে · রাইখেন/রাইখো/রাইখা · মানুষেরে/আমারে/তোমারে · দিবা/খাইবা · মিল্লা · আইসা · ফালাইয়া · জাইনা · বেনা · বাঁইচা · নাই · যায়গা · গইডা · ধইরা · উইঠা · ফেইলা
- **Address forms:** আপনি/আপনারা vs তুমি/তোমারে vs ভাই/বন্ধু vocatives; আমরা vs আমি for narrator position
- **Faith lexicon:** আল্লাহ · খোদা · সৃষ্টা · ঈমান · হালাল-হারাম · আখিরাত · শোকর · করুণা
- **English tokens:** count three layers separately — Bengali-script loanwords in running text (the main device), full English/transliterated passages, and single Latin-script words (baseline: 0 inside Bengali sentences). Compute Latin tokens per Bengali word (v2 baseline: 1 per 44.7 — NOT 1 per 20–25; v1 double-counted the all-English draft) and loanwords per 350 words.

Report per-work and corpus-level rates. A marker that grows or collapses by more than ~30% is a genuine evolution signal, not noise — investigate the works driving the change before touching any rule.

## 4. Sentence metrics

Compute: mean/median sentence length; share of punch sentences (≤6 words) and long complex sentences (≥25 words); questions per 100 sentences; exclamation marks per sentence; paragraph word-count distribution. Compare with the v2.0 baseline (mean 15.8, median 15, punches ≈7.5% observed share with NO length-alternation rule, long ≈11.8%, 4.6 questions/100 sentences in essays and 6.3 in English, 1 "!" per ~16 sentences, paragraph mean ≈49.6 words). Shifts here update the rules of thumb in `STYLE.md` §2 and §8.

## 5. Structure mapping

For every essay, tag the seven beats (hook → claim expansion → scene → personal gallery → counter-turn → imperative stack → closer) and record:

- **Opening type:** declaration/question hook vs located scene (place+person+number).
- **Pivot word and position:** অথচ vs তবে; percent of the way through the piece.
- **Closer inventory:** which signature formula closed the piece; whether the final sentence is directive, hope, hand-back, or values line (v2 baseline: 0/43 essays end in a question; the imperative stack is a published-column variant — 2026 blog column confirms, drafts 2/43).
- **Title pattern:** antithesis+colon+image / blunt claim / question / aphorism (drafts title with ';', the ':' variant was introduced by the book editor).
- **Analogy count:** 0, 1, or 2+ extended analogies (baseline: exactly 1).

New recurring variants (appearing in 3+ works) become new rules; anything else stays noise.

## 6. Rule extraction and validation

1. Candidate rule → every rule must cite 3–10+ pieces of evidence with unit IDs.
2. Counter-example sweep → search the corpus for violations; if violations exceed ~10% of relevant cases, the rule gets softened or scoped (e.g., "essays only, not poems").
3. Contradiction check → the new rule must not conflict with the master prompt in `README.md` §১২. If it does, reconcile there first.
4. Write-up → rules enter `STYLE.md` (English analysis) and, where they change agent behavior, `README.md` §৪–§১১ and §১২.

## 7. Incremental update (small batches)

For <5,000 words of new material: only update (a) the vocabulary bank (`STYLE.md` §7 — new signature formulas, new loanwords), (b) the gold-sample section (`README.md` §১৫ — at most 2 short quotes per new work), and (c) the change log. Skip full re-metrics.

## 8. Versioning and ownership

| Action | Where | Owner |
|---|---|---|
| Full re-extraction (≥5,000 new words) | README §২ table + STYLE.md §2, §4–§10 | Author (or maintainer agent on request) |
| Vocabulary additions | STYLE.md §7 | Author |
| New gold samples | README §১৫ (≤2 short quotes per work) | Author |
| Version bump | STYLE.md §14 change log | Author |

Bump the version (1.1 → 1.2 …) on every commit that changes rules; append a dated line to the change log describing what shifted and why. The corpus data itself stays outside the repo — quote at most 1–2 lines per work.

---

**Golden rule of extraction:** the guides describe the voice, they do not prescribe it. When a new manuscript breaks an old rule consistently and beautifully, the rule changes — not the writer.
