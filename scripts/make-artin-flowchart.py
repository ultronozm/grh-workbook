#!/usr/bin/env python3
r"""Draw the Artin proof: the chain of statements, and the sheets.

Uses the drawing helpers of scripts/make-erh-flowchart.py.

The upper band is the chain of statements.  Each step is a group of
chapters: arrows point from the statements it assumes to those it proves.
Statements that no step proves and that are not cited from the literature
are dashed, and each box links to its statement.

The lower band has the sheets of the guide grouped by Part.  A
reference to an earlier sheet is a use; a reference to a later one is a
pointer ahead and is dropped, as are arrows implied by other arrows.

Run from the workbook root.  The after hook exports artin-flowchart.org to
HTML.
"""
import argparse
import importlib.util
from html import escape
from pathlib import Path
import re

from workbook_index import ARTIN_GUIDE, chart_settings, read_artin_index, sheet_text


def area_map():
    path = Path(__file__).with_name("make-area-flowchart.py")
    spec = importlib.util.spec_from_file_location("make_area_flowchart", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


AREA = area_map()
ERH = AREA.ERH

# Sheet labels and captions of the statements proved or assumed in each step.
STATEMENTS = {
    "A": ("thm:artin", "Artin's conjecture"),
    "D": ("thm:dedekind", "Dedekind's conjecture and Brauer's question"),
    "R": ("thm:erh", "Theorem R (ERH)"),
    "P": ("thm:sign", "Theorem P (positivity)"),
    "M": ("thm:meromorphy", "Theorem M (meromorphy)"),
    "CS": ("thm:CS", "The Castelnuovo–Severi inequality for primes"),
    "FC": ("thm:exists", "A filtration cone exists: laws K1–K24 and the cited statements"),
}
STEPS = (
    ("ART 1", ("R", "P", "M"), ("A", "D")),
    ("ART 2–5", ("CS",), ("R", "P")),
    ("ART 7–24", ("FC",), ("CS",)),
)


def find_statements(sheets):
    """A statement's home names it.  Ignore later recalls of the statement."""
    found = {}
    for key, (label, text) in STATEMENTS.items():
        pattern = re.compile(r"\\begin\{\w+\}(?:\[([^]]*)\])?\s*\\label\{"
                             + re.escape(label) + r"\}")
        homes = [i for i, sheet in sheets.items()
                 for name in pattern.findall(sheet_text(sheet.stem + ".tex"))
                 if "recalled" not in name]
        if len(homes) != 1:
            raise ValueError(f"{label}: stated in {len(homes)} sheets")
        found[key] = homes[0], text, label
    return found


def chain_band(sheets, found, width):
    """Align the two inputs below the pair of theorems they serve."""
    center = width / 2
    rows = (
        (("A", -192, 360), ("D", 192, 360)),
        (("R", -260, 236), ("P", 0, 236), ("M", 260, 236)),
        (("CS", -130, 406),),
        (("FC", -130, 406),),
    )
    box, lines = {}, {}
    y = AREA.MARGIN
    gap = 64
    for row in rows:
        for key, offset, w in row:
            lines[key] = ERH.wrap(found[key][1], 204 if key == "D" else w - 42)
        h = max(len(lines[key]) for key, _, _ in row) * ERH.LH + 38
        for key, offset, w in row:
            box[key] = (center + offset - w / 2, y, w, h)
        y += h + gap
    paths, captions = {}, {}
    for step, inputs, targets in STEPS:
        ERH.bus_paths(step, inputs, targets, box, paths, captions)
        x, cy = captions[step]
        captions[step] = x + 7, cy

    def node(key):
        home, text, label = found[key]
        sheet = sheets[home]
        sink = key in ("A", "D")
        cls = "n sink" if sink else "n pending" if key == "FC" else "n"
        sub = f"Theorem {key}, {sheet.num}" if sink else sheet.num
        return cls, f"{sheet.stem}.html#{label}", f"{text}, {sub}", sub, not sink

    sid = {key: ERH.statement_id(key) for key in found}
    body = ERH.render_chain(box, lines, paths, {}, sid, node)
    pages = {s.num: s.stem + ".html" for s in sheets.values()}
    for step, (x, cy) in captions.items():
        href = pages[step.split("–")[0]]
        body.append(f'<a href="{escape(href)}"><text class="label" x="{x}" y="{cy}">'
                    f'{step}</text></a>')
    return width, y - gap + AREA.MARGIN, body


def render_svg(sheets, titles, found, edges):
    links = AREA.part_links(ARTIN_GUIDE, "artin", titles)
    band = AREA.sheet_band(sheets, titles, edges, links,
                           groups=[("I",), ("II",), ("III", "IV")], split={"II": 2})
    chain = chain_band(sheets, found, band[0])
    return AREA.svg("The chain of statements and the sheets", [chain, band],
                    ("dep", "tree", "main"))


# The deferred list under the Map: what Theorem FC asserts (laws and cited
# statements), kept in an Org file beside this script.
FC_TABLES = Path(__file__).with_name("artin-fc-tables.org").read_text(encoding="utf-8")


def linked_tables(sheets):
    """Link the Home columns and their statement labels without changing the text."""
    pages = {s.num: s.stem + ".html" for s in sheets.values()}

    def link_row(row):
        def link(match):
            nonlocal page
            if match[1]:
                page = pages[match[1]]
                return f"[[file:{page}][{match[1]}]]"
            return f"[[file:{page}#{match[2]}][={match[2]}=]]"

        page = None
        return re.sub(r"(ART \d+)|=([\w:-]+:[\w-]+)=", link, row)

    return "\n".join(link_row(row) for row in FC_TABLES.split("\n"))


def render_page(svg, sheets):
    return f"""# Generated by scripts/make-artin-flowchart.py
#+TITLE: Artin map
#+OPTIONS: toc:nil num:nil author:nil date:nil
#+HTML_HEAD: <script type="application/json" id="tex-site-config">{chart_settings()}</script>
#+HTML_HEAD: <script src="tex-site/exercises/exercises.js" defer></script>
#+HTML_HEAD: <style>table {{ overflow-wrap: anywhere; }}</style>

[[file:artin.html][Contents]]

#+BEGIN_EXPORT html
<figure class="fc-fig erh-map artin-map" tabindex="0">
{svg}
<figcaption>The upper band shows the proof in Parts I and II.  Arrows point from the
statements that a group of chapters assumes to the statements it proves.
Part II quotes the existence of a filtration cone (the dashed box) from the
Lean formalization.  The tables below list what the theorem asserts.
Theorem M rests on cited theorems of Hecke, Artin and Brauer.  In the lower
band, arrows point from a sheet to a later sheet that cites it, omitting those
implied by other arrows.  Hover over a box or focus it to highlight its
arrows.</figcaption>
</figure>
#+END_EXPORT
""" + linked_tables(sheets)


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--outdir", type=Path, default=Path("."))
    args = parser.parse_args()
    sheets, titles = read_artin_index()
    for sheet in sheets.values():
        sheet.title = AREA.plain(sheet.title)
    found = find_statements(sheets)
    edges = AREA.reduce_uses(sheets, AREA.read_uses(sheets))
    svg = render_svg(sheets, titles, found, edges)
    (args.outdir / "artin-flowchart.svg").write_text(svg + "\n", encoding="utf-8")
    (args.outdir / "artin-flowchart.org").write_text(render_page(svg, sheets), encoding="utf-8")


if __name__ == "__main__":
    main()
