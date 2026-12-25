# MOVES: TheWrongQuestion, restructure R1

Files changed: `manuscript/BOOK.md` only. The metadata lives in its YAML header; `tools/build.py` is unchanged.

## Metadata author changes (make the same change in Draft2Digital)
- `manuscript/BOOK.md` YAML author: was `rick Ballard, with Meta AI and other willing minds`; now `rick Ballard, CoSteward the least, CoCivium, with Meta AI, Claude and other willing minds`.

## Structure
- `# Before you read` → `# Foreword` (283 words). It adds an italic edition and credit line (edition-note sentence, open credit, fronts link), pointers to the appendices, and the licence. The original text is unchanged except for a stray double comma ("*America, Wake and Sing*,,").
- Part Six heading levels are now consistent. Collection 1 was `##` and collections 2–8 were `###`; all are now `##`. Verses and choruses went from `####` to `###`.
- The 24 `*Readers:*` panel notes in Part Six moved, verbatim, to **Appendix A. Reader-panel notes on Seeds to Sing**, keyed by verse ID (CN-1, CC-2…). The Part Six intro points there.
- How this book was made → **Appendix B**.
- Verse: every line stays on its own line, and no line is indented (pandoc hard_line_breaks). The ⊂ lines inside poems are part of the verse margins and were left in place.

## Continuity
- Eight `*Source:*` lines in Part Six were local file paths (/home/claude/…, /mnt/user-data/…). They now name the source book or CoCivium working note.
- "Shakespeare meets Rick Ballard" → lowercase "rick".

## Attribution
- Makers and Contact use "rick Ballard, CoSteward the least, CoCivium", and the fronts link was added. The **Thanks, and an open credit.** paragraph was added. Edition: "Read and edited by its human author and steward".
- Bylines on individual poems ("rick Ballard with Meta AI") were left short. Lengthening each one seemed to hurt the verse, so the steward may want to confirm this.

## Verification
Words 9874 → 10183 (+3.13%; the mandated credits make up most of the growth). No headings, verse lines, quote lines or ⊂ lines lost. No indented lines. References resolve and no file paths remain. The test build works with markdown+hard_line_breaks. nav: Foreword | Parts One–Six | Appendices A–B.
