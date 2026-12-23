#!/usr/bin/env python3
r"""Draw the ERH proof from the guide, the sheets and the planned Parts.

Adapted from Paul D. Nelson's GRH via exercises, scripts/make-flowchart.py
(https://github.com/ultronozm/grh-workbook).

Each sheet's \externaldocument prefixes resolve references throughout the
sheet. Reduce the graph inside each Part and summarize links between Parts
at their heads. The plan supplies additional links and unpublished Parts.

The upper band draws the chain of statements from S1--S4 and the inputs
of Parts VIII--XVII to ERH, one step per Part.

Run from the workbook root.  The after hook exports erh-flowchart.org to HTML.
"""
import argparse
from collections import defaultdict
from html import escape
from itertools import zip_longest
import json
from pathlib import Path
import re

from workbook_index import reference_targets, references, sheet_text
from workbook_index import Sheet, chart_settings, read_erh_index, sheet_progress


PLAN = Path("scripts/flowchart-parts.json")
PROOF = (("II", "Side sheets"), ("I",), ("III", "IV", "V"), ("VI", "VII"))
INPUTS = ("XI", "X", "VIII", "IX")
# Stack the two branches feeding XIII, with their common input XII on the
# right.  The plan and index determine which Parts are present.
FOUNDATION = (("XIII",), ("XIV", "XVII"), ("XV", "XVI"), ("XII",))
PROOF_PARTS = {p for parts in PROOF for p in parts}


def read_cites(sheets):
    """Resolve both chapter and statement references, including Prerequisites."""
    cites, theorems = {}, {}
    for i, s in sheets.items():
        path = s.stem + ".tex"
        src = sheet_text(path)
        targets = reference_targets(path, src)
        cites[i] = {targets[key] for key in references(src) if targets[key] in sheets} - {i}
        if s.part == "I":
            for name in re.findall(r"\\label\{thm:(ERH|S2)\}", src):
                theorems[name] = i
    return cites, theorems


def reachable(uses, start):
    """Chapters reachable from start, including start itself."""
    seen, todo = {start}, [start]
    while todo:
        for v in uses[todo.pop()]:
            if v not in seen:
                seen.add(v)
                todo.append(v)
    return seen


def reduction(ids, cites):
    """Reduce a Part in top-down order, preserving paths even in cycles."""
    uses = {i: set() for i in ids}
    for v in ids:
        for u in cites[v].intersection(ids):
            uses[u].add(v)

    # In a cycle there is no unique reduction. Try dropping downward
    # references first, working back up the column, then long upward links.
    # Retest after each removal so two alternatives cannot both disappear.
    rank = {i: k for k, i in enumerate(ids)}

    def priority(edge):
        a, b = map(rank.get, edge)
        return (0, -a, -b) if a < b else (1, b - a, a)

    pairs = [(u, v) for u in ids for v in uses[u]]
    for u, v in sorted(pairs, key=priority):
        uses[u].remove(v)
        if v not in reachable(uses, u):
            uses[u].add(v)

    # A terminal group may be a single uncited sheet or several sheets
    # that cite only one another. Give each such group one exit to the head.
    head = ids[0]
    reach = {i: reachable(uses, i) for i in ids}
    for i, group in reach.items():
        if head in group or i != min(group, key=rank.get):
            continue
        if all(reach[j] == group for j in group):
            uses[i].add(head)
    return [(u, v) for u in ids for v in sorted(uses[u], key=rank.get)]


def check_outgoing(sheets, sink, edges):
    sources = {u for u, v in edges}
    missing = [f"{s.num}. {s.title}" for i, s in sheets.items()
               if s.stem and i != sink and i not in sources]
    if missing:
        raise ValueError("No outgoing flowchart edge for " + ", ".join(missing))


def after_x(parts):
    keys = list(parts)
    return keys[keys.index("X") + 1:] if "X" in keys else []


def build_graph(sheets, titles):
    cites, theorems = read_cites(sheets)
    plan = json.loads(PLAN.read_text(encoding="utf-8"))
    foundation = set(after_x(plan))
    for part in after_x(titles):
        foundation.add(part)
        plan.setdefault(part, {"title": titles[part]})
    members = defaultdict(list)
    for i, s in sheets.items():
        members[s.part].append(i)
    for part, info in plan.items():
        if part not in members:
            title = titles.get(part, info["title"])
            sheets[part] = Sheet(part, f"Part {part}", title, part)
            cites[part] = set()
            members[part].append(part)

    sink = theorems["ERH"]
    # A citation of the final chapter is a pointer ahead, not a use.
    for refs in cites.values():
        refs.discard(sink)
    heads = {part: ids[0] for part, ids in members.items()}
    heads["I"] = theorems["S2"]
    edges, labels = {}, {}
    for part, ids in members.items():
        # Part I builds up to the final proof. The other Parts start
        # with their main result and work down to its inputs.
        for u, v in reduction(ids[::-1] if part == "I" else ids, cites):
            edges[u, v] = "main" if v == sink else "tree"

    for n, (part, *_) in enumerate(PROOF, 1):
        edge = heads[part], sink
        edges[edge] = "main"
        labels[edge] = f"S{n}"

    between = defaultdict(set)
    for v, refs in cites.items():
        for u in refs:
            a, b = sheets[u].part, sheets[v].part
            # Only the plan supplies inter-Part arrows for the foundation.
            if a != b and a not in foundation and b not in foundation:
                between[a, b].add((u, v))
    for part, info in plan.items():
        for dep in info.get("uses", []):
            if dep in heads and part in heads:
                between.setdefault((dep, part), set())

    for (a, b), pairs in sorted(between.items()):
        # S1 already represents Part II's use in the final proof.
        if (heads[a], sink) in labels and b == "I":
            target = sink
        else:
            target = heads[b]
        if a not in PROOF_PARTS and b not in PROOF_PARTS:
            kind = "dep"
        elif a not in PROOF_PARTS or b not in PROOF_PARTS:
            kind = "inc"
        else:
            kind = "tree"
        edges.setdefault((heads[a], target), kind)
        if len(pairs) == 1:
            edges.setdefault(next(iter(pairs)), kind)

    check_outgoing(sheets, sink, edges)
    # Display S2 first alongside the other statements.
    rest = [i for i in reversed(members["I"]) if i not in (sink, heads["I"])]
    members["I"] = [heads["I"], *rest]
    return sink, members, edges, labels


# ---------------------------------------------------------------- layout

FS = 13
LH = 16
CHAR = 0.59 * FS  # allow for bold area codes
WIDTH = 1200
MARGIN = 36
GAP = 60
PAD = 9
LANE = 10


def wrap(text, width_px):
    per = max(8, int(width_px / CHAR))
    words, lines, cur = text.split(), [], ""
    for w in words:
        if cur and len(cur) + 1 + len(w) > per:
            lines.append(cur)
            cur = w
        else:
            cur = f"{cur} {w}".strip()
    if cur:
        lines.append(cur)
    return lines


def assign_lanes(intervals):
    """Greedy interval coloring.  intervals: {key: (lo, hi)}."""
    lanes, ends = {}, []
    for key, (lo, hi) in sorted(intervals.items(), key=lambda kv: (kv[1][0], -kv[1][1])):
        for i, end in enumerate(ends):
            if end < lo:
                lanes[key] = i
                ends[i] = hi
                break
        else:
            lanes[key] = len(ends)
            ends.append(hi)
    return lanes, len(ends)


def layout(sheets, titles, sink, order, edges, labels):
    """Stack chapters within Parts. Keep local elbows inside the Part band
    and route longer connections through the gutters between columns."""
    bw = (WIDTH - 2 * MARGIN - (len(PROOF) - 1) * GAP) / len(PROOF)
    box, lines, clusters = {}, {}, []
    paths, captions = {}, {}
    col = {p: c for c, parts in enumerate(PROOF) for p in parts}
    col.update({p: c for c, p in enumerate(INPUTS)})
    base = [[p for p in parts if p in order] for parts in FOUNDATION]
    col.update({p: c for c, parts in enumerate(base) for p in parts})
    for p in order:
        if p not in col:
            col[p] = min(range(len(base)), key=lambda c: len(base[c]))
            base[col[p]].append(p)
    row = {p: r for parts in base for r, p in enumerate(parts)}
    rank = {i: k for ids in order.values() for k, i in enumerate(ids)}

    def left(c):
        return MARGIN + (bw + GAP) * c

    # Neighbours connect vertically. Longer local arrows go up the left
    # or down the right. Reserve only the space needed by each Part.
    adjacent = []
    local = defaultdict(dict)
    gutters = defaultdict(dict)
    ports = defaultdict(list)
    upper, above, below = [], [], []

    def gutter(e, g, nodes):
        # Size the foundation's lanes independently of the upper bands.
        gutters[g, all(sheets[i].part in row for i in e)][e] = nodes
        for i in nodes:
            ports[i, g > col[sheets[i].part]].append(e)

    for e in edges:
        u, v = e
        a, b = sheets[u].part, sheets[v].part
        c, d = col[a], col[b]
        if e in labels:
            continue
        if sink in e:
            i = v if u == sink else u
            gutter(e, col[sheets[i].part] + (u == sink), [i])
        elif a == b:
            lo, hi = sorted((rank[u], rank[v]))
            if hi == lo + 1:
                adjacent.append(e)
            else:
                side = rank[u] < rank[v]
                local[a, side][e] = lo, hi
                for i in e:
                    ports[i, side].append(e)
        elif c == d:
            gutter(e, c + (c == len(PROOF) - 1), e)
        elif abs(c - d) == 1:
            gutter(e, max(c, d), e)
        else:
            # Keep long foundation arrows in the strips around their own
            # columns.  Approach the second row from below.
            if a in row and b in row:
                (above if row[b] == 0 else below).append(e)
                # Leave the inside gutter free for the adjacent column.
                gutter(e, c + (c > d), [u])
            else:
                upper.append(e)
                gutter(e, c + (c < d), [u])
            gutter(e, d + (d < c), [v])

    def place(i, x, y, w):
        s = sheets[i]
        lines[i] = wrap(f"{s.num}. {s.title}", w - 2 * PAD)
        if not s.stem:
            lines[i].append("(in preparation)")
        count = max(len(ports[i, side]) for side in (False, True))
        h = max(len(lines[i]) * LH + 15, count * 11 + 10)
        box[i] = x, y, w, h
        return y + h

    track = {}

    def column(part, y):
        start = y
        x, width = left(col[part]), bw
        heading = part in titles and bool(sheets[order[part][0]].stem)
        margins = []
        for side in (False, True):
            lanes, count = assign_lanes(local[part, side])
            margin = PAD + count * LANE if heading else 0
            margins.append(margin)
            for e, lane in lanes.items():
                offset = PAD + lane * LANE
                for i in e:
                    track[e, i] = x + (width - offset if side else offset)
        if heading:
            # Leave room to take a statement arrow through the heading.
            reserve = margins[1] + 30 if (order[part][0], sink) in labels else PAD
            title = wrap(f"Part {part}. {titles[part]}", width - PAD - reserve)
            y += LH * len(title) + 2 * PAD
        for i in order[part]:
            y = place(i, x + margins[0], y, width - sum(margins)) + 15
        y -= 15 - PAD
        if heading:
            clusters.append((title, x, start, width, y - start, part not in PROOF_PARTS))
        return y

    end = place(sink, WIDTH * .30, MARGIN, WIDTH * .40)
    top = end + 84 + len(upper) * LANE
    bridges = {e: top - 18 - k * LANE for k, e in enumerate(upper)}
    bottom = top
    for parts in PROOF:
        y = top
        for part in parts:
            y = column(part, y) + 36
        bottom = max(bottom, y)
    foundation = max(column(p, bottom + 12) for p in INPUTS) + 18
    y = foundation + LH + 2 * PAD
    for e in above:
        bridges[e] = y
        y += LANE
    for parts in zip_longest(*base):
        y = max(column(p, y) for p in parts if p) + 18
    for e in below:
        bridges[e] = y
        y += LANE
    height = y + MARGIN - 18

    def middle(i):
        _, y, _, h = box[i]
        return y + h / 2

    # Reuse a gutter lane only for disjoint spans of boxes. Keep the
    # outer gutters within the page margins.
    for (g, in_base), group in gutters.items():
        intervals = {}
        for e, nodes in group.items():
            low = min(box[i][1] for i in nodes) if len(nodes) == 2 else end
            high = max(box[i][1] + box[i][3] for i in nodes)
            if in_base and e in bridges:
                low = min(box[nodes[0]][1], bridges[e])
                high = max(high, bridges[e])
            intervals[e] = low, high
        lanes, count = assign_lanes(intervals)
        start = 0 if g == 0 else left(g - 1) + bw
        stop = WIDTH if g == len(PROOF) else left(g)
        spacing = min(LANE, (stop - start - 8) / count)
        for e, lane in lanes.items():
            # Outermost lanes carry the longest spans on either margin.
            offset = (lane - (count - 1) / 2) * spacing
            if g == len(PROOF):
                offset = -offset
            for i in group[e]:
                track[e, i] = (start + stop) / 2 + offset

    # Space the endpoints on each side. Nest the shorter elbows inside
    # the longer ones to avoid crossings at a common source or target.
    points = {}
    for (i, side), group in ports.items():
        x, y, w, h = box[i]
        px = x + w if side else x

        def port_order(e):
            other = e[1] if e[0] == i else e[0]
            a, b = sheets[i].part, sheets[other].part
            if a != b and a in row and b in row and e not in bridges:
                # Align ports by row even when head heights differ.
                up = row[b] <= row[a]
            else:
                up = bridges.get(e, middle(other)) < middle(i)
            distance = abs(track[e, i] - px)
            return (0, distance) if up else (1, -distance)

        for j, e in enumerate(sorted(group, key=port_order)):
            dy = (j - (len(group) - 1) / 2) * 11
            points[e, i] = px, middle(i) + dy

    for e in adjacent:
        u, v = e
        x, y, w, h = box[u]
        _, vy, _, vh = box[v]
        down = y < vy
        cx = x + w / 2
        if (v, u) in edges:
            cx += 10 if down else -10
        paths[e] = [(cx, y + h if down else y), (cx, vy if down else vy + vh)]

    for e in edges:
        if e in paths or sink in e:
            continue
        u, v = e
        p, q = points[e, u], points[e, v]
        x, z = track[e, u], track[e, v]
        route = [p, (x, p[1])]
        if e in bridges:
            y = bridges[e]
            route.extend([(x, y), (z, y)])
        paths[e] = route + [(z, q[1]), q]

    # Nest the elbows at the proof, with the outside arrows highest.
    main = {}
    for e in edges:
        if sink in e:
            i = e[1] if e[0] == sink else e[0]
            if e in labels:
                x, y, w, _ = box[i]
                track[e, i] = x + w - 12
                points[e, i] = track[e, i], y
            main[e] = track[e, i]
    sx, _, sw, _ = box[sink]
    for k, e in enumerate(sorted(main, key=main.get)):
        x = main[e]
        ex = sx + sw * (k + 1) / (len(main) + 1)
        level = end + 34 + 11 * min(k, len(main) - 1 - k)
        i = e[1] if e[0] == sink else e[0]
        p = points[e, i]
        start = [p]
        if e in labels:
            captions[e] = ex + 9, end + 21
        else:
            start.append((x, p[1]))
        route = start + [(x, level), (ex, level), (ex, end)]
        paths[e] = route[::-1] if e[0] == sink else route

    return box, lines, clusters, paths, captions, bottom - 18, foundation, height


# ---------------------------------------------------------------- SVG

SCRIPT = """
(function () {
  var svg = document.currentScript && document.currentScript.closest
    ? document.currentScript.closest('svg') : null;
  svg = svg || document.querySelector('svg.fc');
  if (!svg) return;
  var figure = svg.closest('figure');
  if (figure) figure.scrollLeft = (figure.scrollWidth - figure.clientWidth) / 2;
  function set(id, on) {
    svg.classList.toggle('hl', on);
    svg.querySelectorAll('[data-u]').forEach(function (e) {
      var hit = on && (e.getAttribute('data-u') === id || e.getAttribute('data-v') === id);
      e.classList.toggle('on', hit);
    });
  }
  svg.querySelectorAll('a.n').forEach(function (a) {
    var id = a.getAttribute('data-id');
    a.addEventListener('mouseenter', function () { set(id, true); });
    a.addEventListener('mouseleave', function () { set(id, false); });
    a.addEventListener('focus', function () { set(id, true); });
    a.addEventListener('blur', function () { set(id, false); });
  });
})();
"""


def svg_path(pts, r=4):
    """Polyline with rounded corners."""
    if len(pts) == 2:
        (x0, y0), (x1, y1) = pts
        return f"M{x0:.1f},{y0:.1f} L{x1:.1f},{y1:.1f}"
    d = [f"M{pts[0][0]:.1f},{pts[0][1]:.1f}"]
    for (xa, ya), (xb, yb), (xc, yc) in zip(pts, pts[1:], pts[2:]):
        def towards(x0, y0, x1, y1, dist):
            L = ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5
            if L == 0:
                return x0, y0
            t = min(dist, L / 2) / L
            return x0 + (x1 - x0) * t, y0 + (y1 - y0) * t
        p1 = towards(xb, yb, xa, ya, r)
        p2 = towards(xb, yb, xc, yc, r)
        d.append(f"L{p1[0]:.1f},{p1[1]:.1f} Q{xb:.1f},{yb:.1f} {p2[0]:.1f},{p2[1]:.1f}")
    d.append(f"L{pts[-1][0]:.1f},{pts[-1][1]:.1f}")
    return " ".join(d)


STYLE = """
.fc text { font: 13px system-ui, sans-serif; fill: var(--ink, #1f2933); }
.fc .band { fill: var(--band, #fdfaf3); stroke: var(--border, #e8d9b8); }
.fc .cl rect { fill: var(--group, #fbf3e2); stroke: var(--border, #e2cfa6); }
.fc .cl text { font-weight: 600; paint-order: stroke; stroke: var(--group, #fbf3e2); stroke-width: 5px; }
.fc .n rect { fill: var(--paper, #fffbf3); stroke: var(--gold, #b7791f); }
.fc .head rect { fill: var(--head, #fff1d6); stroke-width: 1.4; }
.fc .input rect { fill: var(--input, #f5f6f8); stroke: var(--grey, #667585); }
.fc .pending rect { stroke-dasharray: 5 3; }
.fc .pending .note { font-style: italic; fill: var(--muted, #52606d); }
.fc .sink rect { fill: var(--sink, #fde2dc); stroke: var(--red, #b4432f); stroke-width: 1.8; }
.fc .sink text { font-size: 15px; }
.fc .num, .fc .label, .fc .band-title { font-weight: 700; }
.fc .label, .fc #ah-main { fill: var(--red, #b4432f); }
.fc #ah-tree { fill: var(--gold, #b7791f); }
.fc #ah-inc, .fc #ah-dep { fill: var(--grey, #667585); }
.fc a.n:hover rect, .fc a.n:focus rect { stroke: var(--focus, #1d4ed8); stroke-width: 2.2; }
.fc .e { fill: none; stroke-linejoin: round; stroke: var(--grey, #667585); stroke-width: 1.3; }
.fc .inc { stroke-dasharray: 5 3; }
.fc .tree { stroke: var(--gold, #b7791f); }
.fc .main { stroke: var(--red, #b4432f); stroke-width: 1.8; }
.fc.hl .e { opacity: 0.12; }
.fc.hl .e.on { opacity: 1; stroke-width: 2.2; }
"""


# ---------------------------------------------------------------- statements
#
# The upper band draws the chain of statements: arrows point from the
# statements a Part assumes to those it proves, joined by one bus per step.
# The Artin map draws its chain with the same helpers.

CHAIN_STYLE = """
.fc .sub { fill: var(--muted, #52606d); }
.fc .chain .label { font-weight: 600; }
"""


def statement_id(key):
    return "st-" + re.sub(r"[^A-Za-z0-9]+", "-", key)


def bus_paths(part, inputs, proves, box, paths, captions, offset=0, lift=0):
    """Arrows from the tops of the inputs to a bus halfway between the
    targets and the highest input (moved down by offset), then up into the
    targets.  The caption is raised by lift."""
    bottom = max(box[t][1] + box[t][3] for t in proves)
    bus = (bottom + min(box[i][1] for i in inputs)) / 2 + offset
    for t in proves:
        tx = box[t][0] + box[t][2] / 2
        captions.setdefault(part, (tx + 6, (bus + bottom) / 2 + 4 - lift))
        for i in inputs:
            ix, iy, iw, _ = box[i]
            ix += iw / 2
            paths[i, t] = [(ix, iy), (ix, bus), (tx, bus), (tx, bottom)]


def render_chain(box, lines, paths, captions, sid, node, caption=lambda p: f"Part {p}"):
    """The statements, their arrows and the captions of the steps.

    node(key) gives the class, link, tooltip and last line of a box, and
    whether its text is bold."""
    out = ['<g class="chain">']
    for (i, t), pts in paths.items():
        out.append(f'<path class="e main" data-u="{sid[i]}" data-v="{sid[t]}" '
                   f'd="{svg_path(pts)}" marker-end="url(#ah-main)">'
                   f'<title>{escape(i)} \u2192 {escape(t)}</title></path>')
    for part, (x, y) in captions.items():
        out.append(f'<text class="label" x="{x:.1f}" y="{y:.1f}">{escape(caption(part))}</text>')
    for key, (x, y, w, h) in box.items():
        cls, href, tip, sub, bold = node(key)
        out.append(f'<a class="{cls}" data-id="{sid[key]}" href="{escape(href)}">'
                   f'<title>{escape(tip)}</title>'
                   f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{h}" rx="5"/>')
        text = lines[key]
        ty = y + (h - (len(text) + 1) * LH) / 2 + 12.5
        for j, t in enumerate(text):
            cls = ' class="num"' if bold else ""
            out.append(f'<text x="{x + w / 2:.1f}" y="{ty + j * LH:.1f}" '
                       f'text-anchor="middle"{cls}>{escape(t)}</text>')
        out.append(f'<text class="sub" x="{x + w / 2:.1f}" y="{ty + len(text) * LH:.1f}" '
                   f'text-anchor="middle">{escape(sub)}</text>')
        out.append('</a>')
    out.append('</g>')
    return out


# The statements of the ERH chain: home sheet, label there, text of the box.
# S1--S4 are those of ERH 7 (The proof from four statements), each at the
# sheet whose Part proves it; the others are the inputs from Parts VIII--XVII
# that the openings of Parts III, IV, VI and VII and the plans of Parts VIII and IX
# name.
STATEMENTS = {
    "ERH": ("20261215T060000", "thm:ERH", "The extended Riemann hypothesis"),
    "S1": ("20261216T010000", "thm:S1", "S1, prime excess"),
    "S2": ("20261215T010000", "thm:S2", "S2, digit primes"),
    "S3": ("20261217T020000", "thm:arithmetic", "S3, arithmetic bound"),
    "S4": ("20261219T020000", "thm:S4", "S4, construction"),
    "Reduction": ("20261220T010000", "lem:reduction", "Reduction at a finite place"),
    "Adelic comparison": ("20261222T010000", "thm:adelic", "Adelic comparison"),
    "Finite reads": ("20261220T060000", "thm:read", "Finite reads"),
    "Modular plane": ("20261223T010000", "thm:rational", "Modular spectral plane"),
    "Short approximation": ("20261226T010000", "thm:short", "Short approximation"),
    "Geodesic extension": ("20261221T050000", "thm:extension", "Geodesic extension"),
    "CAT(0)": ("20261221T060000", "thm:cat", "Geodesic spectral spaces are CAT(0)"),
    "Width": ("20261221T030000", "thm:flat", "Width on a flat region"),
    "Line": ("20261224T040000", "thm:line", "No zero of zeta on Re s = 1"),
}
# Each step: the Parts, the statements they assume, the statement they prove,
# and optionally how far below the halfway line its bus runs (above, if
# negative) and how far its caption is raised.  Part V proves
# a side result, not an input of ERH, with the inputs of S3.
# Statements without a step are proved from classical facts: S1 in Part II,
# S2 in Part I, the inputs from Parts VIII and IX there, and the short
# approximation in Parts XII--XVII.
STEPS = (
    ("Part I", ("S1", "S2", "S3", "S4"), ("ERH",)),
    ("Parts III, IV", ("Reduction", "Adelic comparison"), ("S3",), 0, 6),
    ("Part V", ("Reduction", "Adelic comparison"), ("Line",), -8),
    ("Parts VI, VII", ("Finite reads", "Geodesic extension", "CAT(0)", "Width"), ("S4",)),
    ("Part X", ("Modular plane", "Geodesic extension", "CAT(0)", "Width"),
     ("Adelic comparison",)),
    ("Part XI", ("Short approximation", "Geodesic extension", "CAT(0)"), ("Modular plane",)),
)
# Rows of statements, top to bottom, at columns of a grid of seven (None:
# centered).  The inputs from Part IX sit in the last row, below every
# statement they serve, and rise through columns free in the rows above.
ROWS = (
    (("ERH", None),),
    (("S1", .5), ("S2", 1.5), ("S3", 2.5), ("Line", 3.5), ("S4", 5)),
    (("Reduction", 1), ("Adelic comparison", 2), ("Finite reads", 3)),
    (("Modular plane", 2),),
    (("Short approximation", 2), ("Geodesic extension", 4), ("CAT(0)", 5), ("Width", 6)),
)
COLUMNS = 7
STATEMENT_GAP = 16
ROW_GAP = 46


def find_statements(sheets):
    """The home sheet of each statement, checking its label there."""
    found = {}
    for key, (home, label, text) in STATEMENTS.items():
        src = sheet_text(sheets[home].stem + ".tex")
        if not re.search(r"\\label\{" + re.escape(label) + r"\}", src):
            raise ValueError(f"{key}: no {label} in {sheets[home].num}")
        found[key] = home, text, label
    return found


def chain_layout(found):
    """Place the rows on the grid; check that no arrow crosses a box."""
    w = (WIDTH - 2 * MARGIN - (COLUMNS - 1) * STATEMENT_GAP) / COLUMNS
    box, lines = {}, {}
    y = MARGIN
    for row in ROWS:
        width = {key: WIDTH * .40 if c is None else w for key, c in row}
        for key, _ in row:
            lines[key] = wrap(found[key][1], width[key] - 2 * PAD)
        h = max(len(lines[key]) + 1 for key, _ in row) * LH + 15
        for key, c in row:
            x = WIDTH / 2 if c is None else MARGIN + w / 2 + c * (w + STATEMENT_GAP)
            box[key] = x - width[key] / 2, y, width[key], h
        y += h + ROW_GAP
    paths, captions = {}, {}
    for step in STEPS:
        bus_paths(*step[:3], box, paths, captions, *step[3:])
    for (i, t), pts in paths.items():
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            for key, (x, yb, bw, bh) in box.items():
                if key not in (i, t) and (min(x0, x1) < x + bw and x < max(x0, x1)
                                          and min(y0, y1) < yb + bh and yb < max(y0, y1)):
                    raise ValueError(f"arrow {i} -> {t} crosses {key}")
    return box, lines, paths, captions, y - ROW_GAP


def render_band(sheets, found):
    """The chain of statements, its height and the top of the band below."""
    sid = {key: statement_id(key) for key in STATEMENTS}
    box, lines, paths, captions, bottom = chain_layout(found)

    def node(key):
        home, text, label = found[key]
        s = sheets[home]
        cls = ("n sink" if key == "ERH" else "n" if s.part in PROOF_PARTS
               else "n input")
        return (cls, f"{s.stem}.html#{label}", f"{text}, {s.num} (Part {s.part})",
                s.num, key != "ERH")

    out = [f'<rect class="band" x="1" y="1" width="{WIDTH - 2}" '
           f'height="{bottom + MARGIN - 18:.1f}" rx="10"/>']
    out += render_chain(box, lines, paths, captions, sid, node, caption=str)
    return out, bottom + MARGIN


def render_svg(sheets, titles, sink, order, edges, labels, found):
    box, lines, clusters, paths, captions, split, foundation, height = layout(
        sheets, titles, sink, order, edges, labels)
    band, top = render_band(sheets, found)
    # The sheets keep their own coordinates, below the chain.
    shift = top - 1
    total = height + shift
    out = [f'<svg class="fc" xmlns="http://www.w3.org/2000/svg" '
           f'viewBox="0 0 {WIDTH} {total:.0f}" width="{WIDTH}" height="{total:.0f}" '
           'aria-label="The chain of statements and the sheets">',
           '<title>The chain of statements and the sheets</title>', '<defs>']
    for k in ("tree", "inc", "dep", "main"):
        out.append(f'<marker id="ah-{k}" viewBox="0 0 10 10" refX="9" refY="5" '
                   'markerWidth="7" markerHeight="7" orient="auto">'
                   '<path d="M0,1 L10,5 L0,9 z"/></marker>')
    out.append(f'</defs><style>{STYLE}{CHAIN_STYLE}</style>')
    out += band
    out.append(f'<g transform="translate(0 {shift:.1f})">')
    out.append(f'<rect class="band" x="1" y="1" width="{WIDTH - 2}" height="{split}" rx="10"/>')
    out.append(f'<rect class="band" x="1" y="{foundation}" width="{WIDTH - 2}" '
               f'height="{height - foundation - 18}" rx="10"/>')
    out.append(f'<text class="band-title" x="{WIDTH / 2}" y="{foundation + 21}" '
               'text-anchor="middle">Foundation</text>')
    headings = []
    for title, x, y, w, h, lower in clusters:
        cls = "cl input" if lower else "cl"
        out.append(f'<g class="{cls}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8"/></g>')
        for j, t in enumerate(title):
            headings.append(f'<g class="{cls}"><text x="{x + PAD}" y="{y + 21 + j * LH}">'
                            f'{escape(t)}</text></g>')

    for (u, v), k in edges.items():
        out.append(f'<path class="e {k}" data-u="{u}" data-v="{v}" '
                   f'd="{svg_path(paths[u, v])}" marker-end="url(#ah-{k})">'
                   f'<title>{sheets[u].num} → {sheets[v].num}</title></path>')
    for e, (x, y) in captions.items():
        out.append(f'<text class="label" x="{x:.1f}" y="{y}">{labels[e]}</text>')
    out += headings
    heads = {u for u, v in labels}
    for i, s in sheets.items():
        x, y, w, h = box[i]
        cls = ("n sink" if i == sink else "n input" if s.part not in PROOF_PARTS
               else "n head" if i in heads else "n")
        tag = "a" if s.stem else "g"
        link = f' href="{escape(s.stem)}.html"' if s.stem else ""
        if s.stem:
            link += sheet_progress(s.stem + ".html")
        else:
            cls += " pending"
        out.append(f'<{tag} class="{cls}" data-id="{i}"{link}>'
                   f'<title>{s.num}. {escape(s.title)}</title>'
                   f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="5"/>')
        tx = x + w / 2 if i == sink else x + PAD
        anchor = ' text-anchor="middle"' if i == sink else ""
        ty = y + (h - len(lines[i]) * LH) / 2 + 12.5
        for j, text in enumerate(lines[i]):
            body = escape(text)
            if j == 0:
                body = f'<tspan class="num">{s.num}.</tspan>{body[len(s.num) + 1:]}'
            elif not s.stem and j == len(lines[i]) - 1:
                body = f'<tspan class="note">{body}</tspan>'
            out.append(f'<text x="{tx}" y="{ty + j * LH}"{anchor}>{body}</text>')
        out.append(f'</{tag}>')
    out.append('</g>')
    out.append(f'<script>//<![CDATA[{SCRIPT}//]]></script>')
    out.append('</svg>')
    return "\n".join(out)


def render_page(svg, pending):
    return f"""# Generated by scripts/make-erh-flowchart.py
#+TITLE: ERH map
#+OPTIONS: toc:nil num:nil author:nil date:nil
#+HTML_HEAD: <script type="application/json" id="tex-site-config">{chart_settings()}</script>
#+HTML_HEAD: <script src="tex-site/exercises/exercises.js" defer></script>

[[file:erh.html][Contents]]

#+BEGIN_EXPORT html
<figure class="fc-fig erh-map" tabindex="0">
{svg}
<figcaption>In the upper band, arrows point from the statements that a Part
assumes to the statement it proves, and each box links to its statement; grey
boxes are statements of Parts VIII–XVII.  The statement of Part V is not used
in the proof of ERH; it shows the method of S3 in its simplest case.  In the lower band, arrows point from an
input to its use, and arrows between Part heads summarize links between
Parts.{"  Dashed boxes mark Parts in preparation." if pending else ""}  Hover over a box or focus it to
highlight its arrows.</figcaption>
</figure>
#+END_EXPORT
"""


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--outdir", type=Path, default=Path("."))
    args = parser.parse_args()
    sheets, titles = read_erh_index()
    found = find_statements(sheets)
    graph = build_graph(sheets, titles)
    svg = render_svg(sheets, titles, *graph, found)
    (args.outdir / "erh-flowchart.svg").write_text(svg + "\n", encoding="utf-8")
    (args.outdir / "erh-flowchart.org").write_text(render_page(svg, any(not s.stem for s in sheets.values())), encoding="utf-8")


if __name__ == "__main__":
    main()
