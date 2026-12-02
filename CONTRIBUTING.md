# Standards for the sheets

Each sheet treats one ingredient of the argument, in its simplest setting, in the style of Onishchik–Vinberg's *Lie Groups and Algebraic Groups*: light prose, and quick problems that carry the argument.

**Form.**
- One sheet is one chapter: about 4–6 pages and 15–25 problems.  Split a longer topic rather than compress it.
- A short *Prerequisites* paragraph says what is assumed: earlier chapters by number, and standard textbooks by chapter.  Nothing is used before it is given.
- A problem is one statement, with at most two or three short parts.  A theorem that several problems prove is stated in the text after them.
- A problem states its conclusion; a computation gives the answer or a check value.  No bare "Determine" or "Compute".
- Prove the natural statement when it is no harder, then specialize it in the next problem.
- An earlier result is recalled by its statement, with `\ref`, not by a name alone.  A formula that is given rather than derived gets a problem deriving it or a sentence saying where it comes from.
- Background results are stated in the text with hypotheses and a reference, not set as problems.
- All hints are in one *Hints* section at the end of the file.  A hint names the starting point or the tool; it does not carry out the argument.
- Hints are a `description` list with `\item[\ref{pr:label}]`.  Put nothing between `\begin{description}` and the first `\item` (a `\setlength` there makes the HTML drop every problem number from the hints).
- There are no solutions.

**Economy and coherence.**
- Each section opens with the question it answers, and its problems build to one stated result whose use the reader can see.
- An object, toy model or normal form is defined in one place.  Other sheets recall it by statement with `\ref`.  Before adding a problem, search the other sheets for it.
- A problem that another problem implies is cut.
- Prose says what a result is for and adds nothing more.  One lead-in sentence introduces a theorem.  No remark afterward restates it, re-derives a case or points ahead.  A capstone states the answer it computes.
- Do not over-cut.  Keep a sentence or a number that sets up a later payoff, such as a size that later cancels or the reason for a method.
- Every number is used and checkable.  None is given at a parameter outside the problem's hypothesis.
- A standard characterization that later problems need is stated in the text where its object is defined.  For example, "L is unimodular if and only if L → Hom(L, O) is bijective, if and only if det G = 1" belongs where unimodular lattices are defined.
- A construction says where it lives.  For example, the Young symmetrizer has integer coefficients, so S_λ(Q^n) is defined.
- No forward references.  A chapter may name the later chapter that proves one of its inputs, but its text must make sense without following the link.
- Text after a problem appears on the next problem's page in the site's "one at a time" mode.  A comment on a problem goes in the problem or in the text before it.

**Notation.**
- Conventions (side of actions, matrix entries, normalizations) are fixed once for the whole workbook in [Notation](https://ultronozm.github.io/grh-workbook/20261127T100000--overview__workbook.html#sec:notation) in the Overview; a sheet that departs from one says so in its Prerequisites.
- No letter has two meanings, and standard letters keep their standard meanings.  Drop subscripts that are constant throughout a sheet, and say so once.
- Introduce notation with "denote" or "write": "We denote by \(\Lambda\) the von Mangoldt function", "write \(u_+\) for \(\max(u,0)\)".  Reserve "let … be" for choices and hypotheses.
- A sheet that uses asymptotic notation says in its Prerequisites what is *fixed*.  \(A \ll B\) means \(\lvert A\rvert \le c\lvert B\rvert\) with \(c\) fixed, and \(x \ggg 1\) means that \(x\) is large in terms of the fixed quantities.  State \(x \ggg 1\) once per setting (a definition, a section, a theorem), not in every problem.  Once these conventions are set, words like "uniformly" are not needed.

**Source formatting.**
- American spelling (fiber, neighbor, labeled).
- In the `.tex` and `.md` sources, end each sentence with two spaces before the next one (as in Emacs's `sentence-end-double-space`).  A single space follows an abbreviation that does not end a sentence, such as "Thm." or "Ch.".

**Sources.**
- Prefer published sources.  The expositions listed in the index's *Sources* section may also be cited.
- `STATUS.md` records what is proved where and lists what changed, newest first.  Each update that changes the site adds an entry.  The index takes its update date from the source commit.
- Every citation is checked to exist, and every numerical claim is checked by computation.
- Alpöge is credited once, on the first page of the index.  In the running text of a sheet and in the body of the index, the proof is "the proof" or "the argument" (not "the rewritten Lean proof", "the rewriting", "Alpöge's proof" or "Alpöge's argument").  Each sheet has one remark "In the Lean formalization" that names the declarations and cites the repository as `[GL]`; only there may the text say "the Lean proof".  A contrast with the Lean code as first released or with an older exposition is kept only with a citation of a public source, and then says "the Lean code as first released".
- The rewritten Lean proof is cited as `[GL]`, with the same `\bibitem` text in every sheet (repository, commit `72fead1`, readable edition `grh/`); a statement read from it goes in a remark "In the Lean formalization" that names the declaration.

**Acceptance.**
A sheet is added only after an independent solver, given just the sheet, its hints, its prerequisites, the earlier sheets and the cited books, has worked every problem.  Problems found false, unclear, missing a step or needing an unstated result are fixed first.  A separate read then checks the points under *Economy and coherence* against the neighboring sheets, and compares the sheet with the written expositions of the same proof listed in the index.

**Numbering.**
The index `20261125T012000--grh-workbook__guide.org` is the only record of the chapter order; the main chapters are numbered 1, 2, 3, … in that order.  The optional Overview precedes Part I and has its own section and problem numbers.  Never type a chapter, section, problem or theorem number.  Give every numbered statement (problem, theorem, definition, …) a `\label`, so that the web page shows the number LaTeX gives it.
- To insert a chapter, add one line for it to the index at its place, e.g. `- [[file:ID--slug__workbook.html][Title]] \\`, and rebuild with `./preview-site.sh`.  The label's number is filled in, and later chapters are renumbered, by `tex-site chapters update` (which `./preview-site.sh` runs), which also writes `chapters.tex`.  Commit both; CI warns if they are out of date.  Side-series entries keep the names in their labels (`S3. Title`).
- A sheet takes its number from the table: after `\newcounter{chap}`, write `\input{chapters}\chapnumber{ID}`, with `ID` the timestamp at the start of its file name.
- Never rename or delete a `pr:` label in a posted sheet; readers' solutions are keyed to them.  If a problem must go, keep its label on the replacement or note the change in the commit message.
- One `pr:` label per problem.  The solution editor looks up a problem by its first label, so a second label on a merged problem makes readers' saved solutions under it unreachable.  Do not merge posted problems.
- In prose, refer to other sheets by `\ref{xx-chap}`, `\ref{xx-pr:label}` and so on, with `\externaldocument[xx-]{…}` in the preamble; in the index, link to the sheet by title.
- `scripts/check-numbers.py`, run by `./preview-site.sh` and CI, fails on typed numbers outside `\cite[…]` and the bibliography.  A number that refers to another work (e.g. a chapter of Davenport outside a `\cite`) is allowed by a comment on its line: `% check-numbers: ok (Davenport): Ch.~12; Ch.~17`.

Build a sheet with `latexmk -pdf FILE.tex`; cross-sheet references use `xr`, so build earlier sheets first.  `./preview-site.sh` builds the whole site locally.

**Tags.**
Numbers change when chapters or problems are inserted; tags do not.  As in the Stacks project, every chapter, `\section` and labeled `problem`, `theorem`, `proposition`, `lemma` and `definition` of the Overview and the settled parts (for now Parts I–V and the side series S1–S2; the list is `STABLE_PARTS` and `STABLE_SIDE` in `scripts/make-tags.py`; Part VI stays untagged until its chapters stop changing) has a four-character tag such as `2B7K`, recorded in `tags.tsv` as tag, sheet ID and label (empty for the chapter).  The HTML shows it in gray beside the item; `tag/2B7K.html` leads to the item wherever it is, and `tags.html` lists all tags.  The PDF does not show tags.
- After adding an item to a settled part, run `scripts/make-tags.py`, which appends tags for the untagged items, and commit `tags.tsv` with the sheet.  Never edit, reorder or delete a line of `tags.tsv`, and never reuse a tag.
- A tagged label must stay.  If its item must go, or changes beyond recognition, mark its line retired by adding a fourth column: `retired`, or `retired -> 2C3D` if the item `2C3D` replaces it, optionally followed by `; reason`.  A retired label may then be reused for a new item, which gets a new tag.
- When Part VI settles, add it to the stable list and run `scripts/make-tags.py`.
- A tag retired by mistake may be made live again only for a whole sheet listed, with its reason, in `UNRETIRED` in `scripts/make-tags.py`; `--check --since` then accepts it.  This was used once, for the three sheets withdrawn and restored on 26 November 2026 (Stepanov without multiplicity, S1, S2).
- A withdrawn sheet: retire all its tags, add a line for it to `scripts/withdrawn.tsv` (the site keeps a short page at its old URL), and remove it from the index.
- `scripts/make-tags.py --check`, run by `./preview-site.sh` and CI, fails if a tagged label has disappeared without being retired, if a tag or an item is listed twice, or if a committed line was changed or deleted; it warns about untagged items.  A line not yet committed may still be dropped.

## Site infrastructure

The site is built by [tex-site](https://github.com/ultronozm/tex-site), named in `.github/workflows/site.yml`.  Converter fixes, build steps and browser features that another site could use belong in tex-site.  Preview a checkout with `TEX_SITE=PATH-TO-TEX-SITE-CHECKOUT ./preview-site.sh --all`.  The workflow picks up tex-site releases through `@v1`.

The exercises module in `config.json` supplies the progress controls, reading cards, hints, sync client and feedback prompts.  Keep `site.id` and the ordered progress IDs stable.  The hook in `tex2html-local.el` supplies each problem’s tag and any historical file-and-label alias before the module processes it.  The module publishes the feedback context beside each sheet.  The workbook supplies the prompt wording, folds its Lean remarks with `leanremark.js` and maintains the deployed sync Worker in `worker/`.  The root files `progress.js`, `progress-sync.js`, `feedback.js` and `progress.css` (and `workbookReferenceText` in `reference-preview.js`) serve only tabs opened before the switch of 2 December 2026; remove them after the next few deploys.
