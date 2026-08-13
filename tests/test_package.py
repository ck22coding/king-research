#!/usr/bin/env python3
"""Package integrity checks.

Cheap, but they catch the failure that is most expensive here: a skill that
references a file which is not in the folder. On Claude that surfaces as a
confusing error; on Copilot the model quietly improvises instead, which is
worse -- the brief still appears, just without the rules.

Run:  python3 tests/test_package.py
"""

import json
import re
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PKG = ROOT / "plugins" / "company-brief"
PROBE = ROOT / "tools" / "cowork-probe"

passed = failed = 0


def check(label, cond, detail=""):
    global passed, failed
    if cond:
        passed += 1
        print(f"  ok   {label}")
    else:
        failed += 1
        print(f"  FAIL {label} {detail}")


def frontmatter(skill_md):
    text = skill_md.read_text(encoding="utf-8")
    block = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not block:
        return None, text
    fields = dict(re.findall(r"^([a-z_]+): (.*)$", block.group(1), re.M))
    return fields, text


def main():
    print("\nJSON manifests")
    for rel in (".claude-plugin/marketplace.json",
                "plugins/company-brief/.claude-plugin/plugin.json",
                "tools/cowork-probe/.claude-plugin/plugin.json",
                "tests/fixtures/waystar-brief.json"):
        try:
            json.loads((ROOT / rel).read_text(encoding="utf-8"))
            check(f"{rel} parses", True)
        except Exception as e:
            check(f"{rel} parses", False, f"-- {e}")

    market = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text())
    names = [p["name"] for p in market["plugins"]]
    check("company-brief listed in the marketplace", "company-brief" in names, f"-- {names}")
    for p in market["plugins"]:
        check(f"marketplace source exists: {p['source']}", (ROOT / p["source"]).is_dir())

    print("\nSKILL.md frontmatter")
    for skill_dir in (PKG, PROBE):
        fields, text = frontmatter(skill_dir / "SKILL.md")
        rel = skill_dir.relative_to(ROOT)
        check(f"{rel}: frontmatter present", fields is not None)
        if not fields:
            continue
        # Copilot honours exactly these two keys and ignores the rest; anything
        # else here is dead weight that reads as a promise the host will not keep.
        check(f"{rel}: only name + description", set(fields) == {"name", "description"}, f"-- {set(fields)}")
        check(f"{rel}: name matches folder", fields["name"] == skill_dir.name,
              f"-- {fields['name']} vs {skill_dir.name}")
        check(f"{rel}: name is kebab-case", bool(re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", fields["name"])))
        check(f"{rel}: description <= 1024 chars", len(fields["description"]) <= 1024,
              f"-- {len(fields['description'])}")

    print("\nreferenced files exist")
    _, skill_text = frontmatter(PKG / "SKILL.md")
    referenced = set(re.findall(r"`((?:references|assets|scripts)/[\w./-]+)`", skill_text))
    check("SKILL.md references at least 8 bundled files", len(referenced) >= 8, f"-- {len(referenced)}")
    for rel in sorted(referenced):
        check(f"exists: {rel}", (PKG / rel).exists())

    readme = (PKG / "README.md").read_text(encoding="utf-8")
    for rel in sorted(set(re.findall(r"`((?:references|assets|scripts)/[\w./-]+)`", readme))):
        if "<" in rel:
            continue
        check(f"README path exists: {rel}", (PKG / rel).exists())

    print("\ntemplate integrity")
    tpl = PKG / "assets" / "Company_Brief_Template.docx"
    check("template present", tpl.exists())
    if tpl.exists():
        z = zipfile.ZipFile(tpl)
        check("template has 20 parts", len(z.namelist()) == 20, f"-- {len(z.namelist())}")
        doc = z.read("word/document.xml").decode()
        need = {"COMPANY_NAME", "STATUS_LINE", "AS_OF", "METRIC_VALUE", "METRIC_LABEL",
                "SECTION_HEADING", "SUMMARY", "LEAD_IN", "BULLET_LABEL", "BULLET_TEXT",
                "CLOSING", "COVERAGE_NOTE", "SOURCES"}
        found = set(re.findall(r"\{\{([A-Z_]+)\}\}", doc))
        check("every prototype token present", need <= found, f"-- missing {need - found}")
        check("no leftover Waystar content", "Iodine" not in doc and "Alpana" not in doc)

    print("\nshipped package is self-contained")
    # The renderer must not import anything outside the standard library, or it
    # stops working in the sandboxes that have no package manager.
    src = (PKG / "scripts" / "build_brief.py").read_text(encoding="utf-8")
    imports = set(re.findall(r"^(?:import|from) (\w+)", src, re.M))
    stdlib = {"argparse", "json", "re", "sys", "zipfile", "pathlib"}
    check("renderer imports stdlib only", imports <= stdlib, f"-- {imports - stdlib}")
    check("renderer has no absolute paths", "/Users/" not in src)

    # Bytecode from a local test run would otherwise ride along into the zip we
    # upload to Copilot Studio.
    junk = [p.relative_to(PKG) for p in PKG.rglob("*")
            if p.suffix == ".pyc" or p.name == "__pycache__"]
    check("no bytecode in the shipped package", not junk, f"-- {junk}")

    print(f"\n{passed} passed, {failed} failed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
