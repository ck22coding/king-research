#!/usr/bin/env python3
"""Extract the approved Waystar brief into tests/fixtures/waystar-brief.json.

Dev tool, not shipped. The fixture is the golden test: rendering it must
reproduce the approved document's structure, and validating it must pass R1-R4.
If the real document fails our own rules, the rules are wrong -- that is the
point of deriving the fixture from the artefact rather than writing it by hand.

Source links and fact_dates are fixture stand-ins (example.invalid). The .docx
carries neither, and inventing plausible-looking real URLs in test data would be
worse than an obviously fake host.

Usage:  python3 tools/make_fixture.py [source.docx] [dest.json]
"""

import json
import re
import sys
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
SRC = Path(sys.argv[1] if len(sys.argv) > 1 else Path.home() / "Downloads/Waystar_Company_Brief.docx")
DEST = Path(sys.argv[2] if len(sys.argv) > 2 else "tests/fixtures/waystar-brief.json")

SLUG = {
    "FINANCIALS": "financials",
    "GROWTH SIGNALS": "growth_signals",
    "ACQUISITIONS & PARTNERSHIPS": "acquisitions_partnerships",
    "NEWS & ANNOUNCEMENTS": "news",
    "LEADERSHIP & PEOPLE": "leadership",
    "RISK FLAGS": "risk_flags",
}
HEADS = set(SLUG) | {"COMPANY SUMMARY", "SOURCES"}
MONTHS = {m: i for i, m in enumerate(
    "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(), start=1)}


def text_of(el):
    return "".join((t.text or "") for t in el.iter(W + "t"))


def fact_date(label, rest):
    """Best-effort date from the bullet's own wording; the label usually is one."""
    full = f"{label} {rest}"
    m = re.search(r"(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\w* (\d{1,2}), (20\d\d)", full)
    if m:
        return f"{m.group(3)}-{MONTHS[m.group(1)]:02d}-{int(m.group(2)):02d}"
    m = re.search(r"(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\w* (20\d\d)", label)
    if m:
        return f"{m.group(2)}-{MONTHS[m.group(1)]:02d}-01"
    m = re.search(r"Q([1-4]) (20\d\d)", full)
    if m:
        return f"{m.group(2)}-{int(m.group(1)) * 3:02d}-01"
    return "2026-07-01"


def main():
    if not SRC.exists():
        raise SystemExit(f"source not found: {SRC}")
    z = zipfile.ZipFile(SRC)
    body = ET.fromstring(z.read("word/document.xml")).find(W + "body")
    kids = list(body)

    tiles = []
    for tc in kids[4].iter(W + "tc"):
        paras = [text_of(p).strip() for p in tc.findall(W + "p")]
        tiles.append({"value": paras[0], "label": paras[1]})

    brief = {
        "company": "Waystar",
        "domain": "waystar.com",
        "company_type": "public",
        "status_line": text_of(kids[2]).strip(),
        "as_of": text_of(kids[3]).replace("Reflects activity through", "").strip(),
        "metrics": tiles,
        "summary": "",
        "sections": [],
        "not_covered": [],
        "sources": [],
    }

    cur = None
    for c in kids:
        if c.tag != W + "p":
            continue
        t = text_of(c).strip()
        if not t:
            continue
        if t in HEADS:
            cur = t
            if t in SLUG:
                brief["sections"].append(
                    {"slug": SLUG[t], "lead_in": "", "bullets": [], "closing": "", "coverage_note": None}
                )
            continue
        if cur == "COMPANY SUMMARY":
            brief["summary"] = t
            continue
        if cur == "SOURCES":
            brief["sources"] = [s.strip() for s in t.rstrip(".").split(",") if s.strip()]
            continue
        if cur not in SLUG:
            continue
        sec = brief["sections"][-1]
        if c.find(W + "pPr/" + W + "numPr") is not None:
            runs = c.findall(W + "r")
            label = text_of(runs[0]).strip().rstrip(":").strip()
            rest = "".join(text_of(r) for r in runs[1:]).strip()
            stub = re.sub(r"[^a-z0-9]+", "-", label.lower()).strip("-")[:40] or "item"
            sec["bullets"].append({
                "label": label,
                "text": rest,
                "fact_date": fact_date(label, rest),
                "sources": [f"https://example.invalid/fixture/{SLUG[cur]}/{stub}"],
            })
        elif not sec["bullets"]:
            sec["lead_in"] = t
        else:
            sec["closing"] = (sec["closing"] + " " + t).strip()

    DEST.parent.mkdir(parents=True, exist_ok=True)
    DEST.write_text(json.dumps(brief, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(
        f"wrote {DEST}: {len(brief['sections'])} sections, "
        f"{sum(len(s['bullets']) for s in brief['sections'])} bullets, "
        f"{len(brief['sources'])} publishers"
    )


if __name__ == "__main__":
    main()
