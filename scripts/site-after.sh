#!/bin/bash
# tex-site `after` hook (config.json build.after): the pages made from the
# whole collection, once every sheet is converted.  Each step runs even
# if an earlier one failed; the hook fails if any did.
set -o pipefail
failed=""
step() { echo "== $*"; "$@" || failed="$failed [$*]"; }

# The flowchart page, from the index and the sheets, exported like index.org.
# A fixed hash seed keeps the layout (edge routing) stable between builds.
step env PYTHONHASHSEED=0 python3 scripts/make-flowchart.py
step emacs -Q --batch -l "$TEX_SITE_ENGINE/tex2html.el" \
     --eval '(progn (setq org-html-validation-link nil org-html-postamble nil) (find-file "flowchart.org") (org-html-export-to-html))'
step env PYTHONHASHSEED=0 python3 scripts/make-erh-flowchart.py
step emacs -Q --batch -l "$TEX_SITE_ENGINE/tex2html.el" \
     --eval '(progn (setq org-html-validation-link nil org-html-postamble nil) (find-file "erh-flowchart.org") (org-html-export-to-html))'
step env PYTHONHASHSEED=0 python3 scripts/make-artin-flowchart.py
step emacs -Q --batch -l "$TEX_SITE_ENGINE/tex2html.el" \
     --eval '(progn (setq org-html-validation-link nil org-html-postamble nil) (find-file "artin-flowchart.org") (org-html-export-to-html))'
step env PYTHONHASHSEED=0 python3 scripts/make-zhuang-flowchart.py
step emacs -Q --batch -l "$TEX_SITE_ENGINE/tex2html.el" \
     --eval '(progn (setq org-html-validation-link nil org-html-postamble nil) (find-file "zhuang-flowchart.org") (org-html-export-to-html))'
step python3 scripts/grh-book.py
# Withdrawn sheets keep their URLs: a short page links to the index.
step python3 scripts/make-withdrawn.py --site .

if [ -n "$failed" ]; then
    echo "Failed:$failed" >&2
    exit 1
fi
