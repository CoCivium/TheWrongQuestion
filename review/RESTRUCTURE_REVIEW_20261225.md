# REVIEW_S1: TheWrongQuestion (cold editor, 2026-12-25)

**Majors: 0. Verdict: SHIP.**

## Checks
- (a) Integrity, by script on non-blank lines: every verse, gloss and ⊂ line in the source is still there, in order. The 24 `*Readers:*` notes are in Appendix A, verbatim, keyed by ID. The only text changes are the Foreword's new italic credit line, the pointer and licence lines, the double-comma fix, the rewritten Source lines (local paths replaced by book or note names, and the titles checked against the sibling repos), "Rick"→"rick" in the subtitle of poem 9, and the credit lines in Appendix B. Removed lines were only surplus blank lines between sections. No stanza breaks were lost.
- (b) Part Six heading levels now match the rest of the book. The CN-1, CL-1 and Appendix A/B cross-references all resolve.
- (c) The Foreword is honest: it says Claude assembled the book and co-wrote one song, and that it was checked by AI reviewers. It is 283 words. That is one print page, or about 1.7 screens on a phone.
- (e) Attribution follows the rule: "rick Ballard, CoSteward the least, CoCivium" and github.com/CoCivium. There are no private persons. The email address appears only as the existing contact.png image. Neutrality is unchanged.
- (f) The build passes (repo flags plus cobook.css and cobook.lua). nav: Foreword | Parts One–Six | Appendices A–B. Phone renders of the Foreword, Part One and Part Six show no paragraph indent on verse.

## Minors (not fixed)
1. At 380px, long lines in Part One (e.g. "1. Swift and Slow") wrap into one-word hanging continuations ("norms,", "morning"). The kit CSS does this by design. It does not come from the restructure.
2. The Part Six verses are still blockquotes, so they render with a left rule and a small inset. This was already in the source and is consistent, but the steward may prefer plain stanzas.
3. Appendix B's Thanks paragraph does not repeat Claude, which is already credited under Makers. This is fine.
4. The poem bylines stay short ("rick Ballard with Meta AI"), as MOVES flags for the steward.
