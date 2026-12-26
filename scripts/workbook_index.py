"""Index conventions shared by the workbook's build scripts."""
import json
from dataclasses import dataclass
from pathlib import Path
import re


GUIDE = "20261125T012000--grh-workbook__guide.org"

OVERVIEW_LINK = re.compile(
    r"^\[\[file:(?P<id>\d{8}T\d{6})--(?P<slug>[^/\]]+)__workbook\.html\]\[Overview\]\]",
    re.M,
)


def overview_sheet(guide):
    """Read the optional sheet from the navigation line above Part I."""
    match = OVERVIEW_LINK.search(guide)
    return (match["id"], match["slug"]) if match else None


ERH_GUIDE = "20261214T000000--erh-workbook__guide.org"
ARTIN_GUIDE = "20261231T000000--artin-workbook__guide.org"
# The ERH Parts after Zhuang's paper, which have a map of their own.
ZHUANG_PARTS = ("XVIII", "XIX", "XX", "XXI", "XXII")
LINK = re.compile(
    r"^\s*- \[\[file:(?P<id>\d{8}T\d{6})--(?P<slug>[^\]]*?)__workbook\.html\]"
    r"\[(?P<label>[^\]]*)\]\]")
LABEL = re.compile(r"^(?P<num>(?:[A-Z]+ )?[A-Z]*\d+)\.\s+(?P<title>.*)$")


@dataclass
class Sheet:
    id: str
    num: str
    title: str
    part: str
    stem: str = ""  # Empty for a Part in preparation.


def read_erh_index():
    """The ERH Parts and side sheets, without the Parts after Zhuang's paper."""
    sheets, titles = read_goal_index(ERH_GUIDE, "ERH")
    return ({i: s for i, s in sheets.items() if s.part not in ZHUANG_PARTS},
            {p: t for p, t in titles.items() if p not in ZHUANG_PARTS})


def read_artin_index():
    return read_goal_index(ARTIN_GUIDE, "Artin")


def read_zhuang_index():
    """The ERH Parts after Zhuang's paper."""
    sheets, titles = read_goal_index(ERH_GUIDE, "ERH")
    return ({i: s for i, s in sheets.items() if s.part in ZHUANG_PARTS},
            {p: t for p, t in titles.items() if p in ZHUANG_PARTS})


def read_goal_index(guide, goal, named=None):
    """Return sheets by ID and Part titles, including headings still empty.

    The guide's Part headings read "* GOAL Part N. Title".  named maps
    other heading lines, exactly, to Part keys; the title of such a Part is
    the heading's text after "GOAL: "."""
    part_heading = re.compile(rf"^\* {re.escape(goal)} Part ([IVXLC]+)\.\s*(.*)$")
    sheets, titles = {}, {}
    part = None
    for line in Path(guide).read_text(encoding="utf-8").splitlines():
        if line.startswith("* "):
            heading = part_heading.match(line)
            part = None
            if heading:
                part, title = heading.groups()
                # A heading may carry TeX for the PDF book (ERH Part XVIII).
                titles[part] = title.replace("$\\zeta$", "ζ")
            elif line.strip() == "* Side sheets":
                part = "Side sheets"
            elif named and line.strip() in named:
                part = named[line.strip()]
                titles[part] = line.strip().removeprefix(f"* {goal}: ")
            continue
        match = LINK.match(line)
        if not match or not part:
            continue
        ident = match["id"]
        label = LABEL.match(match["label"])
        if not label:
            raise ValueError(f"{guide}: unnumbered sheet {ident}, run tex-site chapters update")
        title = re.sub(r"\$([^$]*)\$", r"\1", label["title"])
        if ident in sheets:
            raise ValueError(f"duplicate sheet {ident}")
        sheets[ident] = Sheet(ident, label["num"], title, part,
                              f'{ident}--{match["slug"]}__workbook')
    return sheets, titles


def chart_settings():
    config = json.loads(Path("config.json").read_text(encoding="utf-8"))
    options = config["modules"]["exercises"]
    chart = {key: options[key] for key in ("sync", "importFrom") if key in options}
    chart["indexPanel"] = False
    return json.dumps({"site": {"id": config["site"]["id"]},
                       "modules": {"exercises": chart}}).replace("<", r"\u003c")


def sheet_progress(page):
    """Reuse the sheet's escaped progress IDs and exclude reviews from totals."""
    if not Path(page).is_file():
        return ""
    source = Path(page).read_text(encoding="utf-8")
    cards = re.findall(r'<div [^>]* data-progress-ids="([^"]+)"([^>]*)>', source)
    if not cards:
        return ""
    ids = ",".join(value for value, attrs in cards)
    review = [i for i, (_, attrs) in enumerate(cards) if "data-progress-review" in attrs]
    return f' data-flowchart-progress="[{ids}]" data-flowchart-review="{json.dumps(review)}"'


def sheet_text(path):
    return re.sub(r"(?<!\\)%.*", "", Path(path).read_text(encoding="utf-8"))


def references(text):
    return (re.findall(r"\\(?:eq|auto|c|C|page|name)?ref\*?\s*\{([^}]+)\}", text)
            + re.findall(r"\\hyperref\s*\[([^]]+)\]", text))


def reference_targets(path, source):
    """Map each complete label in this sheet's scope to the target sheet ID."""
    targets = {}

    def add(prefix, stem, text):
        for label in re.findall(r"\\label\s*\{([^}]+)\}", text):
            key = prefix + label
            if key in targets:
                raise ValueError(f"{path}: ambiguous label {key}")
            targets[key] = stem[:15]

    add("", Path(path).stem, source)
    # The same document loaded twice with the same prefix adds nothing.
    documents = re.findall(r"\\externaldocument\[([^]]*)\]\{([^}]+)\}", source)
    for prefix, stem in dict.fromkeys(documents):
        add(prefix, stem, sheet_text(stem + ".tex"))
    missing = set(references(source)) - targets.keys()
    if missing:
        raise ValueError(f"{path}: unknown references {sorted(missing)}")
    return targets
