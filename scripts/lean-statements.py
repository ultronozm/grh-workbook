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
REMARK_ID = "lean-remark"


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
    def source(path):
        return re.sub(r"\\.|%[^\n]*", lambda match: "" if match[0].startswith("%") else match[0],
                      path.read_text(encoding="utf-8"))

    @lru_cache(maxsize=None)
    def labels(path):
        return set(re.findall(r"\\label\s*\{([^{}\n]+)\}|\\.", source(path))) - {""}

    @lru_cache(maxsize=None)
    def remarks(path):
        return re.findall(r"\\begin\{leanremark\}(.*?)\\end\{leanremark\}", source(path), re.DOTALL)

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
        name = row["decl"].rsplit(".", 1)[-1]
        if row["match"] not in ("exact", "close"):
            errors.append(f"{where}: invalid match {row['match']!r}")
        elif row["match"] == "close":
            if not row["note"].strip():
                errors.append(f"{where}: close match needs a note")
            # Some linked names use inline math for characters pdfLaTeX cannot print in URLs.
            tex_name = name.replace("₀", r"}\(_0\)\nolinkurl{").replace("β", r"}\(\beta\)\nolinkurl{")
            if sheet is not None and (not name or not any(
                    name in remark or tex_name in remark for remark in remarks(sheet))):
                errors.append(f"{where}: {sheet.name}: {name!r} missing from leanremark")
        if not re.fullmatch(r"[1-9][0-9]*", row["line"]):
            errors.append(f"{where}: invalid line {row['line']!r}")
        elif have_clone:
            line = int(row["line"])
            lines = source_lines(row["file"])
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

    def __init__(self, source, links, needs_remark):
        super().__init__()
        self.links = links
        self.seen = set()
        self.edits = []
        self.remarks = []
        self.line_offsets = [0]
        self.line_offsets.extend(match.end() for match in re.finditer("\n", source))
        self.feed(source)
        self.close()
        for index, (tag, attrs, start, raw, changes) in enumerate(self.remarks):
            if needs_remark and index == len(self.remarks) - 1:
                changes["id"] = REMARK_ID
            elif dict(attrs).get("id") == REMARK_ID:
                changes["id"] = None
            self.edit_tag(tag, attrs, start, raw, changes)

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        label = attributes.get("id")
        links = self.links.get(label)
        changes = {}
        if links:
            self.seen.add(label)
            data = {"label": "Lean", "links": links}
            changes[ATTRIBUTE] = json.dumps(data, ensure_ascii=False)
        elif ATTRIBUTE in attributes:
            changes[ATTRIBUTE] = None

        line, column = self.getpos()
        start = self.line_offsets[line - 1] + column
        raw = self.get_starttag_text()
        if tag == "div" and "leanremark" in (attributes.get("class") or "").split():
            self.remarks.append((tag, attrs, start, raw, changes))
        elif changes:
            self.edit_tag(tag, attrs, start, raw, changes)

    handle_startendtag = handle_starttag

    def edit_tag(self, tag, attrs, start, raw, changes):
        attributes = dict(attrs)
        if all(attributes.get(name) == value for name, value in changes.items()):
            return
        attributes.update(changes)
        opening = [f"<{tag}"]
        for name, value in attributes.items():
            if value is not None:
                opening.append(f' {name}="{escape(value)}"')
            elif name not in changes:
                opening.append(f" {name}")
        opening.append("/>" if raw.endswith("/>") else ">")
        self.edits.append((start, start + len(raw), "".join(opening)))


def inject(directory, sheets, rows):
    if not directory.is_dir():
        raise ValueError(f"{directory}: expected a directory of built HTML")
    by_sheet = defaultdict(lambda: defaultdict(list))
    close_sheets = set()
    for _, row in rows:
        link = {
            "text": row["decl"].removeprefix("New."),
            "href": f"{LEAN_BLOB}/grh/src/{quote(row['file'])}#L{row['line']}",
        }
        if row["match"] == "close":
            link.update(mark="≈", markHref=f"#{REMARK_ID}", markLabel="Related Lean statement; see the chapter's Lean remark")
            close_sheets.add(row["sheet"])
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
        if links or ATTRIBUTE in source or REMARK_ID in source:
            needs_remark = sheet_id in close_sheets
            parsed = ItemLinks(source, links, needs_remark)
            if needs_remark and not parsed.remarks:
                print(f"lean-statements: warning: {page}: missing div.leanremark", file=sys.stderr)
            for label in sorted(links.keys() - parsed.seen):
                print(f"lean-statements: warning: {page}: missing id {label}", file=sys.stderr)
            if parsed.edits:
                for start, end, opening in sorted(parsed.edits, reverse=True):
                    source = source[:start] + opening + source[end:]
                page.write_text(source, encoding="utf-8")
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_subparsers(dest="mode", required=True)
    modes.add_parser("check")
    modes.add_parser("inject").add_argument("directory", type=Path)
    args = parser.parse_args()
    guide = (ROOT / "20261125T012000--grh-workbook__guide.org").read_text(encoding="utf-8")
    sheets = {stem[:15]: ROOT / (stem + ".tex") for stem in
              re.findall(r"^[- ]*\[\[file:([^/\]]+__workbook)\.html\]", guide, re.M)}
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
