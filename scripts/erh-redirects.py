#!/usr/bin/env python3
"""Generate the old ERH site's HTML overlay from a frozen path list.

    python3 scripts/erh-redirects.py _site erh-paths.txt OUTPUT

Use one site-relative path per line, as from find . -type f in the old
snapshot.  Non-HTML paths are ignored.  Use a new output directory, then
overlay its contents on the frozen site at cutover.
"""
import argparse
from html import escape
from pathlib import Path
import re

BASE = "https://ultronozm.github.io/grh-workbook/"
RENAMED = {"index.html": "erh.html", "flowchart.html": "erh-flowchart.html"}
LEGACY = re.compile(r"(?:index|flowchart|tags|tag/[2-9A-HJ-NP-Z]{4}|"
                    r"\d{8}T\d{6}--[a-z0-9-]+__workbook)\.html")
SCRIPT = "erh-redirect.js"
JAVASCRIPT = """const destination = new URL(document.querySelector('link[rel="canonical"]').href);
destination.search = location.search;
destination.hash = location.hash;
location.replace(destination.href);
"""


def stub(path, target):
    url = escape(BASE + target, quote=True)
    script = ("../" if path.startswith("tag/") else "") + SCRIPT
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; script-src 'self'; base-uri 'none'">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Page moved · GRH and more via exercises</title>
<link rel="canonical" href="{url}">
<script src="{script}"></script>
<noscript><meta http-equiv="refresh" content="0;url={url}"></noscript>
</head>
<body><p><a href="{url}">Continue to GRH and more via exercises</a></p></body>
</html>
"""


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("site", type=Path)
    parser.add_argument("paths", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    pages = {}
    for line in args.paths.read_text(encoding="utf-8").splitlines():
        path = line.removeprefix("./")
        if not path.endswith(".html"):
            continue
        if not LEGACY.fullmatch(path):
            parser.error(f"unexpected ERH path: {path!r}")
        target = RENAMED.get(path, path)
        if not (args.site / target).is_file():
            parser.error(f"missing destination for {path}: {target}")
        pages[path] = target
    if not pages:
        parser.error("no ERH HTML paths supplied")
    if args.output.exists():
        parser.error("use a new output directory")
    args.output.mkdir(parents=True)
    (args.output / SCRIPT).write_text(JAVASCRIPT, encoding="utf-8")
    for path, target in pages.items():
        page = args.output / path
        page.parent.mkdir(exist_ok=True)
        page.write_text(stub(path, target), encoding="utf-8")
    print(f"Wrote {len(pages)} HTML stubs and {SCRIPT} in {args.output}")


if __name__ == "__main__":
    main()
