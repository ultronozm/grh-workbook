#!/usr/bin/env python3
"""Check per-statement Lean links or attach them to the built workbook."""

import argparse
from collections import defaultdict
import csv
from functools import lru_cache
from html import escape
from html.parser import HTMLParser
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import quote


LEAN_BLOB = "https://github.com/lsernau/grh-lean/blob/72fead1"
REVISION = LEAN_BLOB.rsplit("/", 1)[-1]
ROOT = Path(__file__).resolve().parents[1]
FIELDS = ["sheet", "label", "decl", "file", "line", "match", "note"]
ATTRIBUTE = "data-item-links"


def read_rows():
    with (ROOT / "lean-statements.tsv").open(encoding="utf-8", newline="") as stream:
        reader = csv.DictReader(stream, delimiter="\t", quoting=csv.QUOTE_NONE)
        if reader.fieldnames != FIELDS:
            raise ValueError(f"lean-statements.tsv: expected columns {', '.join(FIELDS)}")
        for row in reader:
            where = f"lean-statements.tsv:{reader.line_num}"
            if None in row or None in row.values():
                raise ValueError(f"{where}: expected {len(FIELDS)} columns")
            yield where, row


def check(sheets, rows):
    clone = Path(os.environ.get("GRH_LEAN", "~/work/repos/rh-ref/grh-lean")).expanduser()
    have_clone = (clone / ".git").exists()
    if not have_clone:
        print(f"lean-statements: warning: Lean clone missing at {clone}", file=sys.stderr)

    @lru_cache(maxsize=None)
    def labels(path):
        source = path.read_text(encoding="utf-8")
        return set(re.findall(r"\\label\s*\{([^{}\n]+)\}|\\.|%[^\n]*", source)) - {""}

    @lru_cache(maxsize=None)
    def source_lines(file):
        result = subprocess.run(
            ["git", "-C", str(clone), "show", f"{REVISION}:grh/src/{file}"],
            capture_output=True, text=True, encoding="utf-8",
        )
        return result.stdout.splitlines() if result.returncode == 0 else None

    errors = []
    for where, row in rows:
        sheet = sheets.get(row["sheet"])
        if sheet is None:
            errors.append(f"{where}: unknown sheet {row['sheet']}")
        elif row["label"] not in labels(sheet):
            errors.append(f"{where}: missing label {row['label']} in {sheet.name}")
        if row["match"] not in ("exact", "close"):
            errors.append(f"{where}: invalid match {row['match']!r}")
        elif row["match"] == "close" and not row["note"].strip():
            errors.append(f"{where}: close match needs a note")
        if not re.fullmatch(r"[1-9][0-9]*", row["line"]):
            errors.append(f"{where}: invalid line {row['line']!r}")
        elif have_clone:
            line = int(row["line"])
            lines = source_lines(row["file"])
            name = row["decl"].rsplit(".", 1)[-1]
            if lines is None:
                errors.append(f"{where}: cannot read {REVISION}:grh/src/{row['file']} from {clone}")
            elif not name or line > len(lines) or name not in lines[line - 1]:
                errors.append(f"{where}: {row['file']}:{line} does not contain {name!r}")

    for error in errors:
        print(error, file=sys.stderr)
    print(f"lean-statements: {len(rows)} links checked in "
          f"{len({row['sheet'] for _, row in rows})} sheets; {len(errors)} error(s)")
    return int(bool(errors))


class ItemLinks(HTMLParser):
    """Replace opening tags in place, preserving the rest of the page."""

    def __init__(self, source, links):
        super().__init__()
        self.links = links
        self.seen = set()
        self.edits = []
        self.line_offsets = [0]
        self.line_offsets.extend(match.end() for match in re.finditer("\n", source))
        self.feed(source)
        self.close()

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        label = attributes.get("id")
        links = self.links.get(label)
        if links:
            self.seen.add(label)
            value = json.dumps({"label": "Lean", "links": links}, ensure_ascii=False)
        else:
            value = None
        if (ATTRIBUTE not in attributes and value is None
                or value is not None and attributes.get(ATTRIBUTE) == value):
            return

        raw = self.get_starttag_text()
        opening = [f"<{tag}"]
        for name, old in attrs:
            if name != ATTRIBUTE:
                opening.append(f' {name}="{escape(old)}"' if old is not None else f" {name}")
        if value is not None:
            opening.append(f' {ATTRIBUTE}="{escape(value)}"')
        opening.append("/>" if raw.endswith("/>") else ">")
        line, column = self.getpos()
        start = self.line_offsets[line - 1] + column
        self.edits.append((start, start + len(raw), "".join(opening)))

    handle_startendtag = handle_starttag


def inject(directory, sheets, rows):
    if not directory.is_dir():
        raise ValueError(f"{directory}: expected a directory of built HTML")
    by_sheet = defaultdict(lambda: defaultdict(list))
    for _, row in rows:
        link = {
            "text": row["decl"].removeprefix("New."),
            "href": f"{LEAN_BLOB}/grh/src/{quote(row['file'])}#L{row['line']}",
        }
        if row["match"] == "close":
            link["note"] = row["note"]
        by_sheet[row["sheet"]][row["label"]].append(link)

    # Final hooks also see carried-forward pages, where old links may remain.
    for sheet_id, sheet in sheets.items():
        page = directory / sheet.with_suffix(".html").name
        links = by_sheet.get(sheet_id, {})
        if not page.is_file():
            if links:
                print(f"lean-statements: warning: missing page {page}", file=sys.stderr)
            continue
        source = page.read_text(encoding="utf-8")
        if links or ATTRIBUTE in source:
            parsed = ItemLinks(source, links)
            for label in sorted(links.keys() - parsed.seen):
                print(f"lean-statements: warning: {page}: missing id {label}", file=sys.stderr)
            if parsed.edits:
                for start, end, opening in reversed(parsed.edits):
                    source = source[:start] + opening + source[end:]
                page.write_text(source, encoding="utf-8")
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_subparsers(dest="mode", required=True)
    modes.add_parser("check")
    modes.add_parser("inject").add_argument("directory", type=Path)
    args = parser.parse_args()
    sheets = {path.name.split("--", 1)[0]: path for path in sorted(ROOT.glob("*__workbook.tex"))}
    try:
        rows = list(read_rows())
        if args.mode == "check":
            return check(sheets, rows)
        return inject(args.directory, sheets, rows)
    except (OSError, ValueError) as error:
        print(f"lean-statements: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
