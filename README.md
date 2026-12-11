# GRH via exercises

Short exercise sheets presenting Alpöge's proof of the generalized Riemann hypothesis for Dirichlet $L$-functions, following the rewritten Lean proof (<https://github.com/lsernau/grh-lean>, commit `72fead1`, on which the Lean community's repository is now based), in the style of Onishchik–Vinberg.  Parts I–V treat one ingredient per sheet in its simplest setting; Part VI states the ingredients in the generality of the proof and deduces the theorem.  Start with the index `20261125T012000--grh-workbook__guide.org`, which gives the reading order and the sources.

The earlier version of the workbook, which followed the Lean code as first released, is kept under the tag `original-route`.  The site as built from it on 25 November 2026 is kept, frozen, in the directory `original-route/` (static files, not processed by the build; served at `original-route/`).  Its withdrawn sheets are listed in `scripts/withdrawn.tsv`; the site answers their old URLs with a short page that links to the index (`scripts/make-withdrawn.py`).

Build a sheet with `latexmk -pdf FILE.tex`.  Cross-sheet references use `xr`, so build earlier sheets first.  Chapter numbers come from the order of the index, through `chapters.tex`, which `tex-site chapters update` generates (`./preview-site.sh` runs it); see `CONTRIBUTING.md`.

## Publishing

The publishing workflow in `.github/workflows/site.yml` uses [tex-site](https://github.com/ultronozm/tex-site).  The modules in `config.json` build the book, search index, backlinks and permanent citations, and supply previews, Discussion and exercise tracking.  Workbook-specific build steps handle the flowchart, withdrawn sheets, numbering and browser policy.  See the Site infrastructure section of `CONTRIBUTING.md` for preview and maintenance instructions.

CI compiles the sheets in file-name order and then recompiles each sheet that imports, via `xr`, a sheet compiled after it, so every cross-sheet reference resolves.

`./preview-site.sh [--all] [--port 8000]` builds what the deploy branch would contain into `_site/` with the same engine, from `HEAD` plus uncommitted and new unignored files; it needs a tex-site checkout at the pinned version in `../tex-site` or `$TEX_SITE`.

## Emacs

`emacs/grh-workbook.el` works through the workbook from a checkout.  `M-x grh-workbook` lists the sheets in reading order.  In a TeX file of your own solutions, `grh-workbook-solutions-mode` inserts problem statements, jumps to the source of any labeled item, and sends solutions or questions to an agent-shell session in the checkout that referees them.  See the file's Commentary for setup.

## License

The sheets and the index are licensed under the Creative Commons Attribution 4.0 International license (`LICENSE`).  `emacs/grh-workbook.el` is licensed under the GNU General Public License, version 3 or later.
