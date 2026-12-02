#!/bin/bash
# tex-site `before` hook (config.json build.before): number the chapters,
# refuse hand-typed numbers, check the stable tags, and ask for the sheets
# whose numbers or tags changed to be rebuilt.
set -eo pipefail

# Chapter numbers come from the order of the index, through chapters.tex
# (tex-site's chapters module; `tex-site chapters update`).  Refuse
# hand-typed numbers.
python3 scripts/check-numbers.py

# Stable tags: fail if a tagged label vanished without being retired, a
# tag occurs twice, or a line of tags.tsv was changed or deleted since the
# source of the previous snapshot (locally: since HEAD).
since=${TEX_SITE_BASE_SHA:-}
if [ -z "$since" ] && [ "$TEX_SITE_EVENT" = local ]; then since=HEAD; fi
if [ -n "$since" ]; then
    python3 scripts/make-tags.py --check --since "$since"
else
    python3 scripts/make-tags.py --check
fi

sheets=$(git ls-files '*__workbook.tex')

# A sheet whose lines in tags.tsv changed shows its tags anew.
if [ -n "$since" ]; then
    for id in $(git diff -U0 "$since" -- tags.tsv |
                    awk -F'\t' '/^\+[^+#]/ {print $2}' | sort -u); do
        printf '%s\n' $sheets | grep "^$id--" >> "$TEX_SITE_REBUILD" || true
    done
fi
