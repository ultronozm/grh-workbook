#!/usr/bin/env python3
"""Check workbook links to the pinned Lean source and flag unlinked names."""

import os
from pathlib import Path
import re
import subprocess
import sys
from collections import Counter
from functools import lru_cache

ROOT = Path(__file__).resolve().parents[1]
MATHLIB_DOCS = "https://leanprover-community.github.io/mathlib4_docs/"
# Modules verified in the Mathlib revision in lean/lake-manifest.json.
MATHLIB_MODULES = {
    "Matrix.det_vandermonde_ne_zero_iff": "Mathlib/LinearAlgebra/Vandermonde",
}
IDENT = r"(?:[^\W\d][\w'!?₀-₉]*|«[^»\n]+»)"
NAME = rf"{IDENT}(?:\.{IDENT})*"
REMARK = re.compile(r"\\begin\{leanremark\}(.*?)\\end\{leanremark\}", re.S)
TEX_COMMAND = re.compile(r"\\([A-Za-z]+|[^\n])")
LEAN_TOKEN = re.compile(r'/\-|-\/|--[^\n]*|"(?:(?:\\.)|[^"\\])*"')
MODIFIERS = (r"(?:@\[[^\n]*?\][ \t]*|(?:public|private|protected|noncomputable|"
             r"unsafe|partial|local|scoped|meta|nonrec)[ \t]+)*")
LEAN_COMMAND = re.compile(
    rf"^([ \t]*){MODIFIERS}(?:(namespace|section|end)\b(?:[ \t]+({NAME}))?|"
    rf"(theorem|lemma|def|abbrev|structure|"
    rf"class|inductive|instance|opaque|axiom)\b[ \t\n]+"
    rf"(?:\(priority[ \t]*:=[^\n]*?\)[ \t\n]+)?({NAME})(?=[ \t\n(:{{\[⦃]|$))", re.M
)
MEMBER = re.compile(rf"^([ \t]+){MODIFIERS}(\|[ \t]*)?(?:\[[ \t]*)?"
                    rf"({IDENT})(?=[ \t]*(?:[:({{\[]|$))", re.M)
TOP_LEVEL = re.compile(r"^[^\s]", re.M)
BRACE_TOKEN = re.compile(r"\\(?:[A-Za-z]+|.)|[{}]")
LINK_DEFINITION = re.compile(
    r"\\(?:newcommand|renewcommand|providecommand)\*?\s*\{\\(?:leansrc|leanfile)\}"
)


# These occurrences refer to namespaces or to bindings within a proof.
NON_DECLARATIONS = {
    "20270103T030000": {"hundred", "w242273", "box", "w265918", "w780036", "w598983",
                        "w752587", "w254038", "node", "w321302", "goodReduction",
                        "cover", "house", "short", "v602443"},
    "20270103T040000": {"box"},
    "20270103T050000": {"hx0"},
    "20270103T080000": {"len", "off", "link"},
    "20270103T090000": {"link", "key"},
    "20270103T140000": {"size", "sup", "w775305", "w341588", "drop", "sub", "strip", "Indep"},
    "20270103T150000": {"w336998", "w305471", "Y", "w682678", "w050415"},
    "20270103T180000": {"strip"},
    "20261231T225000": {"w390990", "w767447"},
    "20261231T230000": {"w851296"},
    "20270102T070000": {"convex"},
    "20270102T090000": {"tailTensor"},
    "20261231T201000": {"R", "res", "w167406", "w399316", "w683382"},
    "20261231T202000": {"Z", "w920300.w379801"},
    "20261231T203000": {"approx", "eqv", "fix", "w252960", "w390990", "w668408", "w733139", "zero"},
    "20261231T204000": {"drop", "indep", "strip", "sub", "sup", "w341588", "w597149", "w775305"},
    "20261231T205000": {"w290250", "w810210"},
    "20261231T212000": {"B", "u", "w653813"},
    "20261231T212500": {"w017481", "w391006"},
    "20261231T213000": {"w740982", "w920300.w541013.w415458", "w920300.w541013.w777362"},
    "20270101T190000": {"one", "homog", "intertwines", "kill"},
    "20270101T200000": {"one", "homog", "intertwines", "kill"},
    "20261231T140000": {"v463997", "mean", "w001140", "w418987"},
    "20261231T150000": {"ht", "box"},
    "20261231T160000": {"w908345", "w229224", "w066321"},
    "20261231T190000": {"hH", "hR"},
    "20261125T011000": {"New"},
    "20261125T014500": {"New"},
    "20261126T020430": {"New.OddPart"},
    "20261126T030300": {"New", "P"},
    "20261126T030800": {"h_eq", "h_height", "h_bound"},
    "20261126T031000": {"New.Selmer"},
    "20261126T050600": {"New", "New.Exchange"},
    "20261126T051100": {"h_lower", "h_inner"},
    "20261126T052100": {"New"},
    "20261126T060400": {"New.Selmer"},
    "20261126T060450": {"New.Selmer", "h_agree"},
    "20261126T060600": {"New.Selmer"},
    "20261126T080900": {"New"},
    "20261201T010300": {"New", "Patching", "Selmer"},
}
# The pinned tree imports these declarations from Mathlib or Lean itself.
EXTERNAL_DECLARATIONS = {
    "20261126T040120": {
        "LinearMap.normDet", "LinearMap.normDet_sq", "LinearMap.normDet_nonneg",
        "LinearMap.normDet_sq_eq_det_gram",
    },
    "20261126T040200": {"extendFrom"},
    "20261126T050700": {"false"},
    "20261126T052000": {"none"},
}


def blank(text):
    return re.sub(r"[^\n]", " ", text)


def lean_code(text):
    """Blank comments and string contents without changing line positions."""
    pieces = []
    pos = depth = 0
    while match := LEAN_TOKEN.search(text, pos):
        between = text[pos:match.start()]
        pieces.append(blank(between) if depth else between)
        token = match[0]
        if token.startswith(("/-", "-/")):
            depth = max(0, depth + (1 if token == "/-" else -1))
        elif depth and token.startswith(("--", '"')):
            # Comment text need not follow Lean's string or line-comment syntax.
            pos = match.start() + 1
            pieces.append(" ")
            continue
        pieces.append(blank(token))
        pos = match.end()
    pieces.append(blank(text[pos:]) if depth else text[pos:])
    return "".join(pieces)


def declarations(source):
    """Yield qualified names and their keyword, field or constructor lines."""
    code = lean_code(source)
    scopes = []
    for match in LEAN_COMMAND.finditer(code):
        indentation, scope, label, kind, name = match.groups()
        if scope:
            if scope == "end":
                if scopes:
                    scopes.pop()
            else:
                # Sections nest like namespaces but don't qualify names.
                scopes.append(label if scope == "namespace" else None)
            continue
        if kind == "instance" and name == "where":
            continue
        if name.startswith("_root_."):
            name = name.removeprefix("_root_.")
        else:
            name = ".".join(filter(None, [*scopes, name]))
        yield name, code.count("\n", 0, match.start(4)) + 1
        if kind not in {"structure", "class", "inductive"}:
            continue
        next_command = TOP_LEVEL.search(code, match.end())
        end = next_command.start() if next_command else len(code)
        header = re.search(r"\bwhere\b", code[match.end():end])
        if header is None and kind != "inductive":
            continue
        start = match.end() + (header.end() if header else 0)
        members = [member for member in MEMBER.finditer(code, start, end)
                   if len(member[1]) > len(indentation)]
        if members:
            margin = min(len(member[1]) for member in members)
            for member in members:
                if len(member[1]) == margin and (kind != "inductive" or member[2]):
                    yield f"{name}.{member[3]}", code.count("\n", 0, member.start(3)) + 1
        constructor = re.search(rf"\s*({IDENT})\s*::", code[start:end])
        if constructor:
            yield f"{name}.{constructor[1]}", code.count("\n", 0, start + constructor.start(1)) + 1


def without_comments(text):
    return re.sub(r"\\[%\\]|%[^\n]*", lambda m: blank(m[0]) if m[0][0] == "%" else m[0], text)


def arguments(text, start, count):
    """Read consecutive braced TeX arguments, including nested commands."""
    values = []
    for _ in range(count):
        while start < len(text) and text[start].isspace():
            start += 1
        if start == len(text) or text[start] != "{":
            raise ValueError("missing braced argument")
        depth = 1
        inner = start + 1
        for token in BRACE_TOKEN.finditer(text, inner):
            depth += (token[0] == "{") - (token[0] == "}")
            if depth == 0:
                start = token.end()
                values.append(text[inner:start - 1])
                break
        else:
            raise ValueError("unclosed braced argument")
    return values, start


def literal(text):
    """Read a displayed path or declaration name, without TeX formatting."""
    text = re.sub(r"\\allowbreak(?:\{\})?\s*", "", text.strip())
    text = re.sub(r"\\(?:nolinkurl|texttt|tl|path)\{([^{}]*)\}", r"\1", text)
    text = re.sub(r"\\us\s+", "_", text)
    for tex, character in ((r"\(\beta\)", "β"), (r"\(\omega\)", "ω"),
                           (r"\(\Theta\)", "Θ"), (r"\(\Gamma\)", "Γ"),
                           (r"\(_0\)", "₀")):
        text = text.replace(tex, character)
    return text.replace(r"\_", "_").strip()


def check_sheet(path, read_source, erh):
    sheet_id = path.name[:15]
    warnings = []
    source = without_comments(path.read_text(encoding="utf-8"))
    source = LINK_DEFINITION.sub(lambda match: blank(match[0]), source)
    errors = []

    def diagnostic(offset, message):
        line = source.count("\n", 0, offset) + 1
        return f"{path.name}:{line}: {message}"

    link_spans = []
    counts = Counter()
    for match in TEX_COMMAND.finditer(source):
        command = match[1]
        if command not in {"leansrc", "leanfile", "href"}:
            continue
        if command == "href" and not source[match.end():].lstrip().startswith("{"):
            continue
        try:
            args, end = arguments(source, match.end(), 3 if command == "leansrc" else 2)
        except ValueError as exc:
            errors.append(diagnostic(match.start(), f"\\{command}: {exc}"))
            continue
        target = args[0]
        shown = literal(args[-1]).removeprefix(".")
        if erh and command == "href" and not target.startswith(MATHLIB_DOCS):
            continue
        link_spans.append((match.start(), end))
        if command == "href":
            if not erh:
                continue
            module = MATHLIB_MODULES.get(shown)
            if not module or target != rf"{MATHLIB_DOCS}{module}.html\#{shown}":
                errors.append(diagnostic(match.start(), f"invalid Mathlib link for {shown}"))
            counts["mathlib"] += 1
            continue
        try:
            lines, names = read_source(target)
        except ValueError as exc:
            errors.append(diagnostic(match.start(), str(exc)))
            continue
        counts[command] += 1
        if command == "leanfile":
            continue
        line = int(args[1]) if re.fullmatch(r"[1-9][0-9]*", args[1]) else 0
        if not 1 <= line <= lines:
            errors.append(diagnostic(match.start(), f"{target}:{args[1]}: invalid line number"))
        elif not re.fullmatch(NAME, shown) or not any(
                (name == shown or name.endswith("." + shown)) if erh else
                name.rsplit(".", 1)[-1] == shown.rsplit(".", 1)[-1] for name in names.get(line, ())):
            errors.append(diagnostic(match.start(), f"{target}:{line} does not declare {shown}"))

    for remark in REMARK.finditer(source):
        for match in TEX_COMMAND.finditer(source, remark.start(1), remark.end(1)):
            if match[1] not in {"texttt", "nolinkurl", "path", "tl"}:
                continue
            if any(start <= match.start() < end for start, end in link_spans):
                continue
            try:
                args, _ = arguments(source, match.end(), 1)
            except ValueError as exc:
                errors.append(diagnostic(match.start(), f"\\{match[1]}: {exc}"))
                continue
            shown = literal(args[0])
            if shown in NON_DECLARATIONS.get(sheet_id, ()):
                continue
            if shown in EXTERNAL_DECLARATIONS.get(sheet_id, ()):
                warnings.append(diagnostic(match.start(), f"warning: external Lean declaration {shown}"))
            elif shown.endswith(".lean") or re.fullmatch(NAME, shown.removeprefix(".")):
                errors.append(diagnostic(match.start(), f"unlinked Lean reference {shown}"))
    return counts, errors, warnings


GOALS = {
    "GRH": ("72fead1", "grh/src", "~/work/repos/rh-ref/grh-lean", False),
    "ERH": ("0a7d702", "lean", "~/work/repos/openai/math", True),
    # The Artin sheets cite L. Sernau's rewriting of the Alpoge release.
    "ART": ("6b1a33c", "src", "~/work/repos/rh-ref/sernau-abc-lean", True),
}


def check_goal(sheets, goal):
    revision, directory, default, erh = GOALS[goal]
    clone = Path(os.environ.get(goal + "_LEAN", default)).expanduser()
    if not clone.is_dir() or not (clone / ".git").exists():
        print(f"check-lean-links: warning: Lean clone missing at {clone}", file=sys.stderr)
        return 0

    @lru_cache(maxsize=None)
    def read_source(path):
        if not re.fullmatch(r"(?:[\w'-]+/)*[\w'-]+\.lean", path):
            raise ValueError(f"invalid Lean source path {path!r}")
        result = subprocess.run(
            ["git", "-C", str(clone), "show", f"{revision}:{directory}/{path}"],
            capture_output=True, text=True, encoding="utf-8",
        )
        if result.returncode:
            raise ValueError(f"cannot read {revision}:{directory}/{path} from {clone}")
        names = {}
        for name, line in declarations(result.stdout):
            names.setdefault(line, set()).add(name)
        return len(result.stdout.splitlines()), names

    totals = Counter()
    errors = []
    warnings = []
    for path in sheets:
        counts, problems, external = check_sheet(path, read_source, erh)
        warnings.extend(external)
        totals.update(counts)
        errors.extend(problems)
    for problem in errors + warnings:
        print(problem, file=sys.stderr)
    mathlib = totals["mathlib"]
    print(f"check-lean-links ({goal}): {totals['leansrc']} declaration links, "
          f"{totals['leanfile']} file links and {mathlib} Mathlib link{'s' if mathlib != 1 else ''} "
          f"in {len(sheets)} sheets; {len(errors)} error(s)")
    return int(bool(errors))


def main():
    sheets = sorted(ROOT.glob("*__workbook.tex"))
    # Sheets citing OpenAI's Lean repository (ERH and abc goals) are checked
    # against it, the Artin sheets against Sernau's tree, the rest against GRH.
    def ids(*guides):
        text = "".join((ROOT / name).read_text(encoding="utf-8") for name in guides)
        return set(re.findall(r"^- \[\[file:(\d{8}T\d{6})--", text, re.M))
    erh = ids("20261214T000000--erh-workbook__guide.org", "20270101T000000--abc-workbook__guide.org")
    art = ids("20261231T000000--artin-workbook__guide.org")
    goal = {p: "ERH" if p.name[:15] in erh else "ART" if p.name[:15] in art else "GRH" for p in sheets}
    return int(any([check_goal([p for p in sheets if goal[p] == name], name) for name in GOALS]))


if __name__ == "__main__":
    sys.exit(main())
