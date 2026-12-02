#!/bin/bash
# tex-site `after` hook (config.json build.after): the pages made from the
# whole collection, once every sheet is converted.  Each step runs even
# if an earlier one failed; the hook fails if any did.
set -o pipefail
failed=""
step() { echo "== $*"; "$@" || failed="$failed [$*]"; }

# The flowchart page, from the index and the sheets, exported like index.org.
step python3 scripts/make-flowchart.py
step emacs -Q --batch -l "$TEX_SITE_ENGINE/tex2html.el" \
     --eval '(progn (setq org-html-validation-link nil) (find-file "flowchart.org") (org-html-export-to-html))'
# tag/TAG.html redirects to each tagged item, tags.html lists them.
step python3 scripts/make-tags.py --site .
# Withdrawn sheets keep their URLs: a short page links to the index.
step python3 scripts/make-withdrawn.py --site .
# The whole collection as one PDF, in index order, and book-link.org.
step python3 scripts/make-book.py --site .
# Backlinks and search data.
step python3 scripts/make-reading-tools.py

if [ -n "$failed" ]; then
    echo "Failed:$failed" >&2
    exit 1
fi
