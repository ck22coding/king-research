# `brief.json` — the content contract

Write the finished brief to `brief.json` before rendering anything. Both
rendering paths read this same file, which is why a brief produced in Copilot
and one produced in Claude carry identical content — only the fidelity of the
final Word formatting differs.

Validate it before rendering:

```
python3 scripts/build_brief.py brief.json --check
```

The checker enforces every limit in `brief-format.md` and prints the exact
violations. On a platform where you cannot run scripts, walk the Validation
Checklist in `SKILL.md` by hand instead — the rules are the same.

## Shape

```json
{
  "company": "Waystar",
  "domain": "waystar.com",
  "company_type": "public",
  "status_line": "Public — NASDAQ: WAY  ·  Lehi, UT / Louisville, KY",
  "as_of": "August 12, 2026",
  "metrics": [
    { "value": "$319.7M", "label": "Q2'26 REVENUE" },
    { "value": "+18%",    "label": "Q2 YOY GROWTH" },
    { "value": "$1.10B",  "label": "FY2025 REVENUE" },
    { "value": "1,453",   "label": "$100K+ ACV CLIENTS" },
    { "value": "~111%",   "label": "NET REV. RETENTION" }
  ],
  "summary": "Waystar provides cloud-based revenue cycle management (RCM) software that …",
  "sections": [
    {
      "slug": "financials",
      "lead_in": "Waystar crossed $1 billion in annual revenue for the first time in fiscal 2025, and quarterly growth has carried into 2026:",
      "bullets": [
        {
          "label": "FY2025",
          "text": "revenue of $1,099.3 million, up 17% year over year.",
          "fact_date": "2026-02-25",
          "sources": ["https://investors.waystar.com/news/fy2025-results"]
        }
      ],
      "closing": "The overall picture is one of strengthening fundamentals …",
      "coverage_note": null
    }
  ],
  "not_covered": [],
  "sources": ["Waystar", "PR Newswire", "Becker's Hospital Review"]
}
```

## Fields

| Field | Type | Notes |
|---|---|---|
| `company` | string | Canonical name, as it should print as the title |
| `domain` | string | The domain researched; used for the identity check |
| `company_type` | `"public"` \| `"private"` | Selects the metric tile set — see `public-vs-private.md` |
| `status_line` | string | Built per `public-vs-private.md`. Separator is `·` with two spaces each side |
| `as_of` | string | Today, written out: `August 12, 2026`. The renderer prefixes "Reflects activity through" |
| `metrics` | array | 3–5 tiles, or `[]` to omit the strip. Never 1–2 |
| `metrics[].value` | string | Exactly as it should print, including `$`, `%`, `~`, commas |
| `metrics[].label` | string | UPPERCASE, short enough to fit one line in a narrow cell |
| `summary` | string | One paragraph, 70–110 words, no bullets |
| `sections` | array | Only sections with content. Order here does not matter — the renderer imposes the fixed order |
| `sections[].slug` | enum | `financials` · `growth_signals` · `acquisitions_partnerships` · `news` · `leadership` · `risk_flags` |
| `sections[].lead_in` | string | One sentence, 12–30 words, **must end with a colon** |
| `sections[].bullets` | array | Counts per `brief-format.md` |
| `bullets[].label` | string | Bold lead-in label, **without** the colon — the renderer adds it |
| `bullets[].text` | string | The rest of the bullet. Label + text together: 8–65 words |
| `bullets[].fact_date` | string | `YYYY-MM-DD`. Mandatory. Drives the freshness gate even when the date is not printed |
| `bullets[].sources` | array | ≥ 1 specific article URL. Never a bare homepage |
| `sections[].closing` | string | 0–60 words. `""` when the lead-in already carries the assessment |
| `sections[].coverage_note` | string \| null | Set only when the section is below a floor. This is what licenses the shortfall |
| `not_covered` | array | Display names of sections omitted for having zero qualifying facts |
| `sources` | array | Distinct publisher **names**, ≥ 8. Not URLs |

## Rules the checker enforces

- Unsourced bullet → rejected. Bare-homepage source → rejected.
- `fact_date` missing or not `YYYY-MM-DD` → rejected.
- Lead-in not ending in a colon → rejected.
- A label that already carries its own colon → rejected (double colons in output).
- Any word budget exceeded → rejected.
- Any word budget **missed** → rejected *unless* `coverage_note` is set on that
  section. That asymmetry is the "hit the floor or say why not" rule: padding to
  reach a floor is worse than declaring the shortfall.
- Fewer than 3 sections → rejected, with a message saying the honest output is a
  statement that reporting is too thin, not a near-empty document.
- Duplicate section slug → rejected.

## Rendering

```
python3 scripts/build_brief.py brief.json                       # <Company>_Company_Brief.docx
python3 scripts/build_brief.py brief.json -o /path/out.docx
```

All formatting is read from `assets/Company_Brief_Template.docx` at render time.
There are no style constants in the script — restyle the template in Word and
the output follows.
