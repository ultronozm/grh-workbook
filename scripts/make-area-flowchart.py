#!/usr/bin/env python3
"""Draw Part and sheet maps for the given workbook guides.

Run from the workbook root, after exporting the sheets.  The Part graph
uses every inter-Part citation in guide order, before transitive reduction
of the sheet graph.  Artin uses the same sheet band under its own chain.

An area listed in area-map-uses.json draws its declared dependencies in
place of its citations: there every sheet cites its predecessor at least
once, for comparison, and the reduced citation graph is a chain.
"""
import argparse
from collections import defaultdict
from html import escape
import importlib.util
import json
from pathlib import Path
import re

from workbook_index import chart_settings, read_goal_index, sheet_progress
from workbook_index import reference_targets, references, sheet_text


def erh_map():
    path = Path(__file__).with_name("make-erh-flowchart.py")
    spec = importlib.util.spec_from_file_location("make_erh_flowchart", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


ERH = erh_map()
LH, PAD, LANE = ERH.LH, ERH.PAD, ERH.LANE
MARGIN = 18


def plain(text):
    """Plain SVG equivalents of the math in guide titles."""
    for token, value in ((r"\(", ""), (r"\)", ""), (r"\ell", "ℓ"),
                         (r"\mathbb{Q}", "ℚ"), (r"\sqrt{q}", "√q"),
                         ("X^{-1/2}", "X⁻¹ᐟ²"), ("GL_n", "GLₙ")):
        text = text.replace(token, value)
    return text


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


def declared_uses(goal, sheets, cited):
    """The uses declared for this area in area-map-uses.json, or None.

    Each declared use must be a citation of an earlier sheet, and each
    sheet of the area must be listed."""
    path = Path(__file__).with_name("area-map-uses.json")
    area = json.loads(path.read_text(encoding="utf-8")).get(goal)
    if not area:
        return None
    missing = sheets.keys() - area["uses"].keys()
    if missing:
        raise ValueError(f"{path.name}: {goal} sheets not listed: {sorted(missing)}")
    uses = {}
    for i in sheets:
        uses[i] = set(area["uses"][i])
        if uses[i] - cited[i]:
            raise ValueError(f"{path.name}: {sheets[i].num} does not cite "
                             f"{sorted(uses[i] - cited[i])}")
    return area, uses


def reduce_uses(sheets, uses):
    """Arrows u -> v for v citing u, without those implied by others."""
    before = {}
    for v in sheets:
        before[v] = set().union(*({u} | before[u] for u in uses[v]))
    return [(u, v) for v in sheets for u in sorted(uses[v])
            if not any(u in before[w] for w in uses[v] if w != u)]


def arrow(u, v, points, kind, title):
    return (f'<path class="e {kind}" data-u="{u}" data-v="{v}" '
            f'd="{ERH.svg_path(points)}" marker-end="url(#ah-{kind})">'
            f'<title>{escape(title)}</title></path>')


def node(key, href, box, title, lines, cls="", progress="", number=""):
    x, y, w, h = box
    classes = "heading" if cls == "heading" else f"n {cls}".strip()
    out = [f'<a class="{classes}" data-id="{key}" href="{escape(href)}"{progress}>'
           f'<title>{escape(title)}</title>'
           f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="5"/>']
    ty = y + (h - len(lines) * LH) / 2 + 12.5
    for j, line in enumerate(lines):
        body = escape(line)
        if number and j == 0:
            body = f'<tspan class="num">{number}.</tspan>{body[len(number) + 1:]}'
        out.append(f'<text x="{x + PAD}" y="{ty + j * LH:.1f}">{body}</text>')
    return out + ['</a>']


def part_band(titles, edges, links):
    """A row per Part.  Share the vertical line of all arrows from one Part."""
    incoming, outgoing = defaultdict(list), defaultdict(list)
    for u, v in edges:
        outgoing[u].append(v)
        incoming[v].append(u)
    labels = {p: f"Part {p}. {t}" for p, t in titles.items()}
    w = min(560, max(320, max(map(len, labels.values())) * 8 + 30))
    # Longer branches go farther out, leaving short ones near the boxes.
    rank = {p: i for i, p in enumerate(titles)}
    spans = {u: (rank[u], rank[vs[-1]]) for u, vs in outgoing.items()}
    lanes, count = ERH.assign_lanes(spans)
    right = MARGIN + w
    track = {u: right + 18 + (count - k - 1) * 14 for u, k in lanes.items()}
    width = max(track.values(), default=right) + MARGIN
    boxes, ports, starts = [], {}, {}
    y = MARGIN
    for p, label in labels.items():
        lines = ERH.wrap(label, w - 2 * PAD)
        ins = sorted(incoming[p], key=track.get)
        n = len(ins) + bool(outgoing[p])
        h = max(LH * len(lines) + 16, 11 * n + 8)
        boxes += node(p, links[p], (MARGIN, y, w, h), label, lines, "head",
                      number=f"Part {p}")
        port = y + (h - 11 * (n - 1)) / 2
        for u in ins:
            ports[u, p] = port
            port += 11
        starts[p] = port
        y += h + 10
    paths = [arrow(u, v, [(right, starts[u]), (track[u], starts[u]),
                          (track[u], ports[u, v]), (right, ports[u, v])],
                   "part", f"Part {u} → Part {v}") for u, v in edges]
    return width, y - 10 + MARGIN, paths + boxes


def sheet_band(sheets, titles, edges, links, groups=None, split=None):
    """One column per Part by default.  Artin stacks two short Parts and
    splits one long Part.  Keep long arrows above the headings and use
    disjoint lanes for local arrows, adjacent columns and longer spans."""
    groups = groups or [(p,) for p in titles]
    split = split or {}
    members = defaultdict(list)
    for i, s in sheets.items():
        members[s.part].append(i)
    col, rank, first = {}, {}, {}
    ncols = 0
    for group in groups:
        for p in group:
            first[p] = ncols
            k = split.get(p, 1)
            per = -(-len(members[p]) // k)
            for j, i in enumerate(members[p]):
                col[i], rank[i] = ncols + j // per, j % per
        ncols += max(split.get(p, 1) for p in group)

    direct, bridges = set(), {}
    gutters, ports = defaultdict(dict), defaultdict(list)
    for e in edges:
        u, v = e
        c, d = col[u], col[v]
        if c == d and sheets[u].part == sheets[v].part and rank[v] == rank[u] + 1:
            direct.add(e)
            continue
        ports[u, True].append(e)
        ports[v, c == d].append(e)
        if d > c + 1:
            bridges[e] = c + 1, d
            gutters[c + 1][e] = (u,)
            gutters[d][e] = (v,)
        else:
            gutters[c + 1][e] = e

    # Disjoint spans share a horizontal lane above the columns.
    lanes, count = ERH.assign_lanes(bridges)
    level = {e: MARGIN + k * LANE for e, k in lanes.items()}
    top = MARGIN + count * LANE
    bw = 268 if ncols <= 3 else 242
    lines, ys, clusters = {}, {}, {}
    for group in groups:
        y = top
        for p in group:
            heading = ERH.wrap(f"Part {p}. {titles[p]}", bw * split.get(p, 1) - 2 * PAD)
            start = y
            y += LH * len(heading) + 2 * PAD
            ends = {first[p] + j: y for j in range(split.get(p, 1))}
            for i in members[p]:
                s = sheets[i]
                lines[i] = ERH.wrap(f"{s.num}. {s.title}", bw - 4 * PAD)
                n = max(len(ports[i, side]) for side in (False, True))
                h = max(LH * len(lines[i]) + 16, 12 * n + 10)
                ys[i] = ends[col[i]], h
                ends[col[i]] += h + 19
            y = max(ends.values()) - (19 if members[p] else 0) + PAD
            clusters[p] = start, y - start, heading
            y += 24
    height = max(y + h for y, h, _ in clusters.values()) + MARGIN

    # Size each gutter by its actual traffic, without squeezing the labels.
    left, track = [MARGIN], {}
    for g in range(1, ncols + 1):
        local, across = {}, {}
        for e, ids in gutters[g].items():
            low = level[e] if e in level else min(ys[i][0] for i in ids)
            intervals = local if col[e[0]] == col[e[1]] else across
            intervals[e] = low, max(sum(ys[i]) for i in ids)
        # Keep local elbows next to the column, inside the longer routes.
        x = left[-1] + bw
        count = 0
        for intervals in (local, across):
            lanes, used = ERH.assign_lanes(intervals)
            for e, k in lanes.items():
                for i in gutters[g][e]:
                    track[e, i] = x + 12 + (count + k) * LANE
            count += used
        left.append(x + 24 + max(0, count - 1) * LANE)
    width = max(left[-2] + bw, max(track.values(), default=0)) + MARGIN
    box = {i: (left[col[i]] + PAD, y, bw - 2 * PAD, h) for i, (y, h) in ys.items()}

    def middle(i):
        return ys[i][0] + ys[i][1] / 2

    points = {}
    for (i, side), group in ports.items():
        x, y, w, h = box[i]
        px = x + w if side else x

        def order(e):
            other = e[1] if e[0] == i else e[0]
            up = level.get(e, middle(other)) < middle(i)
            distance = abs(track[e, i] - px)
            return (0, distance) if up else (1, -distance)

        for j, e in enumerate(sorted(group, key=order)):
            points[e, i] = px, middle(i) + (j - (len(group) - 1) / 2) * 12

    out = []
    for p, (y, h, heading) in clusters.items():
        x = left[first[p]]
        w = left[first[p] + split.get(p, 1) - 1] + bw - x
        out.append(f'<g class="cl" id="sheets-{p}"><rect x="{x}" y="{y}" '
                   f'width="{w}" height="{h}" rx="8"/></g>')
        out += node(f"heading-{p}", links[p], (x, y, w, LH * len(heading) + PAD),
                    f"Part {p}. {titles[p]}", heading, "heading")
    for e in edges:
        u, v = e
        if e in direct:
            x, y, w, h = box[u]
            pts = [(x + w / 2, y + h), (x + w / 2, box[v][1])]
        else:
            a, b = track[e, u], track[e, v]
            p, q = points[e, u], points[e, v]
            pts = [p, (a, p[1])]
            if e in level:
                pts += [(a, level[e]), (b, level[e])]
            pts += [(b, q[1]), q]
        kind = "tree" if sheets[u].part == sheets[v].part else "dep"
        out.append(arrow(u, v, pts, kind, f"{sheets[u].num} → {sheets[v].num}"))
    for i, s in sheets.items():
        page = s.stem + ".html"
        out += node(i, page, box[i], f"{s.num}. {s.title}", lines[i],
                    "head" if i == members[s.part][0] else "", sheet_progress(page), s.num)
    return width, height, out


STYLE = ERH.STYLE + ERH.CHAIN_STYLE + """
.fc .heading rect { fill: transparent; stroke: none; }
.fc .heading text { font-weight: 600; }
.fc .heading:hover text, .fc .heading:focus text { text-decoration: underline; }
.fc #ah-part { fill: var(--grey, #667585); }
.fc .cl:target rect { stroke: var(--focus, #1d4ed8); stroke-width: 2; }
"""


def svg(title, bands, markers):
    width = max(w for w, _, _ in bands)
    height = sum(h for _, h, _ in bands) + MARGIN * (len(bands) - 1)
    out = [f'<svg class="fc" xmlns="http://www.w3.org/2000/svg" '
           f'viewBox="0 0 {width} {height}" width="{width}" height="{height}" '
           f'aria-label="{escape(title)}"><title>{escape(title)}</title><defs>']
    for k in markers:
        out.append(f'<marker id="ah-{k}" viewBox="0 0 10 10" refX="9" refY="5" '
                   'markerWidth="7" markerHeight="7" orient="auto">'
                   '<path d="M0,1 L10,5 L0,9 z"/></marker>')
    out.append(f'</defs><style>{STYLE}</style>')
    top = 0
    for w, h, body in bands:
        out.append(f'<g transform="translate({(width - w) / 2} {top})">'
                   f'<rect class="band" x="1" y="1" width="{w - 2}" height="{h - 2}" rx="10"/>')
        out.extend(body)
        out.append('</g>')
        top += h + MARGIN
    out.append(f'<script>//<![CDATA[{ERH.SCRIPT}//]]></script>')
    out.append('</svg>')
    return "\n".join(out)


def render_page(area, goal, parts, sheets, titles, declared=None):
    intro = "Select a Part to open its contents."
    jumps = ""
    unit = "sheet"
    rule = "An arrow points to a later sheet that cites it."
    cites = "cites"
    if declared:
        unit, rule, cites = declared["unit"], escape(declared["rule"]), "uses"
    if len(titles) > 1:
        intro = f"An arrow points from a Part to a later Part that {cites} it.  " + intro
        links = " · ".join(f'<a href="#sheets-{p}">{p}</a>' for p in titles)
        jumps = f'<p>Sheets by Part &nbsp; {links}</p>'
    return f"""# Generated by scripts/make-area-flowchart.py
#+TITLE: {goal} map
#+OPTIONS: toc:nil num:nil author:nil date:nil
#+HTML_HEAD: <script type="application/json" id="tex-site-config">{chart_settings()}</script>
#+HTML_HEAD: <script src="tex-site/exercises/exercises.js" defer></script>
#+HTML_HEAD: <style>.erh-map figcaption {{ max-width: 48em; margin: .75em auto; }} .erh-map p {{ text-align: center; }}</style>

[[file:{area}.html][Contents]]

#+BEGIN_EXPORT html
<figure class="fc-fig erh-map">
<figcaption>{intro}</figcaption>
<div style="overflow-x:auto" tabindex="0" role="region" aria-label="Parts">
{svg("Parts", [parts], ("part",))}
</div>
</figure>
<figure class="fc-fig erh-map">
<figcaption>Each box opens a {unit}.  {rule}
We omit an arrow if another path connects the two {unit}s.
Hover over a box or focus it to highlight its arrows.</figcaption>
{jumps}
<div style="overflow-x:auto" tabindex="0" role="region" aria-label="Sheets">
{svg("Sheets", [sheets], ("tree", "dep"))}
</div>
</figure>
#+END_EXPORT
"""


def part_links(guide, area, titles):
    anchors = {}
    for section in re.split(r"^\* ", Path(guide).read_text(encoding="utf-8"), flags=re.M):
        heading = re.match(r"\w+ Part ([IVXLC]+)\.", section)
        if heading:
            anchor = re.search(r"^:CUSTOM_ID:\s+(\S+)", section, re.M)
            if not anchor:
                raise ValueError(f"{guide}: missing CUSTOM_ID for Part {heading[1]}")
            anchors[heading[1]] = anchor[1]
    return {p: f"{area}.html#{anchors[p]}" for p in titles}


def build(guide, outdir):
    source = guide.read_text(encoding="utf-8")
    heading = re.search(r"^\* (\w+) Part I\.", source, re.M)
    if not heading:
        raise ValueError(f"{guide}: missing Part I")
    goal = heading[1]
    area = goal.lower()
    sheets, titles = read_goal_index(guide, goal)
    titles = {p: plain(t) for p, t in titles.items()}
    for sheet in sheets.values():
        sheet.title = plain(sheet.title)
    links = part_links(guide, area, titles)
    uses = read_uses(sheets)
    declared = declared_uses(goal, sheets, uses)
    if declared:
        declared, uses = declared
    between = {(sheets[u].part, sheets[v].part) for v in sheets for u in uses[v]
               if sheets[u].part != sheets[v].part}
    parts = part_band(titles, [(u, v) for u in titles for v in titles if (u, v) in between], links)
    band = sheet_band(sheets, titles, reduce_uses(sheets, uses), links)
    path = outdir / f"{area}-flowchart"
    drawing = svg(f"{goal} map", [parts, band], ("part", "dep", "tree"))
    path.with_suffix(".svg").write_text(drawing + "\n", encoding="utf-8")
    path.with_suffix(".org").write_text(render_page(area, goal, parts, band, titles, declared), encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("guides", nargs="+", type=Path)
    parser.add_argument("--outdir", type=Path, default=Path("."))
    args = parser.parse_args()
    for guide in args.guides:
        build(guide, args.outdir)
