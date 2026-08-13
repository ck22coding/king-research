#!/usr/bin/env python3
"""Derive assets/Company_Brief_Template.docx from the approved Waystar brief.

Dev tool, not shipped in the skill package. It exists so the binary template is
reproducible: every style, colour and size in the template comes from the real
document Dad approved, never from hand-authored XML.

The template keeps ONE prototype paragraph of each kind, its text swapped for a
{{TOKEN}}. scripts/build_brief.py clones those prototypes at render time, so the
template is the single source of formatting truth -- edit it in Word and the
renderer follows automatically.

Usage:  python3 tools/make_template.py [source.docx] [dest.docx]
"""

import re
import shutil
import sys
import zipfile
from pathlib import Path

SRC = Path(sys.argv[1] if len(sys.argv) > 1 else Path.home() / "Downloads/Waystar_Company_Brief.docx")
DEST = Path(sys.argv[2] if len(sys.argv) > 2 else "plugins/company-brief/assets/Company_Brief_Template.docx")

# Body-child indices in the source document. Verified against the approved file;
# make_template asserts the text at each index so a changed source fails loudly
# instead of silently producing a template built from the wrong paragraphs.
PROTOTYPES = {
    0: ("kicker", "COMPANY BRIEF"),
    1: ("title", "Waystar"),
    2: ("status", "Public — NASDAQ"),
    3: ("asof", "Reflects activity through"),
    4: ("metrics", "$319.7M"),
    5: ("spacer", ""),
    6: ("heading", "COMPANY SUMMARY"),
    7: ("summary", "Waystar provides cloud-based"),
    9: ("leadin", "Waystar crossed $1 billion"),
    10: ("bullet", "FY2025:"),
    16: ("closing", "The overall picture"),
    49: ("sources", "Waystar, PR Newswire"),
}

TAG = re.compile(r"<(/?)([A-Za-z0-9:]+)((?:[^>\"']|\"[^\"]*\"|'[^']*')*?)(/?)>")


def top_level_children(body_xml):
    """Split a <w:body> inner string into its top-level child elements.

    Returns [(tag, xml)]. Depth-tracked rather than regex-matched because
    <w:p> nests inside <w:tbl> and a naive split would tear tables apart.
    """
    out, depth, start = [], 0, None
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
                out.append((start_tag, body_xml[start:m.end()]))
    return out


def set_texts(xml, *new_texts):
    """Replace the content of each <w:t> in document order.

    Asserts the count matches so a prototype that gains or loses a run breaks
    the build instead of silently dropping a token.
    """
    slots = list(re.finditer(r"(<w:t\b[^>]*>)(.*?)(</w:t>)", xml, re.S))
    if len(slots) != len(new_texts):
        raise SystemExit(f"expected {len(new_texts)} <w:t> slots, found {len(slots)} in: {xml[:120]}")
    out, last = [], 0
    for slot, text in zip(slots, new_texts):
        out.append(xml[last:slot.start()])
        out.append(f'<w:t xml:space="preserve">{escape(text)}</w:t>')
        last = slot.end()
    out.append(xml[last:])
    return "".join(out)


def escape(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def main():
    if not SRC.exists():
        raise SystemExit(f"source not found: {SRC}")
    src_zip = zipfile.ZipFile(SRC)
    doc = src_zip.read("word/document.xml").decode("utf-8")

    head_end = doc.index("<w:body>") + len("<w:body>")
    head, body_inner = doc[:head_end], doc[head_end : doc.rindex("</w:body>")]
    tail = doc[doc.rindex("</w:body>") :]

    children = top_level_children(body_inner)
    proto = {}
    for idx, (name, expect) in PROTOTYPES.items():
        tag, xml = children[idx]
        text = "".join(re.findall(r"<w:t\b[^>]*>(.*?)</w:t>", xml, re.S))
        if expect and expect not in text:
            raise SystemExit(f"index {idx} expected {expect!r}, found {text[:60]!r} -- source document changed")
        proto[name] = xml

    # One metric cell, widened to full table width at render time.
    cell = re.search(r"<w:tc>.*?</w:tc>", proto["metrics"], re.S).group(0)
    cell = set_texts(cell, "{{METRIC_VALUE}}", "{{METRIC_LABEL}}")
    table_open = proto["metrics"][: proto["metrics"].index("<w:tr>")]
    metrics = table_open + "<w:tr>" + (cell * 5) + "</w:tr></w:tbl>"

    # The coverage note reuses the italic-grey run of the as-of line, minus the
    # navy rule that closes the header block.
    note = re.sub(r"<w:pBdr>.*?</w:pBdr>", "", proto["asof"], flags=re.S)
    note = note.replace('<w:spacing w:after="140"/>', '<w:spacing w:after="108"/>')
    note = set_texts(note, "{{COVERAGE_NOTE}}")

    new_body = "".join([
        set_texts(proto["kicker"], "COMPANY BRIEF"),
        set_texts(proto["title"], "{{COMPANY_NAME}}"),
        set_texts(proto["status"], "{{STATUS_LINE}}"),
        set_texts(proto["asof"], "{{AS_OF}}"),
        metrics,
        proto["spacer"],
        set_texts(proto["heading"], "{{SECTION_HEADING}}"),
        set_texts(proto["summary"], "{{SUMMARY}}"),
        set_texts(proto["leadin"], "{{LEAD_IN}}"),
        set_texts(proto["bullet"], "{{BULLET_LABEL}}", "{{BULLET_TEXT}}"),
        set_texts(proto["closing"], "{{CLOSING}}"),
        note,
        set_texts(proto["sources"], "{{SOURCES}}"),
    ])

    core = src_zip.read("docProps/core.xml").decode("utf-8")
    core = re.sub(r"<dc:title>.*?</dc:title>", "<dc:title>Company Brief</dc:title>", core, flags=re.S)

    DEST.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(DEST, "w", zipfile.ZIP_DEFLATED) as out:
        for item in src_zip.infolist():
            if item.filename.endswith("/"):
                continue
            if item.filename == "word/document.xml":
                out.writestr(item, head + new_body + tail)
            elif item.filename == "docProps/core.xml":
                out.writestr(item, core)
            else:
                out.writestr(item, src_zip.read(item.filename))
    print(f"wrote {DEST} ({DEST.stat().st_size:,} bytes) from {SRC.name}")


if __name__ == "__main__":
    main()
