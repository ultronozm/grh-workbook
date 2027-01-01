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
- All hints are in one *Hints* section at the end of the file.  A hint names the starting point or the tool; it does not carry out the argument.  Hints carry no citations: a cited result needed for a problem is stated in the text before it, and a related reference goes in the text too.
- Hints are a `description` list with `\item[\ref{pr:label}]`.  Put nothing between `\begin{description}` and the first `\item` (a `\setlength` there makes the HTML drop every problem number from the hints).
- There are no solutions.

**Economy and coherence.**
- Each section opens by saying what it is for, and its problems build to one stated result whose use the reader can see.  A question is a good opening when a natural one exists; otherwise state the aim plainly in a sentence or two.  Do not manufacture questions, and keep openings short.
- An object, toy model or normal form is defined in one place.  Other sheets recall it by statement with `\ref`.  Before adding a problem, search the other sheets for it.
- A problem that another problem implies is cut.
- Prose says what a result is for and adds nothing more.  One lead-in sentence introduces a theorem and says where it comes from: the problems that prove it (“Problems … give the following.”) or the source it is quoted from.  No remark afterward restates it, re-derives a case or points ahead.  A capstone states the answer it computes.
- Do not over-cut.  Keep a sentence or a number that sets up a later payoff, such as a size that later cancels or the reason for a method.
- Every number is used and checkable.  None is given at a parameter outside the problem's hypothesis.
- A standard characterization that later problems need is stated in the text where its object is defined.  For example, "L is unimodular if and only if L → Hom(L, O) is bijective, if and only if det G = 1" belongs where unimodular lattices are defined.
- A construction says where it lives.  For example, the Young symmetrizer has integer coefficients, so S_λ(Q^n) is defined.
- No forward references.  A chapter may name the later chapter that proves one of its inputs, but its text must make sense without following the link.
- Mind antecedents.  Every term used with "the" or "its" (the diagram, the target, its columns) must already be defined in the chapter or recalled with a pointer.  When adding a sentence that comments on a definition, put it after the definition, or name and introduce the object first.  Reread each edited sentence as a reader meeting the term for the first time.
- Paraphrase a definition before giving it only when the paraphrase helps: a picture or a familiar special case, not a vaguer restatement.  An opening otherwise says what is defined and what it is for (for example, "two operations that pass to \(\mathbb{F}_q\), compared by their effect on rank, which determines the value"), and contrasts between the new notions come after the definition and an example.  Use judgment.
- Brace arguments.  Write `\hat{\Oc}`, `\mathcal{O}`, `x_{\Oc}` and `x^{\circ}`, never `\hat\Oc`, `\mathcal O` or `x_\Oc`: an unbraced macro argument can break in the HTML.  `scripts/check-braces.py check` enforces this.
- Text after a problem appears on the next problem's page in the site's "one at a time" mode.  A comment on a problem goes in the problem or in the text before it.

**Notation.**
- GRH conventions (side of actions, matrix entries, normalizations) are fixed in [Notation](https://ultronozm.github.io/grh-workbook/20261127T100000--overview__workbook.html#sec:notation) in the Overview; a sheet that departs from one says so in its Prerequisites.
- Write the cardinality of a finite set \(S\) as \(\lvert S\rvert\), the residue ring modulo \(q\) as \(\mathbb{Z}/q\), and its unit group as \((\mathbb{Z}/q)^\times\).
- No letter has two meanings, and standard letters keep their standard meanings.  Avoid letters that are easily confused with each other or with standard symbols (\(l\) beside \(\ell\); \(o\) beside little-\(o\)).  Drop subscripts that are constant throughout a sheet, and say so once.
- Introduce notation with "denote" or "write": "We denote by \(\Lambda\) the von Mangoldt function", "write \(u_+\) for \(\max(u,0)\)".  Reserve "let … be" for choices and hypotheses.
- A sheet that uses asymptotic notation says in its Prerequisites what is *fixed*.  \(A \ll B\) means \(\lvert A\rvert \le c\lvert B\rvert\) with \(c\) fixed, and \(x \ggg 1\) means that \(x\) is large in terms of the fixed quantities.  State \(x \ggg 1\) once per setting (a definition, a section, a theorem), not in every problem.  Once these conventions are set, words like "uniformly" are not needed.  Since *fixed* has this meaning, do not use it in other senses ("when \(s\) is fixed" becomes "when \(s\) is clear from context").

**Source formatting.**
- American spelling (fiber, neighbor, labeled).
- In the `.tex` and `.md` sources, end each sentence with two spaces before the next one (as in Emacs's `sentence-end-double-space`).  A single space follows an abbreviation that does not end a sentence, such as "Thm." or "Ch.".

**Sources.**
- Prefer published sources.  The expositions listed in each goal’s *Sources* section may also be cited.
- `STATUS.md` records what is proved where and lists what changed, newest first.  Each update that changes the site adds an entry.  Each guide takes its update date from the source commit.
- Every citation is checked to exist, and every numerical claim is checked by computation.
- In the GRH guide, credit Alpöge once in the introduction.  In the running text of a sheet and in the body of the index, the proof is "the proof" or "the argument" (not "the rewritten Lean proof", "the rewriting", "Alpöge's proof" or "Alpöge's argument").  Each sheet has one remark "In the Lean formalization" that names the declarations and cites the repository as `[GL]`; only there may the text say "the Lean proof".  A contrast with the Lean code as first released or with an older exposition is kept only with a citation of a public source, and then says "the Lean code as first released".
- For GRH, the rewritten Lean proof is cited as `[GL]`, with the same `\bibitem` text in every sheet (repository, commit `72fead1`, readable edition `grh/`); a statement read from it goes in a remark "In the Lean formalization" that names the declaration.
- Use `\leansrc` for Lean declaration names and `\leanfile` for files in the remark.  Both link to commit `72fead1`, and `scripts/check-lean-links.py` checks them.
- When the text points to the Lean remark, link to a labeled paragraph of it, `(\hyperref[lean:KEY]{Lean details})`, and keep each labeled paragraph short; split a long remark by section with `\phantomsection\label{lean:KEY}`.

**Acceptance.**
A sheet is added only after an independent solver, given just the sheet, its hints, its prerequisites, the earlier sheets and the cited books, has worked every problem.  Problems found false, unclear, missing a step or needing an unstated result are fixed first.  A separate read then checks the points under *Economy and coherence* against the neighboring sheets, and compares the sheet with the written expositions of the same proof listed in the index.

**Site text.**
Each fact has one home.  The landing page `index.org` holds the site-wide text (the source of the presentation, the status of the drafts, feedback) and the site-wide links (Search, Tags, Changes, All sheets, Privacy).  A goal page says what is proved, from what and following which source, then gives one line of links that act on that goal (Map, Seminar plan, PDF, Sources), then the Parts.  A sheet holds mathematics and one link up, "contents", to its goal page; "home" always means the landing page.  Do not repeat site-wide text or links below the landing page.  The privacy statement is `privacy.org`.

**Numbering.**
The catalogue `all.org` includes the dated `*__guide.org` files in order.  Edit the chapter lists there.  The goal pages `grh.org`, `erh.org`, `artin.org`, `abc.org`, `elliptic.org`, `bsd.org`, `rcc.org`, `lgn.org`, `pcv.org`, `rmo.org`, `sec.org` and `atc.org` include the same lists.  Keep the counts in `index.org` current, including the Overview and the ERH side sheets.  Each Part’s `:LABEL_PREFIX:` sets its area.  Use GRH for Parts I–IX and the named side series, ERH for ERH Parts I–VII, TEN for VIII–XI, CMP for XII–XVII and ZH for XVIII–XXII (the Parts after Zhuang's paper, numbered ZH 1–44 across the five Parts).  Use ART for the Artin Parts, ABC for the abc Parts, EC for the Elliptic Parts, BSD for the BSD Parts, RCC for the Parts on codes and curves, LGN for the Langlands Parts, PCV for the Parts on the p-curvature conjecture, RMO for the Parts on reciprocity and motives, SEC for the Parts on the section conjecture and ATC for the Parts on the arithmetic tensor curve.  Leave the named ERH side sheets (`X1`, `X2`, …) unprefixed.  The GRH Overview precedes Part I and has its own numbering.  Never type a chapter, section, problem or theorem number.  Give every numbered statement (problem, theorem, definition, …) a `\label`, so that the web page shows the number LaTeX gives it.
- To insert a chapter, add one line for it to the appropriate dated guide at its place, e.g. `- [[file:ID--slug__workbook.html][Title]] \\`, and rebuild with `./preview-site.sh`.  The label's number is filled in, and later chapters are renumbered, by `tex-site chapters update` (which `./preview-site.sh` runs), which also writes `chapters.tex`.  Commit both; CI warns if they are out of date.  Named entries keep their suffixes (`GRH S3. Title`, `X1. Title`).
- A sheet takes its number from the table: after `\newcounter{chap}`, write `\input{chapters}\chapnumber{ID}`, with `ID` the timestamp at the start of its file name.
- Never rename or delete a `pr:` label in a posted sheet; readers' solutions are keyed to them.  If a problem must go, keep its label on the replacement or note the change in the commit message.
- One `pr:` label per problem.  The solution editor looks up a problem by its first label, so a second label on a merged problem makes readers' saved solutions under it unreachable.  Do not merge posted problems.
- In prose, refer to other sheets by `\ref{xx-chap}`, `\ref{xx-pr:label}` and so on, with `\externaldocument[xx-]{…}` in the preamble; in the index, link to the sheet by title.
- `scripts/check-numbers.py`, run by `./preview-site.sh` and CI, fails on typed numbers outside `\cite[…]` and the bibliography.  A number that refers to another work (e.g. a chapter of Davenport outside a `\cite`) is allowed by a comment on its line: `% check-numbers: ok (Davenport): Ch.~12; Ch.~17`.

Build a sheet with `latexmk -pdf FILE.tex`; cross-sheet references use `xr`, so build earlier sheets first.  `./preview-site.sh` builds the whole site locally.

**Tags.**
Numbers change when chapters or problems are inserted; tags do not.  As in the Stacks project, every chapter, `\section` and labeled `problem`, `theorem`, `proposition`, `lemma` and `definition` of the GRH Overview, settled GRH parts (I–V and GRH S1–S2), the ERH side sheets and all ERH Parts (including TEN and CMP) has a four-character tag such as `2B7K`, recorded in `tags.tsv` as tag, sheet ID and label (empty for the chapter).  The HTML shows it in gray beside the item; `tag/2B7K.html` leads to the item wherever it is, and `tags.html` lists all tags.  The PDF does not show tags.
- After adding an item to a settled part, run `tex-site tags assign`, which appends tags for the untagged items, and commit `tags.tsv` with the sheet.  For GRH only, drop newly appended review rows with label `sec:back` or prefix `pr:back-` before committing.  ERH reviews keep their tags.  The label `pr:backward` denotes an ordinary problem.  Never edit, reorder or delete a line of `tags.tsv`, and never reuse a tag.
- A tagged label must stay.  If its item must go, or changes beyond recognition, mark its line retired by adding a fourth column: `retired`, or `retired -> 2C3D` if the item `2C3D` replaces it, optionally followed by `; reason`.  A retired label may then be reused for a new item, which gets a new tag.
- GRH Parts VI and later stay outside the allocation list until they settle.
- Use one allocator.  The first new tag after the merger is `E5UM`, following `E5UL`.  The registry keeps the original GRH header and the empty third column on chapter rows.
- The history check recognizes the exact rows restored in commit `f0180425`, listed in `restorationCommits`.  Three withdrawn sheets returned on 26 November 2026 (Stepanov without multiplicity, S1, S2).
- A withdrawn sheet: retire all its tags, add a line for it to `scripts/withdrawn.tsv` (the site keeps a short page at its old URL), and remove it from the index.
- Preview and CI run the stable-tag checks.  Use `tex-site tags check --since REV` to check against an earlier revision.  The check fails if a tagged label has disappeared without being retired, if a tag or an item is listed twice, or if a committed line was changed or deleted; it warns about untagged items.  A line not yet committed may still be dropped.

## Looking back

Put `\section{Looking back}\label{sec:back}` last among the numbered sections, after the chapter text and any Lean remark, directly before `\section*{Hints}`.  Reserve `sec:back` and `pr:back-*` for this section.  Use distinct words after `pr:back-`, preferably across the workbook as well as within each sheet.  List the chapter's main theorems, propositions or definitions by reference and follow with “Attempt these problems without consulting the chapter.”

Start each problem with one of these tags.

- `\emph{Reconstruct.}` Ask for a proof of a compact result or an outline of a longer proof or construction.  An outline explains what the inputs supply, the order of the steps and where the main term comes from.  Name at most three theorem-level or imported inputs, described in words with the reference in parentheses.  Leave the intermediate problems for the reader to reconstruct and ask for the scale of a bound when its exact constant would require recall.  If exact definitions are needed, say “You may look up the definitions of …”.
- `\emph{Why this way?}` Ask where the proof uses a choice or hypothesis.
- `\emph{Vary it.}` Change a hypothesis and end with a question about the proof.  Use `\emph{Extreme case.}` when an endpoint case makes the argument clearer.

Put the hints under `\subsection*{\S\ref{sec:back}}`.  Give each hint as two to four clauses in words that suggest the order of moves.  Omit bare reference lists and references already in the problem.  A toolbox chapter of independent results with no capstone can have one Why or Vary problem and omits Reconstruct.

## Additional rules for ERH, TEN, CMP and the side sheets

These rules supplement the common standards above.  Use the following sources and notation for the ERH route.

**Scope and order.**
- The aim is the whole proof, from what a working analytic number theorist knows.  The inputs from the other papers ([Arithmetic], [Euclidean], [Tensor]) get proofs too, extracting only what the proof of ERH uses, not the papers in their entirety.  Classical background (Chebotarev with Lagarias–Odlyzko, Artin–Hasse integrality, \(p\)-adic basics, the prime number theorem, Hecke \(L\)-functions) may stay cited.
- The order is top-down.  Part I deduces ERH from a few exactly stated intermediate results, with every definition needed to state them.  Each later Part proves one of them, again reduced top-down to its own sub-statements.  An intermediate result is stated with all its hypotheses where it is needed, and says in words which Part proves it.
- The problems carry the new ideas: the reader does the key steps.

**Exposition.**
- Each section opens by saying what it is for, and its problems build to one stated result whose use the reader can see.  A question is a good opening when a natural one exists; otherwise state the aim plainly in a sentence or two.  Do not manufacture questions, and keep openings short.  The question names its objects and asks for something the section actually establishes (a number, a bound, yes or no).  A section that states a definition or a list of conditions opens instead with a plain sentence saying what it defines and what for.
- Motivate before asking.  An opening question first says, in one sentence, where its answer is used, so that it does not read as a stray fact.
- No announcements without content ("We count primes with ...", "We shall round ...").  Say literally what a named later step does, with `\ref`, or say nothing.
- Say why the obvious choice is not made, and why a hypothesis is as strong as it is, where a reader would ask (why a balanced generator rather than \(\alpha^j\); why infinitely many digit primes rather than one).
- "Use X" in a problem says for what.  A question in a problem asks for something specific.
- A sentence does not restate the display that follows it.
- Before a problem that applies maps to a sum, display that sum term by term with its indices named, and say which factors the maps change.  Before the central computation, fix one term, name the quantity it computes, and say which variables range independently; restore the full sum in the next problem.  Do the one-copy case first and introduce a power or a parameter only where its role becomes visible.

**Precision.**
- Define everything that is used, in the sheet or by a `\ref` to the sheet that defines it.  No undefined jargon: words such as tag, read, share, pressure, copy, signal or momentum are defined by a display before their first use, or not used.
- This applies to motivating questions and opening paragraphs too: a section's opening question uses only terms already defined (or names its objects explicitly, e.g. a displayed tensor), never informal stand-ins such as "available", "knows" or "information at a point".
- A definition of an object with several components (data together with conditions) first lists the data, then says "such that the following conditions hold" and lists the conditions, with every constant quantified ("there are constants ..., independent of \(X\), such that ...").  Explanatory remarks go after the definition.
- A term defined in prose is set in `\emph` where it is defined, by a sentence of the form "A *component* of a band is ...", not in a passing clause.  A central notion (used in a theorem statement, an opening question or a later chapter) gets a `definition` environment.
- An illustration of a definition by a concrete case goes in an `example` environment (labels `eg:`), right after the definition.  If it asks the reader to verify something nontrivial, it can be a problem instead.
- Mind hidden claims: "the \(d\) maps" both presupposes a set and asserts its size.  Name the set first; state the count as something shown.  Refer precisely ("in Example~\ref{...} take \(p=5\)", not "the transposition row"), and write standard quantities by formula (\([K_v:\Q_p]\)) rather than by ad hoc names ("local degree").
- Build step by step: each problem uses only what is defined before it, and each definition is followed by a small example with numbers before it is used in general.
- A tensor-calculus input that the sheet does not prove is stated as a displayed statement with all hypotheses and a pinpoint in [ERH], [Tensor], [Euclidean] or [Arithmetic].  It is never used by name alone.
- "Fact" is only for classical results with a textbook citation.  Anything from [ERH] or the input papers is a Definition (complete, listing every condition) or a Theorem, Lemma or Proposition with every hypothesis, proved somewhere in the workbook; if it is proved in a later Part, say which.

**Notation and source formatting.**
- Letters that run through a Part (such as \(H\), \(J\), \(e(T)\), \(m\), \(q\)) keep one meaning throughout it, and standard letters keep their standard meanings.  Local notation may overlap with other local notation, especially in unrelated Parts, when the meaning is clear from context: use common sense.  Avoid letters that are easily confused with each other or with standard symbols (\(l\) beside \(\ell\); \(o\) beside little-\(o\)).  Drop subscripts that are constant throughout a sheet, and say so once.
- Rings are commutative with \(1\) and ring maps preserve \(1\) (the index page states this); do not write "unital".  Do not state conventions that every mathematical reader assumes (natural logarithms; the meaning of `:=`).  An equation that defines a symbol is written with `:=`, inline or displayed; an equation that is a claim is not.
- Compare tensors (and other objects with extra data) by \(\cong\); use \(=\) for elements of one module and for numbers.  A canonical isomorphism of modules is named in words, with an arrow, where it is used; it is not written \(\cong\) and not used silently.
- No `@` in math: the site's MathJax treats it as a commutative-diagram command ("Misplaced @").  Write the copy notation with `\at` (`\newcommand{\at}{\mathbin{\text{@}}}`), e.g. `T[f\at u]`.
- Indentation is what AUCTeX's `indent-region` produces with default settings, so that reindenting in Emacs changes nothing: run `emacs --batch -l scripts/auctex-indent.el FILE.tex` after editing.

**Sources.**
- The proof is OpenAI, *The extended Riemann hypothesis for Dedekind zeta functions* (11 December 2026), cited as `[ERH]` with the same `\bibitem` text in every sheet: repository `openai/math`, commit `0a7d702`.  Cite it by its printed numbers (Theorem 4.2, Section 14), never by its `\label` names.  The input papers *Arithmetic tensor geometry*, *Euclidean geometry in the asymptotic spectrum of tensors* and *Adelic comparison for tensors and Hodge filtrations* are cited the same way as `[Tensor]`, `[Euclidean]` and `[Arithmetic]`.
- Write in our own words by default: do not copy passages from the papers.  Quoting an exact statement with a citation is fine.  There is no separate check or audit for this, and it never holds up a revision or release.  The index says once that the exercises were developed with the help of the papers.
- The paper is the primary source; the Lean formalization in the same repository is the check.  Each sheet has one remark "In the Lean formalization" that names declarations at commit `0a7d702`; only there may the text say "the Lean proof".
- In running text the proof is "the proof" or "the argument".  OpenAI is credited once, on the first page of the ERH guide.
- Prefer published sources for background.  Every citation is checked to exist, and every numerical claim is checked by computation.
- `STATUS.md` records what changed, newest first.
- Never draw on unpublished material.

## Additional rules for the Artin area

**Sources.**
- The source is L. Sernau's rewriting in Lean of the proofs of Alpöge et al., `lsernau/abc-lean` at commit `6b1a33c` (Apache 2.0), cited as `[AL]`.  Each sheet's remark "In the Lean formalization" names declarations there with `\leansrc{PATH}{LINE}{NAME}` (paths relative to `src/`); `scripts/check-lean-links.py` checks them against a clone (`ART_LEAN`, default `~/work/repos/rh-ref/sernau-abc-lean`).
- Sernau and the release are credited once, on the goal page `artin.org`.  For Parts I and II there is no paper.
- Part III (ART 25–28) follows a paper, Section 6 of `[Ar]`, OpenAI's *Artin holomorphy and positive interpolation* of 25 December 2026 (`openai/math` at commit `0364b3e`), cited by its printed numbers.  Nothing in `[AL]` corresponds to its theorems; its Lean remark says so.
- The earlier Artin sheets (ART 2–68 of December 2026, following the release itself) are withdrawn: their sources are under the tag `artin-original-route`, the site as built on 18 December 2026 is frozen in `artin-original-route/`, and `scripts/withdrawn.tsv` (area `artin`) answers their old URLs.

## Additional rules for the BSD area

**Sources.**
- The sources are papers of OpenAI's release of 25 December 2026, `openai/math` at commit `0364b3e`: `[BSD]` (abelian varieties over number fields), `[Ell]` (elliptic curves over \(\mathbb{Q}\)), `[S1]`–`[S4]` (Synthetic arithmetic cohomology I–IV), `[Sha]` (finiteness of Tate–Shafarevich groups), `[Tw]` (Artin twists and the equivariant conjecture) and `[Ar]` (Artin holomorphy and positive interpolation).  Cite them by their printed numbers.  In the Elliptic area `[BSD]` is another paper, that of 19 December; BSD 1 says so.
- Lean remarks link with `\leansrc{PATH}{LINE}{NAME}` at that commit (paths relative to `lean/`); `scripts/check-lean-links.py` checks them against a clone (`BSD_LEAN`, default `~/work/repos/openai/math`).
- Statement letters (M, F, N, Q, Z, T, P, D, J, H, E, C) are local to the area; cite the Elliptic sheets by label, never by letter.

## Additional rules for the RCC area

**Sources.**
- The source is the anonymous Lean development `constantterm/gln` at commit `9924a35` (Apache 2.0), cited as `[GLN]`.  There is no paper.  It is credited once, on the goal page `rcc.org`.
- Each sheet's remark "In the Lean formalization" names declarations there with `\leansrc{PATH}{LINE}{NAME}` (paths relative to the root of the repository; the sheets cite `GaussianModel/Foundations/`, names relative to the namespace `GaussianFoundations`); `scripts/check-lean-links.py` checks them against a clone (`RCC_LEAN`, default `~/work/repos/rh-ref/gln`).
- A statement quoted from `[GLN]` without proof says so where it is stated and links to its paragraph of the Lean remark.

LGN, PCV, RMO and SEC follow the RCC rules.  The PCV sheets cite files under `PCurvature/` and `Results/` and credit the source on `pcv.org`.  The RMO sheets cite files under `Reciprocity/`, `Results/`, `AutomorphicForms/` and `Functoriality/` and credit the source on `rmo.org`.  The SEC sheets cite `Challenge.lean` and files under `AnabelianGeometry/`, `AlgebraicGeometry/` and `Results/` and credit the source on `sec.org`.  The link checker uses `PCV_LEAN`, `RMO_LEAN` and `SEC_LEAN` respectively, all with the same default as `RCC_LEAN`.

The ATC sheets cite the papers in OpenAI’s *The arithmetic tensor curve* by `\cite` with a Roman numeral key.  Give the paper’s `\url` at commit `a2bbc6fd79` in its `\bibitem` and credit the series on `atc.org`.  These sheets have no Lean source.

## Site infrastructure

The site is built by [tex-site](https://github.com/ultronozm/tex-site), named in `.github/workflows/site.yml`.  Converter fixes, build steps and browser features that another site could use belong in tex-site.  Preview a checkout with `TEX_SITE=PATH-TO-TEX-SITE-CHECKOUT ./preview-site.sh --all`.  The workflow picks up tex-site releases through `@v1`.

Chapters numbers the joint catalogue.  Keep the update macro in `book-link.org`.  Search publishes `workbook-search.json` and adds the “Used in” links.  Stable tags reads `tags.tsv` and publishes the citation pages.  Keep `site.id` and each problem’s ordered progress IDs stable.  When a problem moves to another file, add a row to `exercise-aliases.tsv` as in the [tex-site recipe](https://github.com/ultronozm/tex-site/blob/v1.5.0/docs/modules.md#splitting-a-chapter).

Exercises supplies progress controls, reading cards, hints, sync and feedback.  It publishes the prompt context beside each sheet.  The workbook supplies the prompt wording and the deployed sync Worker in `worker/`.  The local converter hook keeps workbook numbering, marks navigation headings for preview styling, emits the chapter metadata used by search and old tabs, and loads `leanremark.js` before the exercises client groups problems into cards.

Reference previews and the on-demand Discussion iframe come from tex-site.  Keep the GRH pathname mapping and the ERH overrides for both comments and solutions.  The overrides name only the imported timestamps.  New sheets use the GRH repository.  Keep `importFrom` on the exercise pages and both maps.  The tag list loads the preview module.  The root preview files remain available for old links.

The workbook checks typed numbers and braces across both guides.  Set `GRH_LEAN` and `ERH_LEAN` to local clones to check links against the two pinned trees.  The statement table is GRH-only.  The maps share per-sheet label resolution and progress data, with separate layouts in `scripts/make-flowchart.py` and `scripts/make-erh-flowchart.py`.  The final hooks add Lean links, the theme and Content Security Policy and check the fresh LaTeX logs.

For an ERH cutover, see `scripts/erh-redirects.py --help`.  Generate the HTML overlay from the frozen old path list against a verified merged build.  Keep the old PDFs, source, JSON and assets in the frozen snapshot.
