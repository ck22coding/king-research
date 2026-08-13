#!/usr/bin/env python3
"""Render brief.json into a Company Brief .docx.

Standard library only -- no python-docx, no pip install. A .docx is a zip of
XML, and of its 20 parts only word/document.xml carries content; the rest
(styles, numbering, fonts, footer) copy across byte-for-byte. That keeps this
script runnable anywhere Python 3.9+ exists: Copilot Studio's container,
Claude's sandbox, a laptop.

All formatting comes from assets/Company_Brief_Template.docx at render time.
The template holds one prototype paragraph per kind, tagged with a {{TOKEN}};
this script clones them. Restyle the template in Word and the output follows --
there are no style constants here to drift out of sync.

Usage:
    python3 build_brief.py brief.json [-o OUT.docx] [--template PATH]
    python3 build_brief.py brief.json --check      # validate only, no render
"""

import argparse
import json
import re
import sys
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
DEFAULT_TEMPLATE = HERE.parent / "assets" / "Company_Brief_Template.docx"

# R2 -- per-section bullet floors and ceilings. Leadership and Acquisitions
# floor at 2 because "only two exec moves happened" is a truthful outcome, not
# a research failure. Ceilings come from the approved brief, which already
# exceeded the old report.ts caps.
SECTION_BULLETS = {
    "financials": (3, 6),
    "growth_signals": (3, 5),
    "news": (3, 5),
    "risk_flags": (3, 5),
    "acquisitions_partnerships": (2, 5),
    "leadership": (2, 4),
}

# Render order (2026-08-12 template): Financials and Growth lead, Leadership
# sits late. Differs from the retired report.ts order on purpose.
SECTION_ORDER = [
    "financials",
    "growth_signals",
    "acquisitions_partnerships",
    "news",
    "leadership",
    "risk_flags",
]

HEADINGS = {
    "financials": "FINANCIALS",
    "growth_signals": "GROWTH SIGNALS",
    "acquisitions_partnerships": "ACQUISITIONS & PARTNERSHIPS",
    "news": "NEWS & ANNOUNCEMENTS",
    "leadership": "LEADERSHIP & PEOPLE",
    "risk_flags": "RISK FLAGS",
}

# R1/R2 word budgets. Measured from the approved brief, not invented:
# sections ran 122-168 words, summary 91, body total 1,002.
SUMMARY_WORDS = (70, 110)
SECTION_WORDS = (110, 200)
LEADIN_WORDS = (12, 30)
# Counted as label + text, the way the bullet actually reads on the page. The
# approved brief ran 10-63 words that way; the ceiling sits just above its
# longest bullet (a 63-word CFO transition) so a legitimately dense leadership
# note is not forced into two bullets.
BULLET_WORDS = (8, 65)
CLOSING_WORDS = (0, 60)
BODY_WORDS = (900, 1300)
METRIC_TILES = (3, 5)

TABLE_WIDTH_DXA = 9360
TAG = re.compile(r"<(/?)([A-Za-z0-9:]+)((?:[^>\"']|\"[^\"]*\"|'[^']*')*?)(/?)>")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def words(text):
    return len((text or "").split())


def escape(s):
    return (s or "").replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def top_level_children(body_xml):
    """Split a <w:body> inner string into its top-level child elements.

    Depth-tracked rather than regex-split because <w:p> nests inside <w:tbl>.
    """
    out, depth, start, start_tag = [], 0, None, None
    for m in TAG.finditer(body_xml):
        closing, tag, _, selfclose = m.groups()
        if selfclose:
            if depth == 0:
                out.append((tag, m.group(0)))
            continue
        if not closing:
            if depth == 0:
                start, start_tag = m.start(), tag
            depth += 1
        else:
            depth -= 1
            if depth == 0:
                out.append((start_tag, body_xml[start : m.end()]))
    return out


def set_texts(xml, *new_texts):
    """Replace each <w:t> body in document order. Count must match exactly."""
    slots = list(re.finditer(r"(<w:t\b[^>]*>)(.*?)(</w:t>)", xml, re.S))
    if len(slots) != len(new_texts):
        raise SystemExit(
            f"template prototype has {len(slots)} text slots, renderer supplied "
            f"{len(new_texts)} -- template and build_brief.py are out of sync"
        )
    out, last = [], 0
    for slot, text in zip(slots, new_texts):
        out.append(xml[last : slot.start()])
        out.append(f'<w:t xml:space="preserve">{escape(text)}</w:t>')
        last = slot.end()
    out.append(xml[last:])
    return "".join(out)


def load_template(path):
    """Return (head, tail, prototypes) extracted from the template docx."""
    doc = zipfile.ZipFile(path).read("word/document.xml").decode("utf-8")
    head_end = doc.index("<w:body>") + len("<w:body>")
    body = doc[head_end : doc.rindex("</w:body>")]
    head, tail = doc[:head_end], doc[doc.rindex("</w:body>") :]

    proto = {}
    for tag, xml in top_level_children(body):
        found = re.findall(r"\{\{([A-Z_]+)\}\}", xml)
        if tag == "w:tbl":
            proto["metrics"] = xml
        elif not found:
            proto.setdefault("spacer", xml) if not re.search(r"<w:t\b", xml) else None
        else:
            key = {
                "COMPANY_NAME": "title",
                "STATUS_LINE": "status",
                "AS_OF": "asof",
                "SECTION_HEADING": "heading",
                "SUMMARY": "summary",
                "LEAD_IN": "leadin",
                "BULLET_LABEL": "bullet",
                "CLOSING": "closing",
                "COVERAGE_NOTE": "note",
                "SOURCES": "sources",
            }.get(found[0])
            if key:
                proto[key] = xml
        if tag == "w:p" and "COMPANY BRIEF" in xml:
            proto["kicker"] = xml

    missing = {"kicker", "title", "status", "asof", "metrics", "heading", "summary",
               "leadin", "bullet", "closing", "note", "sources"} - set(proto)
    if missing:
        raise SystemExit(f"template is missing prototypes for: {', '.join(sorted(missing))}")
    return head, tail, proto


def build_metrics(proto_table, tiles):
    """Clone one metric cell per tile, re-splitting the table width evenly."""
    cell = re.search(r"<w:tc>.*?</w:tc>", proto_table, re.S).group(0)
    head = proto_table[: proto_table.index("<w:tr>")]
    width = TABLE_WIDTH_DXA // len(tiles)
    head = re.sub(
        r"<w:tblGrid>.*?</w:tblGrid>",
        "<w:tblGrid>" + f'<w:gridCol w:w="{width}"/>' * len(tiles) + "</w:tblGrid>",
        head,
        flags=re.S,
    )
    cells = []
    for tile in tiles:
        c = re.sub(r'<w:tcW w:type="dxa" w:w="\d+"\s*/>', f'<w:tcW w:type="dxa" w:w="{width}"/>', cell)
        cells.append(set_texts(c, tile["value"], tile["label"]))
    return head + "<w:tr>" + "".join(cells) + "</w:tr></w:tbl>"


def validate(brief):
    """Enforce R1-R4. Returns a list of fatal problems.

    R6 shapes the asymmetry: exceeding a ceiling is always fatal, but falling
    below a floor is allowed when the section carries a coverage_note. That is
    the "hit the floor OR say why not" rule -- padding to reach a floor would
    violate the tone spec, so declaring the shortfall is the sanctioned escape.
    """
    errs = []

    for field in ("company", "status_line", "as_of", "summary", "sections", "sources"):
        if not brief.get(field):
            errs.append(f"missing required field: {field}")
    if errs:
        return errs

    lo, hi = SUMMARY_WORDS
    n = words(brief["summary"])
    if not lo <= n <= hi:
        errs.append(f"summary is {n} words, must be {lo}-{hi}")

    tiles = brief.get("metrics") or []
    if tiles and not METRIC_TILES[0] <= len(tiles) <= METRIC_TILES[1]:
        errs.append(
            f"metric strip has {len(tiles)} tiles; render {METRIC_TILES[0]}-{METRIC_TILES[1]} "
            "or omit the strip entirely"
        )

    body_total = words(brief["summary"])
    seen = set()
    for sec in brief["sections"]:
        slug = sec.get("slug")
        if slug not in SECTION_BULLETS:
            errs.append(f"unknown section slug: {slug!r}")
            continue
        if slug in seen:
            errs.append(f"section {slug} appears more than once")
        seen.add(slug)

        note = (sec.get("coverage_note") or "").strip()
        bullets = sec.get("bullets") or []
        bmin, bmax = SECTION_BULLETS[slug]
        if len(bullets) > bmax:
            errs.append(f"{slug}: {len(bullets)} bullets, max {bmax}")
        if len(bullets) < bmin and not note:
            errs.append(
                f"{slug}: {len(bullets)} bullets, min {bmin} -- add sourced bullets or a "
                "coverage_note declaring the shortfall (never pad)"
            )

        lead = sec.get("lead_in") or ""
        if not lead.rstrip().endswith(":"):
            errs.append(f"{slug}: lead_in must end with a colon")
        if not LEADIN_WORDS[0] <= words(lead) <= LEADIN_WORDS[1]:
            errs.append(f"{slug}: lead_in is {words(lead)} words, must be {LEADIN_WORDS[0]}-{LEADIN_WORDS[1]}")

        for i, b in enumerate(bullets, 1):
            where = f"{slug} bullet {i}"
            if not (b.get("label") or "").strip():
                errs.append(f"{where}: missing label (bullets open with a bold label and a colon)")
            if b.get("label", "").rstrip().endswith(":"):
                errs.append(f"{where}: label must not include the colon -- the renderer adds it")
            n = words(b.get("label")) + words(b.get("text"))
            if not BULLET_WORDS[0] <= n <= BULLET_WORDS[1]:
                errs.append(f"{where}: {n} words (label + text), must be {BULLET_WORDS[0]}-{BULLET_WORDS[1]}")
            if not b.get("sources"):
                errs.append(f"{where}: no source link -- unsourced claims are dropped, never softened")
            for url in b.get("sources") or []:
                if not re.match(r"https?://", url):
                    errs.append(f"{where}: source is not a URL: {url!r}")
                elif re.match(r"https?://[^/]+/?$", url):
                    errs.append(f"{where}: source is a bare homepage, not a specific article: {url}")
            if not DATE_RE.match(b.get("fact_date") or ""):
                errs.append(f"{where}: fact_date must be YYYY-MM-DD (it drives the freshness gate)")

        closing = sec.get("closing") or ""
        if words(closing) > CLOSING_WORDS[1]:
            errs.append(f"{slug}: closing is {words(closing)} words, max {CLOSING_WORDS[1]}")

        total = words(lead) + sum(words(b.get("text")) + words(b.get("label")) for b in bullets) + words(closing)
        body_total += total
        if total > SECTION_WORDS[1]:
            errs.append(f"{slug}: {total} words, max {SECTION_WORDS[1]}")
        if total < SECTION_WORDS[0] and not note:
            errs.append(
                f"{slug}: {total} words, min {SECTION_WORDS[0]} -- add sourced content or a "
                "coverage_note declaring the shortfall (never pad)"
            )

    if len(brief["sections"]) < 3:
        errs.append(
            f"only {len(brief['sections'])} sections have content; below 3 the honest output is a "
            "statement that public reporting is too thin for a brief, not a near-empty document"
        )
    if body_total > BODY_WORDS[1]:
        errs.append(f"body is {body_total} words, max {BODY_WORDS[1]} -- drop lowest-ranked bullets first")
    if body_total < BODY_WORDS[0] and not any((s.get("coverage_note") or "").strip() for s in brief["sections"]):
        errs.append(f"body is {body_total} words, min {BODY_WORDS[0]}")

    if len(brief["sources"]) < 8:
        errs.append(f"{len(brief['sources'])} distinct publishers in SOURCES, min 8")
    return errs


def render(brief, template):
    head, tail, p = load_template(template)
    out = [
        p["kicker"],
        set_texts(p["title"], brief["company"]),
        set_texts(p["status"], brief["status_line"]),
        set_texts(p["asof"], f"Reflects activity through {brief['as_of']}"),
    ]
    tiles = brief.get("metrics") or []
    if tiles:
        out.append(build_metrics(p["metrics"], tiles))
    out.append(p.get("spacer", ""))

    out.append(set_texts(p["heading"], "COMPANY SUMMARY"))
    out.append(set_texts(p["summary"], brief["summary"]))

    by_slug = {s["slug"]: s for s in brief["sections"]}
    for slug in SECTION_ORDER:
        sec = by_slug.get(slug)
        if not sec:
            continue
        out.append(set_texts(p["heading"], HEADINGS[slug]))
        out.append(set_texts(p["leadin"], sec["lead_in"]))
        for b in sec.get("bullets") or []:
            out.append(set_texts(p["bullet"], f"{b['label']}: ", b["text"]))
        if (sec.get("closing") or "").strip():
            out.append(set_texts(p["closing"], sec["closing"]))
        if (sec.get("coverage_note") or "").strip():
            out.append(set_texts(p["note"], sec["coverage_note"]))

    # R6: an omitted section is named, never silently absent.
    not_covered = brief.get("not_covered") or []
    if not_covered:
        out.append(set_texts(p["note"], "Not covered this period: " + ", ".join(not_covered) + "."))

    out.append(set_texts(p["heading"], "SOURCES"))
    out.append(set_texts(p["sources"], ", ".join(brief["sources"]) + "."))
    return head + "".join(out) + tail


def write_docx(template, dest, document_xml, title):
    src = zipfile.ZipFile(template)
    core = src.read("docProps/core.xml").decode("utf-8")
    core = re.sub(r"<dc:title>.*?</dc:title>", f"<dc:title>{escape(title)}</dc:title>", core, flags=re.S)
    dest.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(dest, "w", zipfile.ZIP_DEFLATED) as out:
        for item in src.infolist():
            if item.filename.endswith("/"):
                continue
            if item.filename == "word/document.xml":
                out.writestr(item, document_xml)
            elif item.filename == "docProps/core.xml":
                out.writestr(item, core)
            else:
                out.writestr(item, src.read(item.filename))


def main(argv=None):
    ap = argparse.ArgumentParser(description="Render brief.json into a Company Brief .docx")
    ap.add_argument("brief", help="path to brief.json")
    ap.add_argument("-o", "--out", help="output .docx (default: <Company>_Company_Brief.docx)")
    ap.add_argument("--template", default=str(DEFAULT_TEMPLATE))
    ap.add_argument("--check", action="store_true", help="validate only, do not render")
    args = ap.parse_args(argv)

    brief = json.loads(Path(args.brief).read_text(encoding="utf-8"))
    errs = validate(brief)
    if errs:
        print(f"brief.json failed validation ({len(errs)} problem(s)):", file=sys.stderr)
        for e in errs:
            print(f"  - {e}", file=sys.stderr)
        return 1
    if args.check:
        print("brief.json passes R1-R4")
        return 0

    template = Path(args.template)
    if not template.exists():
        raise SystemExit(f"template not found: {template}")
    dest = Path(args.out) if args.out else Path(
        re.sub(r"[^\w]+", "_", brief["company"]).strip("_") + "_Company_Brief.docx"
    )
    write_docx(template, dest, render(brief, template), f"{brief['company']} — Company Brief")
    print(f"wrote {dest}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
