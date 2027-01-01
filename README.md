# GRH and more via exercises

**Site: <https://ultronozm.github.io/grh-workbook/>**

The site presents recent proofs as series of exercise sheets.  Its landing page (source: [index.org](index.org)) leads to twelve goal pages, one per area, and a joint [catalogue](all.org) of all sheets.

[GRH via exercises](grh.org) presents Alpöge's proof of the generalized Riemann hypothesis for Dirichlet $L$-functions, following the rewritten Lean proof (<https://github.com/lsernau/grh-lean>, commit `72fead1`, on which the Lean community's repository is now based), in the style of Onishchik–Vinberg.  Parts I–V treat one ingredient per sheet in its simplest setting; Part VI states the ingredients in the generality of the proof and deduces the theorem.  The [map](https://ultronozm.github.io/grh-workbook/flowchart.html) includes a seminar plan.

[ERH via exercises](erh.org) presents OpenAI’s proof of the extended Riemann hypothesis for Dedekind zeta functions ([openai/math](https://github.com/openai/math/tree/0a7d702)).  Its [map](https://ultronozm.github.io/grh-workbook/erh-flowchart.html) includes the side sheets and the Parts on tensor geometry and computation.  Its Parts XVIII–XXII deduce the Riemann hypothesis for ζ from a test on primes, following the second version of Siyuan Zhuang's paper ([understanding-rh](https://github.com/suquark/understanding-rh/tree/72c2dc6), commit `72c2dc6`), adapted under CC BY 4.0; the test is a theorem of the paper whose proof is not given, Part XIX gives an excerpt from its proof, and Part XX proves Theorem O, on which the excerpt rests.  They have their own [map](https://ultronozm.github.io/grh-workbook/zhuang-flowchart.html).

[Artin's holomorphy conjecture via exercises](artin.org) proves Artin's holomorphy conjecture, Dedekind's conjecture and the extended Riemann hypothesis from one inequality for sums over primes, the Castelnuovo–Severi inequality for primes, following L. Sernau's rewriting in Lean ([abc-lean](https://github.com/lsernau/abc-lean), commit `6b1a33c`) of the proofs of Alpöge et al.  The earlier Artin sheets, which followed the release itself, are kept under the tag `artin-original-route` and in the frozen directory `artin-original-route/`.

[abc via exercises](abc.org) presents OpenAI's proof of the abc conjecture ([openai/math](https://github.com/openai/math/tree/0a7d702)), complete in seven Parts, from the tensor-geometry sheets of the ERH area.

[The Riemann hypothesis and the rank of elliptic curves](elliptic.org) follows two papers of OpenAI's release of 19 December 2026 ([openai/math](https://github.com/openai/math/tree/25d68c0)).

[The Birch and Swinnerton-Dyer formula via exercises](bsd.org) follows OpenAI's papers of 25 December 2026 on the conjecture of Birch and Swinnerton-Dyer ([openai/math](https://github.com/openai/math/tree/0364b3e)); nine Parts so far.

[The Riemann hypothesis via codes and curves](rcc.org) follows the anonymous Lean development [constantterm/gln](https://github.com/constantterm/gln/tree/9924a35) (commit `9924a35`, Apache 2.0).  In five Parts the sheets go from Theorem O of ERH Part XX through a code, a curve and a bound for sums over primes to the Riemann hypothesis for ζ and the zero-free half-plane for Hecke $L$-functions.  The goal page lists the results quoted from the development.

[Langlands for GL<sub>n</sub> via the Gaussian model](lgn.org) follows the same anonymous Lean development.  Part I (LGN 1–12) defines a Langlands group by eight laws and describes how to recover Satake parameters from unitary representations on an absolute cover.  The sheets introduce band functions and study Theorem D in rank one.  Parts II–V construct the group of the absolute cover and a large equipped world with a theta family.  Part XXVII assembles the datum and verifies the eight laws from quoted inputs.  The Gaussian world is defined in RCC 17–18.

[The p-curvature conjecture](pcv.org) follows the anonymous Lean development [constantterm/gln](https://github.com/constantterm/gln/tree/9924a35).  PCV 1–6 relate a divisibility test for differential equations on the line to Grothendieck’s and Katz’s conjectures in several variables.  PCV 7–12 deduce algebraicity on the line from results on denominators, monodromy and Frobenius and a trace relation obtained by Stepanov’s method.  The goal page lists the main results quoted in each Part.

[Reciprocity and motives](rmo.org) follows the anonymous Lean development [constantterm/gln](https://github.com/constantterm/gln/tree/9924a35).  RMO 1–5 recover Euler factors from point counts and specialize the quoted Hasse–Weil and Sato–Tate theorems.  RMO 6–11 deduce the Riemann hypothesis and the order of the pole for the incomplete Euler product of an integral pure representation from results quoted in the sheets.  RMO 12 compares two completions and states a purity theorem for representations with integer traces.

[The section conjecture](sec.org) follows the anonymous Lean development [constantterm/gln](https://github.com/constantterm/gln/tree/9924a35).  SEC 1–6 deduce the section conjecture for smooth proper geometrically connected curves of genus at least two over number fields from quoted results.  The key step is to find the unique place of the maximal unramified extension of the function field fixed by a given section.

[The arithmetic tensor curve](atc.org) follows [OpenAI’s series of 30 December 2026](https://github.com/openai/math/tree/a2bbc6fd79/preprints/The-arithmetic-tensor-curve-December-30-2026).  ATC 1–15 construct the group of motions and study the stabilizers of positions.  ATC 16–21 treat Hecke characters and the divisor of the completed function of a unitary coefficient.  ATC 22–27 deduce GRH and Ramanujan for unitary cuspidal representations from results quoted in the sheets.  ATC 28–31 prove reciprocity from a pole criterion and deduce functoriality and the strong Artin conjecture.  ATC 32–44 treat geometric representations, ranks and Fontaine–Mazur.  ATC 45–49 study the Weil quotient and weight–monodromy.

The earlier version of the workbook, which followed the Lean code as first released, is kept under the tag `original-route`.  The site as built from it on 25 November 2026 is kept, frozen, in the directory `original-route/` (static files, not processed by the build; served at `original-route/`).  Its withdrawn sheets are listed in `scripts/withdrawn.tsv`; the site answers their old URLs with a short page that links to the GRH guide (`scripts/make-withdrawn.py`).

Build a sheet with `latexmk -pdf FILE.tex`.  Cross-sheet references use `xr`, so build earlier sheets first.  Chapter numbers come from the area prefixes and the order of the catalogue, through `chapters.tex`, which `tex-site chapters update` generates (`./preview-site.sh` runs it); see `CONTRIBUTING.md`.

## Publishing

The publishing workflow in `.github/workflows/site.yml` uses [tex-site](https://github.com/ultronozm/tex-site).  The modules in `config.json` build the search index, backlinks and permanent citations, and supply previews, Discussion and exercise tracking.  Workbook-specific build steps handle the GRH book, both maps, withdrawn sheets, numbering and browser policy.  See the Site infrastructure section of `CONTRIBUTING.md` for preview and maintenance instructions.

CI compiles the sheets in file-name order and then recompiles each sheet that imports, via `xr`, a sheet compiled after it, so every cross-sheet reference resolves.

`./preview-site.sh [--all] [--port 8000]` builds what the deploy branch would contain into `_site/` with the same engine, from `HEAD` plus uncommitted and new unignored files.  Include new sheets in the Git index before updating chapters.

## Emacs

Work through the workbook from a checkout with `tex-site-workbook.el`, from the `emacs/` directory of [tex-site](https://github.com/ultronozm/tex-site); see its [workbook guide](https://github.com/ultronozm/tex-site/blob/main/docs/workbook.md#work-through-a-workbook-in-emacs).  `M-x tex-site-workbook` lists the sheets in reading order.  In a TeX file of your own solutions, `tex-site-workbook-solutions-mode` inserts problem statements, jumps to the source of any labeled item, and sends solutions or questions to an agent-shell session in the checkout that referees them.

## License

The sheets and the index are licensed under the Creative Commons Attribution 4.0 International license (`LICENSE`).
