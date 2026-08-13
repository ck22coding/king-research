#!/usr/bin/env python3
"""Report whether bundled scripts run, and what the runtime looks like."""

import sys
import zipfile
from pathlib import Path

print("SCRIPT-EXECUTION: yes")
print(f"python: {sys.version.split()[0]}")
print(f"zipfile: {'importable' if zipfile else 'missing'}")

template = Path(__file__).resolve().parent.parent / "assets" / "probe-template.docx"
if template.exists():
    parts = zipfile.ZipFile(template).namelist()
    print(f"template readable: yes ({len(parts)} parts)")
else:
    print(f"template readable: no ({template} not found)")

try:
    import docx  # noqa: F401
    print("python-docx: present (not required)")
except ImportError:
    print("python-docx: absent (fine, the renderer is stdlib-only)")
