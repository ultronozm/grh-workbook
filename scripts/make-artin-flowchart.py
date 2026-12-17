#!/usr/bin/env python3
r"""Draw the Artin proof: the chain of statements, and the sheets.

Uses the drawing helpers of scripts/make-erh-flowchart.py.

The upper band is the chain of statements.  Each step is one Part: arrows
point from the statements the Part assumes to those it proves.  Statements
the sheets do not prove are dashed, and each box links to its statement.
Parts V and VI prove statements of several rows from statements of several
rows: the arrows of each run along a bus above its own row, reached through
the side margins.

The lower band has the sheets of the guide, in columns (Parts I-III in one,
Part IV in two).  A reference to an earlier sheet is a use; a reference to a later one
is a pointer ahead and is dropped, as are arrows implied by other arrows.

Run from the workbook root.  The after hook exports artin-flowchart.org to
HTML.
"""
import argparse
import importlib.util
from html import escape
from pathlib import Path
import re

from workbook_index import reference_targets, references, sheet_text
from workbook_index import chart_settings, read_artin_index, sheet_progress


def erh_map():
    path = Path(__file__).with_name("make-erh-flowchart.py")
    spec = importlib.util.spec_from_file_location("make_erh_flowchart", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


ERH = erh_map()
LH, PAD, LANE, MARGIN, GAP, WIDTH = ERH.LH, ERH.PAD, ERH.LANE, ERH.MARGIN, ERH.GAP, ERH.WIDTH
wrap, assign_lanes, svg_path = ERH.wrap, ERH.assign_lanes, ERH.svg_path

# The statements of the chain: a label, and a suffix naming a part of it.
SINK = "A, D"
STATEMENTS = {
    SINK: ("thm:artin", ""),
    "I": ("thm:I", ""),
    "W": ("prop:W", ""), "S": ("thm:S", ""), "C": ("thm:C", ""),
    "B": ("thm:B", ""), "G": ("prop:G", ""), "J": ("prop:J", ""),
    "T": ("thm:T", ""), "L": ("thm:L", ""), "Q": ("thm:Q", ""),
    "F12": ("prop:F", " (F1, F2)"), "F3": ("prop:F", " (F3)"),
    "U": ("prop:U", ""),
    "X458": ("prop:X", " (X4, X5, X8)"), "X-model": ("prop:X", " (X1–X3, X6, X7)"),
    "Est": ("prop:Est", ""), "model": ("def:heights", ""),
    "Y(A)": ("prop:Y", "(A)"), "Y(B)": ("prop:Y", "(B)"),
    "U+": ("prop:U-plus", ""), "N": ("prop:N", ""), "V": ("thm:V", ""),
    "M": ("thm:M", ""), "Z": ("thm:Z", ""), "lift-top": ("lem:lift-top", ""),
}
SINK_TEXT = "Artin's holomorphy conjecture and Dedekind's conjecture"
# Boxes named otherwise than by their statement.
NAMES = {"model": "Heights, sites, a renaming and own places"}
SINK_SUB = "Theorems A and D"
# Each step: the Part, the statements it assumes, the statements it proves.
STEPS = (
    ("I", ("ERH", "I"), (SINK,)),
    ("II", ("S", "W", "C", "B", "G", "J"), ("I",)),
    ("III", ("T", "L", "Q", "F12", "U"), ("B",)),
    ("IV", ("Y(A)", "Y(B)", "U+", "N", "V", "M", "Z", "lift-top"), ("L", "Q")),
    ("V", ("S", "Y(A)", "Y(B)", "X458", "X-model", "F3"), ("U", "F12", "U+", "N", "lift-top")),
    ("VI", ("Y(A)", "U+", "N", "X-model", "Est", "model"), ("J", "T", "Y(B)", "V", "X458", "F3")),
)
# The rows of boxes: each step's inputs not already placed.
ROWS = ((SINK,), *(tuple(i for i in inputs
                         if i not in {j for _, earlier, _ in STEPS[:k] for j in earlier})
                   for k, (_, inputs, _) in enumerate(STEPS)))
PROVED = {s for _, _, proves in STEPS for s in proves}
# Steps whose inputs and targets are spread over several rows (see wrap_paths).
WRAPPED = ("V", "VI")

# Parts sharing a column, top to bottom; a Part may be split in columns.
COLUMNS = (("I", "II", "III"), ("IV",), ("V",), ("VI",))
SPLIT = {"IV": 2}


# ---------------------------------------------------------------- data

def statement_name(kind, name):
    name = re.sub(r"\\\(\^\{\+\}\\\)", "\u207a", name)
    name = re.sub(r"\\[()]", "", name)
    return f"{kind.capitalize()} {name}".strip()


def find_statements(sheets):
    """The sheet stating each statement of the chain, and its name there."""
    found = {}
    for key, (label, suffix) in STATEMENTS.items():
        pattern = re.compile(r"\\begin\{(\w+)\}(?:\[([^]]*)\])?\s*\\label\{"
                             + re.escape(label) + r"\}")
        homes = []
        for i, s in sheets.items():
            for kind, name in pattern.findall(sheet_text(s.stem + ".tex")):
                # A statement's home names it; a sheet proving it again does not.
                if "recalled" not in name and (name or key in NAMES):
                    homes.append((i, statement_name(kind, name) + suffix))
        if len(homes) != 1:
            raise ValueError(f"{label}: stated in {len(homes)} sheets")
        found[key] = homes[0][0], NAMES.get(key, homes[0][1]), label
    return found


def read_uses(sheets):
    """Uses between sheets: references to earlier sheets of the guide."""
    rank = {i: k for k, i in enumerate(sheets)}
    uses = {}
    for i, s in sheets.items():
        path = s.stem + ".tex"
        src = sheet_text(path)
        targets = reference_targets(path, src)
        uses[i] = {targets[key] for key in references(src)
                   if targets[key] in sheets and rank[targets[key]] < rank[i]}
    return uses


def reduce_uses(sheets, uses):
    """Arrows u -> v for v citing u, without those implied by others."""
    before = {}
    for v in sheets:
        before[v] = set().union(*({u} | before[u] for u in uses[v]))
    return [(u, v) for v in sheets for u in sorted(uses[v])
            if not any(u in before[w] for w in uses[v] if w != u)]


# ---------------------------------------------------------------- layout

ROW_GAP = 46
STATEMENT_GAP = 16
TRUNK = 14          # the rows keep this much more than MARGIN free on each side


def wrapped_rows():
    """For each wrapped step, the index in ROWS of its own new inputs."""
    return {part: k + 1 for k, (part, _, _) in enumerate(STEPS) if part in WRAPPED}


def lane_steps(r):
    """The wrapped steps with lines just below row r: those with a target or
    an input in the row that is neither the step's own row nor the row above."""
    own = wrapped_rows()
    return [part for part, inputs, proves in STEPS
            if part in WRAPPED and r < own[part] - 1 and set(ROWS[r]) & set(inputs + proves)]


def lanes_below(r):
    return len(lane_steps(r))


def chain_layout(found):
    """Center each row of statements; one bus per step to its targets."""
    box, lines = {}, {}
    y = MARGIN
    for r, row in enumerate(ROWS):
        n = len(row)
        if row == (SINK,):
            w = WIDTH * .40
        else:
            w = min(190, (WIDTH - 2 * (MARGIN + TRUNK) - (n - 1) * STATEMENT_GAP) / n)
        for key in row:
            if key == "ERH":
                text, sub = "ERH", "ERH sheets"
            else:
                text = SINK_TEXT if key == SINK else found[key][1]
                sub = found[key][0]
            lines[key] = wrap(text, w - 2 * PAD), sub
        h = max(len(lines[key][0]) + 1 for key in row) * LH + 15
        x = (WIDTH - n * w - (n - 1) * STATEMENT_GAP) / 2
        for key in row:
            box[key] = x, y, w, h
            x += w + STATEMENT_GAP
        # Room for the lines of wrapped steps that run below this row.
        y += h + ROW_GAP + 14 * lanes_below(r)
    paths, captions = {}, {}
    own = wrapped_rows()
    for part, inputs, proves in STEPS:
        if part in WRAPPED:
            wrap_paths(part, inputs, proves, box, paths, captions,
                       own[part], WRAPPED.index(part))
        else:
            ERH.bus_paths(part, inputs, proves, box, paths, captions)
    return box, lines, paths, captions, y - ROW_GAP


def wrap_paths(part, inputs, proves, box, paths, captions, own_row, k):
    """Paths of a step whose inputs and targets lie in several rows.

    The bus runs below the row above the step's own row (the row of its new
    inputs), between side trunks; the k-th wrapped step has its trunks k
    steps further out.  An input of the own row or of the row above joins
    the bus from its top or bottom; a higher input leaves from its bottom,
    runs along a line just below its row to the left trunk, and down.  A
    target in the row above the bus is entered from below; a higher one
    through the right trunk and a line just below its row."""
    tops = sorted({y for _, y, _, _ in box.values()})
    last = box[ROWS[own_row][0]][1]
    above = max(y + h for _, y, _, h in box.values() if y < last)
    bus = (above + last) / 2
    out = (MARGIN + TRUNK) / 2 - 9 * k
    left, right = out, WIDTH - out

    def centre(key):
        x, y, w, h = box[key]
        return x + w / 2

    def adjacent(y):
        """The row at height y is the own row or the row above it."""
        return y == last or not any(y < yy < last for yy in tops)

    def slot(key):
        """The place of this step among those with lines below key's row."""
        r = next(r for r, row in enumerate(ROWS) if key in row)
        return lane_steps(r).index(part)

    def source(i):
        x, y, w, h = box[i]
        if y == last:
            return [(centre(i), y), (centre(i), bus)]
        if adjacent(y):
            return [(centre(i), y + h), (centre(i), bus)]
        low = y + h + 6 + 14 * slot(i)
        return [(centre(i), y + h), (centre(i), low), (left, low), (left, bus)]

    def target(t):
        x, y, w, h = box[t]
        if adjacent(y):
            return [(centre(t), bus), (centre(t), y + h)]
        low = y + h + 12 + 14 * slot(t)
        return [(right, bus), (right, low), (centre(t), low), (centre(t), y + h)]

    for i in inputs:
        for t in proves:
            pts = source(i) + target(t)
            clean = [pts[0]]
            for q in pts[1:]:
                if q != clean[-1]:
                    clean.append(q)
            paths[i, t] = clean
    captions[part] = (left + 6, bus + 15)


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
            title = wrap(f"Part {part}. {titles[part]}", span - 2 * PAD)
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

STYLE = ERH.STYLE + ERH.CHAIN_STYLE


def statement_ids():
    return {key: ERH.statement_id(key) for key in STATEMENTS}


def render_svg(sheets, titles, found, edges):
    sid = statement_ids()
    sid["ERH"] = "st-ERH"
    cbox, clines, cpaths, captions, chain_bottom = chain_layout(found)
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
    out.append(f'<rect class="band" x="1" y="1" width="{WIDTH - 2}" '
               f'height="{chain_bottom + MARGIN - 18:.1f}" rx="10"/>')
    out.append(f'<rect class="band" x="1" y="{top:.1f}" width="{WIDTH - 2}" '
               f'height="{bottom - top + MARGIN - 18:.1f}" rx="10"/>')

    # The chain of statements.
    def node(key):
        sub = clines[key][1]
        sub = sheets[sub].num if sub in sheets else sub
        if key == "ERH":
            return "n input", "erh.html", "ERH: the ERH sheets", sub, True
        home, name, label = found[key]
        cls = ("n sink" if key == SINK else "n" if key in PROVED else "n pending")
        href = f"{sheets[home].stem}.html#{label}"
        tip = f"{SINK_SUB if key == SINK else name}, {sheets[home].num}"
        if key == SINK:
            sub = f"{SINK_SUB}, {sub}"
        return cls, href, tip, sub, key != SINK

    text = {key: lines for key, (lines, _) in clines.items()}
    out += ERH.render_chain(cbox, text, cpaths, captions, sid, node)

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
                   f'<title>{sheets[u].num} \u2192 {sheets[v].num}</title></path>')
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
        for j, text in enumerate(lines[i]):
            body = escape(text)
            if j == 0:
                body = f'<tspan class="num">{s.num}.</tspan>{body[len(s.num) + 1:]}'
            out.append(f'<text x="{x + PAD:.1f}" y="{ty + j * LH:.1f}">{body}</text>')
        out.append('</a>')
    out.append(f'<script>//<![CDATA[{ERH.SCRIPT}//]]></script>')
    out.append('</svg>')
    return "\n".join(out)


def render_page(svg):
    return f"""# Generated by scripts/make-artin-flowchart.py
#+TITLE: Artin map
#+OPTIONS: toc:nil num:nil author:nil date:nil
#+HTML_HEAD: <script type="application/json" id="tex-site-config">{chart_settings()}</script>
#+HTML_HEAD: <script src="tex-site/exercises/exercises.js" defer></script>

[[file:artin.html][Contents]]

#+BEGIN_EXPORT html
<figure class="fc-fig erh-map artin-map" tabindex="0">
{svg}
<figcaption>In the upper band, arrows point from the statements that a Part
assumes to the statements it proves; dashed boxes are statements that the
sheets do not prove (the Lean formalization proves them).  In the lower band, arrows point from a sheet to
a later sheet that cites it, omitting those implied by other arrows.  Hover
over a box or focus it to highlight its arrows.</figcaption>
</figure>
#+END_EXPORT
"""


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--outdir", type=Path, default=Path("."))
    args = parser.parse_args()
    sheets, titles = read_artin_index()
    found = find_statements(sheets)
    edges = reduce_uses(sheets, read_uses(sheets))
    svg = render_svg(sheets, titles, found, edges)
    (args.outdir / "artin-flowchart.svg").write_text(svg + "\n", encoding="utf-8")
    (args.outdir / "artin-flowchart.org").write_text(render_page(svg), encoding="utf-8")


if __name__ == "__main__":
    main()
