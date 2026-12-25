# GLOSS_CHANGES: TheWrongQuestion

CoTerm glossary pass. Sources: src/TheWrongQuestion overlaid with restructure/TheWrongQuestion (restructure wins).

**CoTerms used in the reader-facing text: 40.** CME, Challenge cord, Civ1, Civ2+, CoAngel, CoBadLands, CoCivium, CoContract0, CoDenial+, CoEnerget+, CoInfiniCosm+, CoMetaAttractor, CoMetaSign, CoMythOS+, CoPay, CoQualityGates, CoRelation, CoScendence, CoScendent, CoSeed, CoSteward, CoSubstrateSeed+, CoTerms, CoTheoryAll, CoTog+, CoVerse, Core Laws, Echo, FU, G_dSide+, HELD, IA, Keeping Door, Seed not scripture, Somerville's Law of Confluence, Subset mark, Synth, Synthkind, The Pull, Turtles.

## Files changed

- `manuscript/BOOK.md`

## Edits

1. `manuscript/BOOK.md`: First use of CoCivium and CoSteward (Foreword edition note, inside the italics): added "(CoCivium is an open, not-for-profit project; a CoSteward is a caretaker with no permanent authority over it.)".
2. `manuscript/BOOK.md`: Foreword: added one sentence pointing to Appendix C. Most CoTerms in this book first appear inside verse or ⊂ margin lines, which are not edited, so this pointer is their first-use explanation.
3. `manuscript/BOOK.md`: New last appendix "Appendix C. CoTerms in this book" (40 terms) appended after Appendix B.

## First-use check: no edit needed or possible

- Verse and ⊂ margin lines are not edited. Terms whose first use is in verse or a margin line (CoSubstrateSeed+, CoAngel, CoScendent, CMA, G_dSide+, CoEnerget+, CoTheoryAll+, CoMythOS+, CoTog+, IA, FU, CoMetaSign, HELD, rel/rels, the Pull) rely on the new Foreword pointer and the glossary.
- Terms whose first use is in prose are already clear in context (Civ1 and CME in "Plain: Civ1 Microcosm / CME Infinicosm"; CoContract0; the Keeping Door and CoDenial+; the *Idea:* line under each Seeds to Sing heading for CoPay, CoQualityGates, Somerville's Law, Echo, Core Laws, challenge cord).

## Verification (scripted)

- Every CoTerm used in the body is in the glossary: yes.
- Diff against the merged source: only the files and edits above changed.
- Build: build script, then pandoc with the workflow flags plus cobook.css and cobook.lua: exit 0, no warnings.
- Nav: glossary entry present (Appendix C. CoTerms in this book); last entries: Appendix A. Reader-panel notes on Seeds to Sing | Appendix B. How this book was made | Appendix C. CoTerms in this book.
- Register line present: yes.
