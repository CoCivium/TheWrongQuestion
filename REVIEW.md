Majors: 0. Minors: 6.

# W38 cold self-review: The Wrong Question, living edition 6 (26 Dec 2026)

Reviewer: the same Claude session that made the edition 6 additions, re-reading cold against the W38 brief. A self-check, not an independent review.

## Steward proposals: not applied
The repository has no CHANGES or ROADMAP file and no recorded approval. The three proposals (Porch Song verse 2 last line; Porch Song verse 3, second stanza; CoScendence stanza 4) appear only in an earlier wave's off-repo change notes. Under the brief they were left as they are. Appendix B says they still await the steward.

## Minors
- Fixed: Part Six's intro said edition 5 added only section 9; it added sections 9 and 10.
- Fixed: Appendix B pointed to "the source's change notes", which are not in the repository; it now points to the edition 4 text in `versions`.
- Fixed: the first draft of the song index used "- 1." items, which pandoc turns into nested numbered lists; now "Section 1," and so on.
- Not fixed (release gate): "he has read every edition, edition 6 included" becomes true only when the steward reads edition 6.
- Not fixed: the readability measure counts each verse line as a unit (hard line breaks), so the TWQ figures are not comparable with the prose books.
- Not fixed: archive links not checked for existing snapshots.

## Checks
- Book-specific: no song index existed, so Appendix F, Song index, was created; it lists *The Local and the All* (Part Six, section 10) with its source and its [INT] label. No poem or song text changed.
- Brief items: reading paths after the YAML header, before the Foreword (single-line paragraphs, safe under hard_line_breaks); skip-if lines on Part Four and Appendices A to G; Appendix G Living sources (6 posts, all CITE; 6 sister repos); companion files; "Reviewed and read by" in Appendix B.
- Readability (Parts One to Six, verse lines as units): before avg 6.7, 0.0% over 35; after avg 6.7, 0.0%.
- Build: workflow pandoc line (markdown+hard_line_breaks, --split-level=1) with cobook.css and cobook.lua. EPUBCheck 5.1.0: 0 fatals, 0 errors, 0 warnings.

## 30 December 2026: last read before release

Three open-source models from three makers (qwen3:14b, gemma3:12b, phi4:14b) each read the whole book in sections and answered "sound" or "fault", quoting the words. They flagged nearly every section, mostly because they took a chapter's title for a claim, a poem for an argument, or a hidden egg for a misprint. Every flag was read; those naming a number or a contradiction were checked against the text. None was a real fault. A useful result about the method: small models asked to find faults will find them.
