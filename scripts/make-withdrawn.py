#!/usr/bin/env python3
"""Answer the old URLs of withdrawn sheets.

For each line STEM <TAB> TITLE [<TAB> AREA] of scripts/withdrawn.tsv,
write DIR/STEM.html, a short page saying that the sheet was withdrawn and
linking to the area's guide and to the frozen snapshot of the earlier
collection (for "zhuang", to the source at the last commit before the
rewrite), and remove DIR/STEM.pdf and DIR/STEM.aux, which a build may have
carried forward from an earlier deploy.  AREA is "grh" (the default),
"artin" or "zhuang".

Pages that moved (MOVED below) keep their old paths with a short page
that sends the reader to the new location.

Usage, from the repository root:  scripts/make-withdrawn.py --site DIR
"""
import html
import os
import sys

LIST = "scripts/withdrawn.tsv"
REPO = "https://github.com/ultronozm/grh-workbook"

PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>Withdrawn: {title}</title>
<link rel="stylesheet" href="tex-site/tex.css">
</head>
<body>
<div class="my-links-container"><a href="index.html" class="my-link">home</a></div>
<h1 class="title">{title}</h1>
<p>This sheet was withdrawn on {date}, when {why}.  The present sheets are
listed in the <a href="{guide}">{guide_name}</a>.</p>
{kept}
</body>
</html>
"""
SNAPSHOT = """<p>See <a href="{snapshot}/{stem}.html">the sheet as it stood on {before}</a>,
in a snapshot of the earlier collection that is not maintained.  Its sources are kept in the
repository under the tag <a href="{repo}/tree/{tag}"><code>{tag}</code></a>.</p>"""
SOURCE = """<p>Its source is kept in the repository at commit
<a href="{repo}/blob/{commit}/{stem}.tex"><code>{commit}</code></a>.</p>"""
AREAS = {
    "grh": dict(date="26 November 2026", before="25 November 2026",
                why="the workbook was rebuilt around the rewritten Lean proof",
                guide="grh.html", guide_name="GRH guide",
                snapshot="original-route", tag="original-route"),
    "artin": dict(date="19 December 2026", before="18 December 2026",
                  why="the Artin sheets were rebuilt around L. Sernau's rewriting of the Lean proof",
                  guide="artin.html", guide_name="Artin guide",
                  snapshot="artin-original-route", tag="artin-original-route"),
    "zhuang": dict(date="24 December 2026", commit="4e06fc8",
                   why="the sheets following Zhuang's paper were rewritten on its second version",
                   guide="erh.html#erh-part-xx", guide_name="ERH guide"),
}
# Old path, new location, title.  The area of the sheets after Zhuang's
# paper became ERH Parts XVIII-XX on 24 December 2026.
MOVED = (
    ("qrh.html", "erh.html#erh-part-xviii",
     "The Riemann hypothesis for ζ from a test on primes"),
    ("20270120T000000--rh-q-workbook__guide.html", "erh.html#erh-part-xviii",
     "The Riemann hypothesis for ζ from a test on primes"),
    ("qrh-flowchart.html", "zhuang-flowchart.html", "Map of ERH Parts XVIII–XXII"),
)
MOVED_PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<meta http-equiv="refresh" content="0; url={target}">
<link rel="canonical" href="{target}">
<title>Moved: {title}</title>
<link rel="stylesheet" href="tex-site/tex.css">
</head>
<body>
<div class="my-links-container"><a href="index.html" class="my-link">home</a></div>
<h1 class="title">{title}</h1>
<p>On 24 December 2026 these sheets became Parts XVIII–XX of the ERH sheets.
This page has moved to <a href="{target}">{target}</a>.</p>
</body>
</html>
"""


def main():
    args = sys.argv[1:]
    if len(args) != 2 or args[0] != "--site":
        sys.exit(__doc__.strip().split("\n")[-1])
    site = args[1]
    n = 0
    with open(LIST, encoding="utf-8") as f:
        for line in f:
            if not line.strip() or line.startswith("#"):
                continue
            stem, title, *rest = line.rstrip("\n").split("\t")
            area = AREAS[rest[0] if rest else "grh"]
            if os.path.exists(stem + ".tex"):
                sys.exit(f"make-withdrawn: {stem}.tex exists; it is not withdrawn")
            for ext in (".pdf", ".aux"):
                p = os.path.join(site, stem + ext)
                if os.path.exists(p):
                    os.remove(p)
            kept = (SNAPSHOT if "snapshot" in area else SOURCE).format(repo=REPO, stem=stem, **area)
            with open(os.path.join(site, stem + ".html"), "w", encoding="utf-8") as out:
                out.write(PAGE.format(title=html.escape(title), stem=stem, kept=kept, **area))
            n += 1
    for old, target, title in MOVED:
        with open(os.path.join(site, old), "w", encoding="utf-8") as out:
            out.write(MOVED_PAGE.format(title=html.escape(title), target=html.escape(target)))
        n += 1
    print(f"make-withdrawn: wrote {n} pages")


if __name__ == "__main__":
    main()
