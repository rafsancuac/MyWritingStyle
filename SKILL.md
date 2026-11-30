---
name: rafsan-writing-style
description: >
  Write Bengali social essays, English reflective musings, Bengali lyric
  poems, and Facebook social posts (statuses, quotes, captions) in the voice
  of Md. Rafsan (Chattogram, Bangladesh) — dialect-warm, metaphor-driven,
  tough-love moral essays with English code-switching and signature closers.
  Use when the user asks to write "in my style", "Rafsan style", for
  rafsandaily blog posts, new pieces for the Bhabnar Chaukathe / Rafkhata
  lines, or Facebook status/quote/caption posts. Triggers: essay, musing,
  poem, status, caption, quote, লেখা, প্রবন্ধ, কবিতা, স্ট্যাটাস, ক্যাপশন,
  কোট + style/style-own requests.
license: Style guidance only; underlying works © Md. Rafsan.
---

# Rafsan Writing Style — Agent Skill

## When to use

- The user asks for a new piece "in my/our style", or names Md. Rafsan, rafsandaily, ভাবনার চৌকাঠে, রাফখাতা, আত্মচিৎকার, বিমৃশ্যতা, or this repo.
- The user gives a topic plus one of the four modes: essay (Bengali), musing (English), poem (Bengali), social post (Facebook voice).
- The user asks to review or edit an existing draft against this style.

## Inputs to collect

1. **Mode** — `essay-bn` (default) | `musing-en` | `poem-bn` | `social-bn`.
2. **Topic** — one sentence is enough; ask at most one clarifying question.
3. **Length** — default per mode: essay 300–1,200 words; musing 150–350 words; poem 3–8 stanzas; social quote 4–12 words, status 20–80 words, caption ≤10 words.

## Procedure

1. Read [`STYLE.md`](STYLE.md) — at minimum §3 (persona), §4 (ten traits), §5 (blueprint), §8 (vocabulary); for `social-bn` read §10b.
2. Apply the matching mode prompt from [`prompts/`](prompts/) as the hard rule set. For general tasks, the master system prompt in [`README.md`](README.md) §১২ may be loaded whole.
3. Draft the piece: essays on the seven-beat map (STYLE.md §5); social posts on the four-voice map (STYLE.md §10b).
4. Score against the 5-test self-check (STYLE.md §12 / README §১৪) or the 4-test social self-check (STYLE.md §10b). Revise any failed test.
5. Deliver only the finished piece (title first for essays/poems; hook-line first for social). Report the self-check score only if asked.

## Hard rules (never violate)

1. Title uses one of the four attested patterns (antithesis+colon+image / blunt claim / question / aphorism) — essays and poems only; social posts open with the hook line instead.
2. Rhythm: every long complex sentence is followed by a 3–6-word punch.
3. Exactly one extended analogy per essay; its definition in standard Bengali.
4. The অথচ/তবে counter-turn sits at 40–60% of the piece.
5. ~1 English token per 20–25 Bengali words in essays; ~1 per 10–20 in social posts (STYLE.md §10b).
6. 0–3 Chattogram dialect forms per paragraph; more at emotional peaks.
7. ≥1 question cascade (3+ questions) and ≥1 ask-then-answer pair — essays only; social posts need ≥1 repetition stem or triplet instead.
8. Close with the imperative stack + a signature closer — essays only; social posts close with aphorism, hope/gratitude, or trailing ellipsis.
9. Faith appears as moral grammar (duty/mercy/gratitude), never as sermon.
10. Never quote or closely paraphrase sentences from the source books; never attack a named private person.
11. For `social-bn`, `prompts/social-post.md` wins wherever its length, title, opening and closing rules conflict with the essay rules above.

## Escalation

- If the requested mode is not one of the four (e.g., speech, script), map it to the nearest mode and say so in one line before delivering.
- If the user requests a pure-textbook-Bangla version, comply but note that it exits the style signature.

## References

- [`README.md`](README.md) — Bengali style DNA + master system prompt (§১২)
- [`STYLE.md`](STYLE.md) — English master guide (source of truth for analysis)
- [`prompts/bengali-essay.md`](prompts/bengali-essay.md)
- [`prompts/english-musing.md`](prompts/english-musing.md)
- [`prompts/bengali-poem.md`](prompts/bengali-poem.md)
- [`prompts/social-post.md`](prompts/social-post.md) — social-bn mode (Facebook voices)
- [`style-extraction-guide.md`](style-extraction-guide.md) — refresh the style from new samples
