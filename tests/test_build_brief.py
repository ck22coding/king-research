#!/usr/bin/env python3
"""Tests for the Company Brief renderer.

Run:  python3 tests/test_build_brief.py

Two things are checked:

1. Round-trip -- rendering the approved Waystar brief from brief.json must
   reproduce the source document's structure paragraph for paragraph. This
   tests the renderer independently of research quality: same content in,
   same document out.

2. Budget assertions -- each R1/R2/R3 rule gets a red case (violation is
   caught) and the fixture itself is the green case. The lesson from the old
   runner (ROADMAP 2.1) is that a rule which is never verified against real
   output silently stops holding, so every limit here has a test that fails
   when the limit is removed.
"""

import copy
import json
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
# Importing the renderer would otherwise leave a __pycache__ inside the shipped
# package, which then rides along into the Copilot zip.
sys.dont_write_bytecode = True
sys.path.insert(0, str(ROOT / "plugins" / "company-brief" / "scripts"))
import build_brief  # noqa: E402

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
FIXTURE = ROOT / "tests" / "fixtures" / "waystar-brief.json"
TEMPLATE = ROOT / "plugins" / "company-brief" / "assets" / "Company_Brief_Template.docx"
SOURCE_DOCX = Path.home() / "Downloads" / "Waystar_Company_Brief.docx"

passed = failed = 0


def check(label, cond, detail=""):
    global passed, failed
    if cond:
        passed += 1
        print(f"  ok   {label}")
    else:
        failed += 1
        print(f"  FAIL {label} {detail}")


def signature(docx_path=None, xml_text=None):
    """(kind, text) per body child. kind is para / bullet / table:<cells>."""
    raw = xml_text if xml_text else zipfile.ZipFile(docx_path).read("word/document.xml").decode()
    body = ET.fromstring(raw).find(W + "body")
    out = []
    for c in body:
        if c.tag == W + "tbl":
            out.append(("table", str(len(list(c.iter(W + "tc"))))))
        elif c.tag == W + "p":
            text = "".join((t.text or "") for t in c.iter(W + "t"))
            kind = "bullet" if c.find(W + "pPr/" + W + "numPr") is not None else "para"
            out.append((kind, text.strip()))
    return out


def expect_error(brief, fragment, label):
    errs = build_brief.validate(brief)
    check(label, any(fragment in e for e in errs), f"-- got {errs or 'no errors'}")


def main():
    base = json.loads(FIXTURE.read_text(encoding="utf-8"))

    print("\nvalidation -- green case")
    check("approved brief passes R1-R4", build_brief.validate(base) == [],
          f"-- {build_brief.validate(base)}")

    print("\nvalidation -- red cases")
    b = copy.deepcopy(base); b["sections"][0]["bullets"][0]["sources"] = []
    expect_error(b, "no source link", "unsourced bullet rejected")

    b = copy.deepcopy(base); b["sections"][0]["bullets"][0]["sources"] = ["https://waystar.com"]
    expect_error(b, "bare homepage", "bare homepage rejected")

    b = copy.deepcopy(base); b["sections"][0]["bullets"][0]["fact_date"] = "Aug 2026"
    expect_error(b, "fact_date must be YYYY-MM-DD", "malformed fact_date rejected")

    b = copy.deepcopy(base); b["sections"][0]["bullets"][0]["fact_date"] = ""
    expect_error(b, "fact_date must be YYYY-MM-DD", "missing fact_date rejected")

    b = copy.deepcopy(base); b["sections"][0]["lead_in"] = "Waystar had a strong quarter."
    expect_error(b, "lead_in must end with a colon", "lead-in without colon rejected")

    b = copy.deepcopy(base); b["sections"][0]["lead_in"] = "Revenue grew:"
    expect_error(b, "lead_in is 2 words", "too-short lead-in rejected")

    b = copy.deepcopy(base); b["sections"][0]["bullets"][0]["text"] = "up a lot."
    expect_error(b, "words (label + text)", "too-short bullet rejected")

    b = copy.deepcopy(base); b["sections"][0]["bullets"][0]["text"] = "word " * 80
    expect_error(b, "words (label + text)", "too-long bullet rejected")

    b = copy.deepcopy(base); b["sections"][0]["bullets"][0]["label"] = "FY2025:"
    expect_error(b, "must not include the colon", "label carrying its own colon rejected")

    b = copy.deepcopy(base); b["summary"] = "Too short."
    expect_error(b, "summary is 2 words", "too-short summary rejected")

    b = copy.deepcopy(base); b["metrics"] = base["metrics"][:2]
    expect_error(b, "metric strip has 2 tiles", "2-tile metric strip rejected")

    b = copy.deepcopy(base); b["sources"] = base["sources"][:4]
    expect_error(b, "distinct publishers", "too-few publishers rejected")

    b = copy.deepcopy(base); b["sections"] = base["sections"][:2]
    expect_error(b, "only 2 sections", "near-empty brief rejected")

    b = copy.deepcopy(base); b["sections"].append(copy.deepcopy(b["sections"][0]))
    expect_error(b, "appears more than once", "duplicate section rejected")

    b = copy.deepcopy(base); b["sections"][0]["bullets"].append(copy.deepcopy(b["sections"][0]["bullets"][0]))
    expect_error(b, "max 6", "over-ceiling bullet count rejected")

    print("\nR6 -- floors may be missed, never padded")
    b = copy.deepcopy(base); b["sections"][4]["bullets"] = b["sections"][4]["bullets"][:1]
    expect_error(b, "coverage_note declaring the shortfall", "thin section without a note rejected")

    b = copy.deepcopy(base); b["sections"][4]["bullets"] = b["sections"][4]["bullets"][:1]
    b["sections"][4]["coverage_note"] = "Limited public reporting in the last 6 months - 1 item found."
    errs = [e for e in build_brief.validate(b) if e.startswith("leadership")]
    check("thin section WITH a coverage note accepted", errs == [], f"-- {errs}")

    print("\nround-trip -- rendered structure matches the approved document")
    rendered = build_brief.render(base, TEMPLATE)
    got = signature(xml_text=rendered)
    if SOURCE_DOCX.exists():
        want = signature(docx_path=SOURCE_DOCX)
        check("body child count matches", len(got) == len(want), f"-- got {len(got)}, want {len(want)}")
        mismatches = [(i, w, g) for i, (w, g) in enumerate(zip(want, got)) if w != g]
        check("every paragraph matches kind and text", not mismatches,
              f"-- first 3: {mismatches[:3]}")
    else:
        print(f"  skip source document not at {SOURCE_DOCX}")

    check("23 bullets rendered", sum(1 for k, _ in got if k == "bullet") == 23)
    check("metric strip has 5 cells", ("table", "5") in got)

    print("\nrenderer -- variable tile counts and R6 output")
    for n in (3, 4, 5):
        b = copy.deepcopy(base); b["metrics"] = base["metrics"][:n]
        sig = signature(xml_text=build_brief.render(b, TEMPLATE))
        check(f"{n}-tile strip renders {n} cells", ("table", str(n)) in sig)

    b = copy.deepcopy(base); b["metrics"] = []
    sig = signature(xml_text=build_brief.render(b, TEMPLATE))
    check("no metrics renders no table", not any(k == "table" for k, _ in sig))

    b = copy.deepcopy(base); b["not_covered"] = ["Leadership & People"]
    sig = signature(xml_text=build_brief.render(b, TEMPLATE))
    check("omitted sections are named, not silent",
          any("Not covered this period: Leadership & People." == t for _, t in sig))

    print("\nend-to-end -- CLI writes a valid .docx")
    with tempfile.TemporaryDirectory() as td:
        out = Path(td) / "out.docx"
        r = subprocess.run(
            [sys.executable, str(ROOT / "plugins/company-brief/scripts/build_brief.py"),
             str(FIXTURE), "-o", str(out)],
            capture_output=True, text=True)
        check("CLI exits 0", r.returncode == 0, f"-- {r.stderr}")
        check("output file written", out.exists())
        if out.exists():
            z = zipfile.ZipFile(out)
            check("all 20 parts present", len(z.namelist()) == 20, f"-- {len(z.namelist())}")
            bad = []
            for n in z.namelist():
                if n.endswith((".xml", ".rels")):
                    try:
                        ET.fromstring(z.read(n))
                    except ET.ParseError as e:
                        bad.append((n, e))
            check("every XML part well-formed", not bad, f"-- {bad}")
            title = z.read("docProps/core.xml").decode()
            check("document title set", "Waystar — Company Brief" in title)

        r = subprocess.run(
            [sys.executable, str(ROOT / "plugins/company-brief/scripts/build_brief.py"),
             str(FIXTURE), "--check"], capture_output=True, text=True)
        check("--check exits 0 on a valid brief", r.returncode == 0, f"-- {r.stderr}")

    print(f"\n{passed} passed, {failed} failed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
