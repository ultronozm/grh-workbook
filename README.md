# GRH via exercises

Short exercise sheets presenting Alpöge's proof of the generalized Riemann hypothesis for Dirichlet $L$-functions, following the rewritten Lean proof (<https://github.com/lsernau/grh-lean>, commit `72fead1`, on which the Lean community's repository is now based), in the style of Onishchik–Vinberg.  Parts I–V treat one ingredient per sheet in its simplest setting; Part VI states the ingredients in the generality of the proof and deduces the theorem.  Start with the index `20261125T012000--grh-workbook__guide.org`, which gives the reading order and the sources.

The earlier version of the workbook, which followed the Lean code as first released, is kept under the tag `original-route`.  The site as built from it on 25 November 2026 is kept, frozen, in the directory `original-route/` (static files, not processed by the build; served at `original-route/`).  Its withdrawn sheets are listed in `scripts/withdrawn.tsv`; the site answers their old URLs with a short page that links to the index (`scripts/make-withdrawn.py`).

Build a sheet with `latexmk -pdf FILE.tex`.  Cross-sheet references use `xr`, so build earlier sheets first.  Chapter numbers come from the order of the index, through `chapters.tex`, which `tex-site chapters update` generates (`./preview-site.sh` runs it); see `CONTRIBUTING.md`.

## Publishing

The site is built by [tex-site](https://github.com/ultronozm/tex-site), a GitHub Action pinned in `.github/workflows/site.yml`; to upgrade the engine, change the version there.  This repository holds the sheets, the guide, `chapters.tex`, `config.json`, `index.org` (the landing page, which includes the guide), `tex.css`, the browser scripts (`leanremark.js`, `reference-preview.js`, `search.js`, …) and the site's own build steps.  `config.json` names them: `scripts/site-before.sh` numbers the chapters and checks numbers and tags before the build, `scripts/site-after.sh` makes the flowchart, tag pages, withdrawn pages, the one-file PDF and the search data after it, `scripts/prepare-site-html.py` and `scripts/check-undefined.sh` run last, and `tex2html-local.el` adds problem numbering, stable tags and progress IDs to the HTML.

CI compiles the sheets in file-name order and then recompiles each sheet that imports, via `xr`, a sheet compiled after it, so every cross-sheet reference resolves.

`./preview-site.sh [--all] [--port 8000]` builds what the deploy branch would contain into `_site/` with the same engine, from `HEAD` plus uncommitted and new unignored files; it needs a tex-site checkout at the pinned version in `../tex-site` or `$TEX_SITE`.

## License

The sheets and the index are licensed under the Creative Commons Attribution 4.0 International license (`LICENSE`).
