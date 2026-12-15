#!/usr/bin/env python3
"""Use the engine's single-book builder with the GRH index only."""
import json
import os
from pathlib import Path
import sys
import tempfile

sys.path.insert(0, str(Path(os.environ["TEX_SITE_ENGINE"]).parent / "bin"))
from tex_site_book import build_book

root = Path.cwd()
config = json.loads((root / "config.json").read_text(encoding="utf-8"))
target = Path("grh-via-exercises.pdf")
config["modules"]["chapters"] = {
    "index": "grh.org",
    "book": {"output": str(target), "frontLinks": ["Overview"],
             "siteUrl": "https://ultronozm.github.io/grh-workbook/grh.html"},
}
with tempfile.TemporaryDirectory() as work:
    build_book(root, config, {p.name for p in root.glob("*__workbook.tex")},
               target, Path(work) / "book-link.org", 1200)
