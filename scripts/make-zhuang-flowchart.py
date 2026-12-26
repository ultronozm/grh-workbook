#!/usr/bin/env python3
r"""Draw ERH Parts XVIII-XXII, after Zhuang's paper: the chain of statements, and the sheets.

Uses the drawing helpers of scripts/make-erh-flowchart.py, and is laid out
like scripts/make-artin-flowchart.py.

The upper band is the chain of statements, in two groups.  The first is
Part XVIII, in which Theorem T and the functional equation give RH, with
Part XXI, which proves Theorem T from Theorems L and U and from Theorem P,
and Part XXII, which proves Theorem U; Theorem L is proved in Part XXI.  The
statements quoted from the paper are Theorems P, D and D′ and the input M.
The second, in a
band of its own, is the excerpt from the proof of Theorem T with Theorem O,
on which the excerpt rests; the proof of Theorem O uses two lemmas of the
excerpt (ZH 9-10).  Each step is a group of chapters: arrows point from the
statements it assumes to those it proves.  Statements that no step proves
and that are not cited are dashed, and each box links to its statement.  A
dotted line, not an arrow, marks where the excerpt sits in the proof of
Theorem T: the proof of Theorem P uses the margin.

The lower band has the sheets of the five Parts: Parts XVIII and XXI in one
column, Parts XIX and XXII in one and Part XX in two.  A reference to an earlier sheet is a use; a reference to a later
one is a pointer ahead and is dropped, as are arrows implied by other
arrows.  Three exceptions, forced by the sheets: Part XIX cites Part XVIII
only to say what it is an excerpt of; ZH 12 uses the statement of Theorem
O from ZH 13, which comes later in the guide; and ZH 13 cites ZH 12 and
TEN 37-38 only to say where Theorem O is used.

Run from the workbook root.  The after hook exports zhuang-flowchart.org to
HTML.
"""
import argparse
import importlib.util
from html import escape
from pathlib import Path

from workbook_index import reference_targets, references, sheet_text
from workbook_index import chart_settings, read_zhuang_index, sheet_progress


def erh_map():
    path = Path(__file__).with_name("make-erh-flowchart.py")
    spec = importlib.util.spec_from_file_location("make_erh_flowchart", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


ERH = erh_map()
LH, PAD, LANE, MARGIN, GAP, WIDTH = ERH.LH, ERH.PAD, ERH.LANE, ERH.MARGIN, ERH.GAP, ERH.WIDTH
wrap, assign_lanes, svg_path = ERH.wrap, ERH.assign_lanes, ERH.svg_path

# The statements of the chain: home sheet, label there, text of the box.
# Statements are found at their homes, as in the ERH map.
SINK = "RH"
STATEMENTS = {
    "RH": ("20270120T010000", "thm:rh", "The Riemann hypothesis for ζ"),
    "T": ("20270120T010000", "thm:test",
          "Theorem T: the exceptional dilations have bounded logarithmic length"),
    "FE": ("20270120T070000", "fact:functional", "The functional equation of ζ"),
    "L": ("20270122T030000", "thm:lower",
          "Theorem L: a lower bound for the rate of some sector"),
    "U": ("20270122T030000", "thm:upper",
          "Theorem U: an upper bound for the rate of every sector"),
    "P": ("20270122T010000", "thm:prices",
          "Theorem P: prices over ℚ, at primes and over 𝔽₂"),
    "D": ("20270122T030000", "thm:table", "Theorem D: the table of integers"),
    "DP": ("20270122T120000", "thm:tags",
           "Theorem D′: tags of the outputs of the table"),
    "IM": ("20270122T020000", "sec:m", "The input M: rows and taps"),
    "M": ("20270120T120000", "prop:margin", "A margin 1/D between the pairings of four sites"),
    "CL": ("20270120T106000", "thm:closure", "Closure rules of the comparison"),
    "FL": ("20270120T103000", "lem:finite-lift", "Integer division in several coordinates"),
    "RP": ("20270120T106000", "lem:repeat",
           "Repeated tests: passing tests for blocks give a test for their product"),
    "O": ("20270121T010000", "thm:obstruction",
          "Theorem O: few side tables do not determine the crossing count"),
    "MUL": ("20270121T010000", "prop:multiples",
            "One passing length gives all its multiples"),
    "REP": ("20270121T060000", "lem:replacement", "Replacement in a disk"),
    "PAR": ("20270121T090000", "lem:partition", "A partition with a unique certificate"),
    "COM": ("20270121T100000", "lem:compression", "Compression of a product of panels"),
    "ADR": ("20270121T140000", "prop:addresses",
            "A host count approximated by a count with permitted addresses"),
    "HOST": ("20270121T180000", "lem:host", "A count with permissions read from the input"),
}
# Each step: its caption, the statements it assumes, the statements it
# proves.  A step that assumes no statement of the chain has its caption
# below its target.
STEPS = (
    ("ZH 1–7", ("T", "FE"), ("RH",)),
    ("ZH 33", ("L", "U", "P"), ("T",)),
    ("ZH 34–35", ("D", "IM", "P"), ("L",)),
    ("ZH 36–44", ("D", "IM", "P", "DP"), ("U",)),
    ("ZH 11–12", ("O", "CL"), ("M",)),
    ("ZH 30", ("MUL", "ADR", "HOST"), ("O",)),
    ("ZH 13", ("RP",), ("MUL",)),
    ("ZH 24–27", ("COM", "PAR"), ("ADR",)),
    ("ZH 28–29", (), ("HOST",)),
    ("ZH 21–23", ("REP", "PAR"), ("COM",)),
    ("ZH 18–20", (), ("PAR",)),
    ("ZH 14–17", ("FL",), ("REP",)),
    ("ZH 10", ("FL",), ("RP", "CL")),
    ("ZH 9", (), ("FL",)),
)
# The functional equation is a cited Fact (ZH 7).  The statements quoted
# from [Z] without proof (Theorems P, D and D′ and the input M, part of which
# Part IV proves) are dashed.
CITED = {"FE"}
PROVED = {s for _, _, proves in STEPS for s in proves} | CITED
# Rows of statements, top to bottom, at columns of a grid of seven (None:
# centered).  The rows from DETACHED on form the second group.
ROWS = (
    (("RH", None),),
    (("T", 1.5), ("FE", 4.5)),
    (("L", .5), ("U", 2)),
    (("D", 0), ("IM", 1), ("DP", 2), ("P", 3.5)),
    (("M", None),),
    (("O", 2), ("CL", 5)),
    (("ADR", .5), ("HOST", 2.5), ("MUL", 4)),
    (("COM", .5), ("RP", 5.5)),
    (("REP", 0), ("PAR", 2)),
    (("FL", 3),),
)
DETACHED = 4
DETACHED_TITLE = "An excerpt from the proof of Theorem T, and the proof of Theorem O"
# The dotted line from the excerpt to the statement whose proof contains it.
EXCERPT = ("M", "P",
           "the proof of Theorem P (not on the sheets) uses the margin")
GRID = 7
STATEMENT_GAP = 16
ROW_GAP = 46

# Parts sharing a column, top to bottom; a Part may be split in columns.
COLUMNS = (("XVIII", "XXI"), ("XIX", "XXII"), ("XX",))
SPLIT = {"XX": 2}
HEADINGS = {}
# Uses read from the sheets that are not drawn: (citing Part, cited Part).
# The excerpt cites Part XVIII to say what it is an excerpt of.
IGNORED = {("XIX", "XVIII")}
# Uses between single sheets that are not drawn: ZH 13 cites ZH 12 only to
# say where Theorem O is used.
IGNORED_SHEETS = {("20270121T010000", "20270120T120000")}
# Uses of a later sheet that are drawn: (citing sheet, cited sheet).
# ZH 12 uses the statement of Theorem O from ZH 13.
AHEAD = {("20270120T120000", "20270121T010000")}


# ---------------------------------------------------------------- data

def find_statements(sheets):
    """The home sheet of each statement, checking its label there."""
    found = {}
    for key, (home, label, text) in STATEMENTS.items():
        src = sheet_text(sheets[home].stem + ".tex")
        if f"\\label{{{label}}}" not in src:
            raise ValueError(f"{key}: no {label} in {sheets[home].num}")
        found[key] = home, text, label
    return found


def read_uses(sheets):
    """Uses between sheets: references to earlier sheets of the guide,
    without IGNORED and IGNORED_SHEETS and with AHEAD."""
    rank = {i: k for k, i in enumerate(sheets)}
    uses = {}
    for i, s in sheets.items():
        path = s.stem + ".tex"
        src = sheet_text(path)
        targets = reference_targets(path, src)
        cited = {targets[key] for key in references(src)} & sheets.keys()
        uses[i] = {j for j in cited - {i}
                   if (s.part, sheets[j].part) not in IGNORED
                   and (i, j) not in IGNORED_SHEETS
                   and (rank[j] < rank[i] or (i, j) in AHEAD)}
    return uses


def reduce_uses(sheets, uses):
    """Arrows u -> v for v citing u, without those implied by others."""
    before = {}

    def earlier(v, path=()):
        if v in path:
            raise ValueError("cycle of uses through " + sheets[v].num)
        if v not in before:
            before[v] = set().union(*({u} | earlier(u, path + (v,)) for u in uses[v]))
        return before[v]

    for v in sheets:
        earlier(v)
    return [(u, v) for v in sheets for u in sorted(uses[v])
            if not any(u in before[w] for w in uses[v] if w != u)]


# ---------------------------------------------------------------- layout

def crosses(pts, box, skip):
    """The first box other than those in skip that the polyline meets."""
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        for key, (x, y, w, h) in box.items():
            if key not in skip and (min(x0, x1) < x + w and x < max(x0, x1)
                                    and min(y0, y1) < y + h and y < max(y0, y1)):
                return key
    return None


def chain_layout(found):
    """Place the rows on the grid, the second group in a band of its own;
    check that no line crosses a box."""
    w = (WIDTH - 2 * MARGIN - (GRID - 1) * STATEMENT_GAP) / GRID
    box, lines = {}, {}
    y = MARGIN
    bands = []
    for r, row in enumerate(ROWS):
        if r == DETACHED:
            # Close the first band; open the second, with its title.
            bands.append((1, y - ROW_GAP + MARGIN - 18))
            top = y - ROW_GAP + MARGIN + ROW_GAP / 2
            bands.append((top, None))
            y = top + 21 + LH + 4
        width = {key: WIDTH * .40 if c is None else w for key, c in row}
        for key, _ in row:
            lines[key] = wrap(found[key][1], width[key] - 2 * PAD)
        h = max(len(lines[key]) + 1 for key, _ in row) * LH + 15
        for key, c in row:
            x = WIDTH / 2 if c is None else MARGIN + w / 2 + c * (w + STATEMENT_GAP)
            box[key] = x - width[key] / 2, y, width[key], h
        y += h + ROW_GAP
    bottom = y - ROW_GAP
    paths, captions = {}, {}
    for part, inputs, proves in STEPS:
        if inputs:
            ERH.bus_paths(part, inputs, proves, box, paths, captions)
        else:
            x, y, w, h = box[proves[0]]
            captions[part] = x + 4, y + h + 15
            bottom = max(bottom, y + h + 15)
    top = bands[1][0]
    bands[1] = top, bottom + MARGIN - 18 - top
    for (i, t), pts in paths.items():
        hit = crosses(pts, box, (i, t))
        if hit:
            raise ValueError(f"arrow {i} -> {t} crosses {hit}")

    # The dotted line: up from the excerpt's statement, across the gap
    # between the bands, and into the bottom of the statement it serves.
    low, high, text = EXCERPT
    lx, ly, lw, _ = box[low]
    hx, hy, hw, hh = box[high]
    level = (bands[0][1] + 1 + top) / 2
    dotted = [(lx + lw / 2, ly), (lx + lw / 2, level), (hx + hw / 2, level),
              (hx + hw / 2, hy + hh)]
    hit = crosses(dotted, box, (low, high))
    if hit:
        raise ValueError(f"the dotted line crosses {hit}")
    note = max(lx + lw / 2, hx + hw / 2) + 8, level + 4, text
    return box, lines, paths, captions, bands, dotted, note, bottom


def heading(part, titles):
    return HEADINGS.get(part, f"Part {part}. {titles.get(part, '')}")


def sheet_layout(sheets, titles, edges, top):
    """Stack the sheets in columns; local arrows run down the right margin
    of a column and others through the gutters between columns."""
    columns, col, clusters = [], {}, []
    for group in COLUMNS:
        width = max(SPLIT.get(p, 1) for p in group)
        start = len(columns)
        columns.extend([] for _ in range(width))
        for part in group:
            ids = [i for i, s in sheets.items() if s.part == part]
            k = SPLIT.get(part, 1)
            per = -(-len(ids) // k)
            for j, i in enumerate(ids):
                col[i] = start + j // per
                columns[col[i]].append(i)
    ncols = len(columns)
    bw = (WIDTH - 2 * MARGIN - (ncols - 1) * GAP) / ncols
    rank = {i: k for ids in columns for k, i in enumerate(ids)}

    def left(c):
        return MARGIN + (bw + GAP) * c

    def gutter_x(g):
        if g == 0:
            return MARGIN / 2
        if g == ncols:
            return WIDTH - MARGIN / 2
        return left(g - 1) + bw + GAP / 2

    adjacent, local, gutters, bridged = [], {}, {}, []
    ports = {}

    def port(i, side, e):
        ports.setdefault((i, side), []).append(e)

    for e in edges:
        u, v = e
        c, d = col[u], col[v]
        if c == d and sheets[u].part == sheets[v].part:
            if abs(rank[u] - rank[v]) == 1:
                adjacent.append(e)
            else:
                local.setdefault(c, {})[e] = sorted((rank[u], rank[v]))
                port(u, True, e)
                port(v, True, e)
        elif c == d:
            gutters.setdefault(c + 1, {})[e] = (u, v)
            port(u, True, e)
            port(v, True, e)
        elif abs(c - d) == 1:
            gutters.setdefault(max(c, d), {})[e] = (u, v)
            port(u, d > c, e)
            port(v, c > d, e)
        else:
            bridged.append(e)
            gutters.setdefault(c + (d > c), {})[e] = (u,)
            gutters.setdefault(d + (c > d), {})[e] = (v,)
            port(u, d > c, e)
            port(v, c > d, e)

    box, lines, track = {}, {}, {}
    lane_count = {c: assign_lanes(local.get(c, {})) for c in range(ncols)}
    y0 = top + 12 + len(bridged) * LANE
    bridge_y = {e: top + 6 + k * LANE for k, e in enumerate(bridged)}

    def place(i, x, y, w):
        s = sheets[i]
        lines[i] = wrap(f"{s.num}. {s.title}", w - 2 * PAD)
        count = max(len(ports.get((i, side), [])) for side in (False, True))
        h = max(len(lines[i]) * LH + 15, count * 11 + 10)
        box[i] = x, y, w, h
        return y + h

    c0 = 0
    for group in COLUMNS:
        width = max(SPLIT.get(p, 1) for p in group)
        y = y0
        for part in group:
            x = left(c0)
            span = bw * width + GAP * (width - 1)
            title = wrap(heading(part, titles), span - 2 * PAD)
            start = y
            y += LH * len(title) + 2 * PAD
            ends = []
            for c in range(c0, c0 + width):
                ids = [i for i in columns[c] if sheets[i].part == part]
                if not ids:
                    continue
                lanes, count = lane_count[c]
                margin = PAD + count * LANE
                cx = left(c)
                for e, lane in lanes.items():
                    if sheets[e[0]].part == part:
                        for i in e:
                            track[e, i] = cx + bw - PAD - lane * LANE
                yc = y
                for i in ids:
                    yc = place(i, cx + PAD, yc, bw - PAD - margin) + 15
                ends.append(yc - 15 + PAD)
            y = max(ends)
            clusters.append((title, x, start, span, y - start))
            y += 24
        c0 += width
    bottom = max(y + h for _, _, y, _, h in clusters)

    def middle(i):
        return box[i][1] + box[i][3] / 2

    for g, group in gutters.items():
        intervals = {}
        for e, nodes in group.items():
            low = min(box[i][1] for i in nodes)
            high = max(box[i][1] + box[i][3] for i in nodes)
            if e in bridge_y:
                low = bridge_y[e]
            intervals[e] = low, high
        lanes, count = assign_lanes(intervals)
        span = MARGIN if g in (0, ncols) else GAP
        spacing = min(LANE, (span - 8) / count)
        for e, lane in lanes.items():
            for i in group[e]:
                track[e, i] = gutter_x(g) + (lane - (count - 1) / 2) * spacing

    points = {}
    for (i, side), group in ports.items():
        x, y, w, h = box[i]
        px = x + w if side else x

        def port_order(e):
            other = e[1] if e[0] == i else e[0]
            up = bridge_y.get(e, middle(other)) < middle(i)
            distance = abs(track[e, i] - px)
            return (0, distance) if up else (1, -distance)

        for j, e in enumerate(sorted(group, key=port_order)):
            points[e, i] = px, middle(i) + (j - (len(group) - 1) / 2) * 11

    paths = {}
    for e in edges:
        u, v = e
        if e in adjacent:
            x, y, w, h = box[u]
            _, vy, _, vh = box[v]
            paths[e] = [(x + w / 2, y + h), (x + w / 2, vy)]
            continue
        p, q = points[e, u], points[e, v]
        a, b = track[e, u], track[e, v]
        route = [p, (a, p[1])]
        if e in bridge_y:
            route += [(a, bridge_y[e]), (b, bridge_y[e])]
        paths[e] = route + [(b, q[1]), q]
    return box, lines, clusters, paths, bottom


# ---------------------------------------------------------------- SVG

STYLE = ERH.STYLE + ERH.CHAIN_STYLE + """
.fc .excerpt { fill: none; stroke: var(--grey, #667585); stroke-width: 1.5;
  stroke-dasharray: 1.5 4; stroke-linecap: round; }
.fc .note { font-style: italic; fill: var(--muted, #52606d); }
"""


def render_svg(sheets, titles, found, edges):
    sid = {key: ERH.statement_id(key) for key in STATEMENTS}
    cbox, clines, cpaths, captions, bands, dotted, note, chain_bottom = chain_layout(found)
    top = chain_bottom + MARGIN
    box, lines, clusters, paths, bottom = sheet_layout(sheets, titles, edges, top + 6)
    height = bottom + MARGIN
    out = [f'<svg class="fc" xmlns="http://www.w3.org/2000/svg" '
           f'viewBox="0 0 {WIDTH} {height:.0f}" width="{WIDTH}" height="{height:.0f}" '
           'aria-label="The chain of statements and the sheets">',
           '<title>The chain of statements and the sheets</title>', '<defs>']
    for k in ("tree", "dep", "main"):
        out.append(f'<marker id="ah-{k}" viewBox="0 0 10 10" refX="9" refY="5" '
                   'markerWidth="7" markerHeight="7" orient="auto">'
                   '<path d="M0,1 L10,5 L0,9 z"/></marker>')
    out.append(f'</defs><style>{STYLE}</style>')
    for y, h in bands:
        out.append(f'<rect class="band" x="1" y="{y:.1f}" width="{WIDTH - 2}" '
                   f'height="{h:.1f}" rx="10"/>')
    # The title sits on the left, clear of the dotted line.
    out.append(f'<text class="band-title" x="{MARGIN}" y="{bands[1][0] + 21:.1f}">'
               f'{escape(DETACHED_TITLE)}</text>')
    out.append(f'<rect class="band" x="1" y="{top:.1f}" width="{WIDTH - 2}" '
               f'height="{bottom - top + MARGIN - 18:.1f}" rx="10"/>')

    # The chain of statements.
    out.append(f'<path class="excerpt" d="{svg_path(dotted)}">'
               f'<title>{escape(EXCERPT[2])}</title></path>')
    x, y, text = note
    out.append(f'<text class="note" x="{x:.1f}" y="{y:.1f}">{escape(text)}</text>')

    def node(key):
        home, name, label = found[key]
        s = sheets[home]
        cls = "n sink" if key == SINK else "n" if key in PROVED else "n pending"
        return cls, f"{s.stem}.html#{label}", f"{name}, {s.num}", s.num, key != SINK

    out += ERH.render_chain(cbox, clines, cpaths, captions, sid, node, caption=str)

    # The sheets.
    headings = []
    for title, x, y, w, h in clusters:
        out.append(f'<g class="cl"><rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" '
                   f'height="{h:.1f}" rx="8"/></g>')
        for j, t in enumerate(title):
            headings.append(f'<g class="cl"><text x="{x + PAD:.1f}" y="{y + 21 + j * LH:.1f}">'
                            f'{escape(t)}</text></g>')
    for (u, v) in edges:
        k = "tree" if sheets[u].part == sheets[v].part else "dep"
        out.append(f'<path class="e {k}" data-u="{u}" data-v="{v}" '
                   f'd="{svg_path(paths[u, v])}" marker-end="url(#ah-{k})">'
                   f'<title>{sheets[u].num} → {sheets[v].num}</title></path>')
    out += headings
    heads = {next(i for i, s in sheets.items() if s.part == p) for p in titles}
    for i, s in sheets.items():
        x, y, w, h = box[i]
        cls = "n head" if i in heads else "n"
        link = f' href="{escape(s.stem)}.html"' + sheet_progress(s.stem + ".html")
        out.append(f'<a class="{cls}" data-id="{i}"{link}>'
                   f'<title>{s.num}. {escape(s.title)}</title>'
                   f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h}" rx="5"/>')
        ty = y + (h - len(lines[i]) * LH) / 2 + 12.5
        for j, line in enumerate(lines[i]):
            body = escape(line)
            if j == 0:
                body = f'<tspan class="num">{s.num}.</tspan>{body[len(s.num) + 1:]}'
            out.append(f'<text x="{x + PAD:.1f}" y="{ty + j * LH:.1f}">{body}</text>')
        out.append('</a>')
    out.append(f'<script>//<![CDATA[{ERH.SCRIPT}//]]></script>')
    out.append('</svg>')
    return "\n".join(out)


def render_page(svg):
    return f"""# Generated by scripts/make-zhuang-flowchart.py
#+TITLE: Map of ERH Parts XVIII–XXII
#+OPTIONS: toc:nil num:nil author:nil date:nil
#+HTML_HEAD: <script type="application/json" id="tex-site-config">{chart_settings()}</script>
#+HTML_HEAD: <script src="tex-site/exercises/exercises.js" defer></script>

[[file:erh.html#erh-part-xviii][Contents]]

#+BEGIN_EXPORT html
<figure class="fc-fig erh-map zhuang-map" tabindex="0">
{svg}
<figcaption>In the upper band, arrows point from the statements that a group
of chapters assumes to the statements it proves.  Theorem T, the statement
Part XVIII assumes, is Theorem 2 of Zhuang's paper.  Part XXI proves it from
Theorems L and U and Theorem P; it proves Theorem L from Theorems D and P and
the input M, and Part XXII proves Theorem U from these three and
Theorem D′.  The statements in dashed boxes are quoted from the paper without
proof: Theorems P, D and D′ and the input M, part of which is proved in
Part IV.  The lower group is an
excerpt from the proof of Theorem T, which ends at the margin on four sites,
together with the proof of Theorem O, on which the excerpt rests and which
uses two lemmas of the excerpt; the dotted line marks where the excerpt sits,
not a deduction: the proof of Theorem P, which is not on the sheets, uses the
margin.  A group of chapters that assumes no statement of the chain is
named below the statement it proves.  The functional equation of ζ is cited.
In the lower band, arrows
point from a sheet to a later sheet that cites it, omitting those implied by
other arrows.  Hover over a box or focus it to highlight its arrows.</figcaption>
</figure>
#+END_EXPORT
"""


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--outdir", type=Path, default=Path("."))
    args = parser.parse_args()
    sheets, titles = read_zhuang_index()
    found = find_statements(sheets)
    edges = reduce_uses(sheets, read_uses(sheets))
    svg = render_svg(sheets, titles, found, edges)
    (args.outdir / "zhuang-flowchart.svg").write_text(svg + "\n", encoding="utf-8")
    (args.outdir / "zhuang-flowchart.org").write_text(render_page(svg), encoding="utf-8")


if __name__ == "__main__":
    main()
