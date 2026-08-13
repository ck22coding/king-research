---
name: company-brief
description: Research a public or private company and produce a two-page Company Brief as a Word document, covering financials, growth signals, acquisitions and partnerships, news, leadership, and risk flags, with every claim carrying a dated third-party source link. Use when asked for a company brief, a company update, a company research summary, a briefing document on a specific company, or a written profile of a company before a meeting, call, or pitch. Needs a company name and website domain.
---

# Company Brief

Produce a two-page executive brief on one company: what it is, how it is
performing, where it is investing, what it has bought or partnered on, what it
has announced, who is running it, and what could go wrong. Every claim carries a
dated link to a specific article.

This is a research task with a fixed output format. The format is not
negotiable — it is what the reader's team already reviews.

## Before Starting

You need two inputs:

- **`name`** — the company name. **Required.**
- **`domain`** — the company website domain, e.g. `waystar.com`. **Required.**
- **`newsroom_url`** — the press or news page, if already known. Optional.

If either required input is missing, ask for it. Do not guess a domain from a
name — the domain is what proves you are researching the right company.

Read `references/brief-format.md` before writing anything. It carries the
layout, the word budgets, the sourcing floors, and the tone rules, and
`scripts/build_brief.py` enforces them.

## Output Structure

Two artefacts, in this order:

1. **`brief.json`** — the finished content. Shape is in
   `references/brief-schema.md`. Both rendering paths read this file, so it is
   what guarantees identical content whichever platform you are on.
2. **`<Company>_Company_Brief.docx`** — the deliverable, rendered from
   `brief.json` against `assets/Company_Brief_Template.docx`.

The document has a header block, a 3–5 tile metric strip, seven sections in a
fixed order, and a SOURCES line. Full anatomy is in `references/brief-format.md`.

## Step 1: Scout the company

Do this first, before any section research.

1. **Identity check.** `name` and `domain` must plausibly be the same company.
   Use what you already know; only search if genuinely unsure, and keep it to one
   lookup. If they are clearly different companies, **stop**. Say which company
   the domain actually belongs to. Never guess which company was meant and never
   research either one under a guessed identity.
2. **Classify** as `public` (listed on an exchange, files with a securities
   regulator) or `private` (everything else, including subsidiaries of public
   companies — the operating entity is what you are researching).
3. **Collect** the exchange and ticker if public, headquarters location(s), and
   the newsroom URL if `newsroom_url` was not supplied. If no newsroom exists,
   leave it null — never guess a URL.
4. **Write one or two sentences** on what the company does. This orients the
   section research and becomes the spine of COMPANY SUMMARY.

Spend roughly two web fetches here. It is an orienting pass, not research.

## Step 2: Research the six sections

**If you can dispatch parallel subagents, run one per section** — six at once,
each given the section's reference file, its window, and its fetch budget. **If
you cannot, work through them sequentially.** Same rules, same budgets, same
output either way; only the wall-clock differs.

| Section | Window | Fetch budget | Reference file |
|---|---|---|---|
| `financials` | most recent quarter (public) / round (private) | ~8 | `references/financials.md` |
| `acquisitions_partnerships` | last 12 months | ~6 | `references/acquisitions_partnerships.md` |
| `news` | last 6 months | ~6 | `references/news.md` |
| `risk_flags` | last 6 months | ~5 | `references/risk_flags.md` |
| `growth_signals` | last 3 months | ~4 | `references/growth_signals.md` |
| `leadership` | last 6 months | ~4 | `references/leadership.md` |

For a **private** company, also read `references/private-company-playbook.md` —
it carries the substitute sources and the exact estimate-labelling format.

The budget is a ceiling, never a target. Stop early when the section is covered
or when "nothing found" is clearly the honest answer.

Start each section at the company's own newsroom, then go to third-party
coverage. Merge newsroom and third-party coverage of the same story into **one
bullet with several sources** — never two bullets.

## Step 3: Enforce the sourcing gate

Before anything reaches `brief.json`, drop every item that fails:

- No link, or only a bare homepage / section-index link → **drop it**. Find the
  specific article or lose the claim. Never soften an unsourced claim into a
  hedge.
- No determinable date → **drop it**. A fact that cannot prove its freshness
  cannot pass the window gate.
- Outside its section's window → **drop it** (`financials` excepted; see
  `references/brief-format.md`).
- A number no source states → **drop the number**, not just the citation.

"Nothing found" is a valid result for any section. Never pad to look complete.

## Step 4: Build the metric strip

Pick 3–5 tiles from the priority list in `references/public-vs-private.md` —
different lists for public and private companies. Take them from the top and
skip any the sources do not state.

**Never compute a tile.** No deriving growth from two revenue figures, no summing
rounds, no inferring valuation. Below 3 sourced tiles, omit the strip entirely.

## Step 5: Write brief.json

Follow `references/brief-schema.md` exactly.

Each section is **lead-in → bullets → closing**:

- **Lead-in**: one sentence, 12–30 words, ending in a colon, stating the
  through-line the bullets evidence.
- **Bullets**: each with a short bold `label` (written without the colon) and
  `text`. Label + text together: 8–65 words.
- **Closing**: 0–60 words carrying the assessment. Omit it when the lead-in is
  already evaluative — Risk Flags in the reference brief has no closing for
  exactly this reason.

Write COMPANY SUMMARY as one 70–110 word paragraph with no bullets: what the
company does, then the trajectory the sections evidence.

Follow the TONE section of `references/brief-format.md`. It is the difference
between a brief that reads like research and one that reads like a press release.

## Step 6: Render the document

**If you can execute bundled scripts:**

```
python3 scripts/build_brief.py brief.json --check   # validate first
python3 scripts/build_brief.py brief.json           # writes the .docx
```

`--check` prints every budget or sourcing violation. Fix them in `brief.json`
and re-run. Never edit the rendered document to satisfy a rule — fix the source.

**If you cannot execute scripts:** open
`assets/Company_Brief_Template.docx`, and fill it from `brief.json`. The
template holds one prototype paragraph of each kind, marked with a `{{TOKEN}}`.
Duplicate a prototype for each item you need and replace its text, keeping the
existing formatting:

| Token | Fill with | Repeat |
|---|---|---|
| `{{COMPANY_NAME}}` | `company` | once |
| `{{STATUS_LINE}}` | `status_line` | once |
| `{{AS_OF}}` | `Reflects activity through <as_of>` | once |
| `{{METRIC_VALUE}}` / `{{METRIC_LABEL}}` | each `metrics[]` entry | one table cell per tile; delete unused cells |
| `{{SECTION_HEADING}}` | each section heading, then `SOURCES` | once per section |
| `{{SUMMARY}}` | `summary` | once |
| `{{LEAD_IN}}` | `lead_in` | once per section |
| `{{BULLET_LABEL}}` / `{{BULLET_TEXT}}` | each bullet; add `: ` after the label | once per bullet |
| `{{CLOSING}}` | `closing` | once per section that has one |
| `{{COVERAGE_NOTE}}` | `coverage_note`, and the `not_covered` line | as needed |
| `{{SOURCES}}` | `sources` joined with `, `, ending in a period | once |

Then walk the Validation Checklist by hand — on this path nothing checks it for
you.

Deliver the `.docx`. Export a PDF as well only if the reader asks.

## Rules

- **Zero invented numbers.** If you cannot cite it, do not state it.
- **Every bullet carries at least one link to a specific article**, two for any
  estimate, rumour, or contested figure. Bare homepages are never acceptable.
- **Never pad to reach a floor.** Hit it, or set `coverage_note` and say why not.
  Padding manufactures prose the facts do not support.
- **Omissions are visible.** A section with zero qualifying facts is left out of
  `sections` and named in `not_covered`, never silently absent.
- **Section order is fixed** and is not the order you researched in.
- **Rumours are labelled "rumor"** in the bullet text and still carry links.
- **Private-company financials and headcounts are labelled as estimates** with
  the source named — never stated as bare fact.
- **When sources disagree, cite both and give the range.** Never average
  silently; the disagreement is the finding.
- **Company-published sources** are usable but must be labelled as such in the
  text, and can never be the only support for a financial or growth claim.
- **Stop on an identity mismatch.** Do not research either company.
- If fewer than three sections have content, do not ship a near-empty document.
  Say plainly that public reporting on this company is too thin for a brief, and
  list what you did find.

## Examples

**Lead-in** (12–30 words, ends with a colon, states the through-line):

> Waystar is shifting from a claims-payments vendor toward a unified
> clinical-and-financial AI platform through one major acquisition and two
> expanding partnerships:

**Bullet** (bold label, no colon in `label`, 8–65 words including the label):

```json
{
  "label": "Iodine Software (closed Oct 1, 2025)",
  "text": "a $1.25 billion deal ($625 million cash plus ~16.75 million shares) that adds clinical-intelligence software used by more than 1,000 hospitals and expands the addressable market by more than 15%, per the company's estimate.",
  "fact_date": "2025-10-01",
  "sources": ["https://www.waystar.com/newsroom/waystar-completes-iodine-acquisition"]
}
```

**Closing** (assessment, not a recap):

> Collectively the moves address an integration gap that 86% of finance leaders
> say they still lack, per Waystar's own June 2026 research — though integration
> workload from the Iodine deal could slow new-vendor onboarding decisions
> through H2 2026, per January 2026 reporting.

**Thin section** — one sourced fact where the floor is two:

```json
{
  "slug": "leadership",
  "lead_in": "One executive change was disclosed in the period, with no other named moves reported:",
  "bullets": [ { "label": "CFO", "text": "…", "fact_date": "2026-06-02", "sources": ["…"] } ],
  "closing": "",
  "coverage_note": "Limited public reporting in the last 6 months — 1 item found."
}
```

## Validation Checklist

Before delivering, verify every line. On the scripted path
`python3 scripts/build_brief.py brief.json --check` checks items 1–12; on the
Word path, check them yourself.

- [ ] `name` and `domain` resolve to the same company
- [ ] Every bullet has at least one source URL pointing at a specific article
- [ ] No source URL is a bare homepage or section index
- [ ] Every bullet has a `fact_date` in `YYYY-MM-DD`
- [ ] Every fact falls inside its section's window (`financials` excepted)
- [ ] Every lead-in is one sentence, 12–30 words, ending in a colon
- [ ] Every `label` is written without a trailing colon
- [ ] Every bullet is 8–65 words counting label and text together
- [ ] Bullet counts are within each section's min/max
- [ ] COMPANY SUMMARY is 70–110 words with no bullets
- [ ] Body total is 900–1,300 words
- [ ] SOURCES lists at least 8 distinct publisher names, no URLs
- [ ] Metric strip has 3–5 tiles, or none at all
- [ ] No metric tile was computed, derived, or inferred
- [ ] Every section below a floor carries a `coverage_note`; nothing was padded
- [ ] Every omitted section is named in `not_covered`
- [ ] Private-company figures are labelled as estimates with the source named
- [ ] No marketing language, no unsupported adjectives, no filler
- [ ] The rendered document fits two pages

## References

- `references/brief-format.md` — layout, word budgets, sourcing floors, dates, tone
- `references/brief-schema.md` — the `brief.json` contract
- `references/public-vs-private.md` — status line, metric tiles, and sources by company type
- `references/private-company-playbook.md` — substitute sources and estimate labelling
- `references/financials.md`, `growth_signals.md`, `acquisitions_partnerships.md`,
  `news.md`, `leadership.md`, `risk_flags.md` — per-section search tactics
- `assets/Company_Brief_Template.docx` — the formatting source of truth
- `scripts/build_brief.py` — validator and renderer
