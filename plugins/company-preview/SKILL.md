---
name: company-preview
description: Research a company via the /company-preview trigger — inputs are name (required), domain (required), newsroom_url (optional, nullable), and sections (optional — omit for the full run, `scout` for the identity/newsroom/public-private pass, or section slugs to research just those) — and emit a structured JSON research brief across 5 sections (leadership, acquisitions_partnerships, financials, growth_signals, risk_flags), each fact scored for importance and carrying structured stats. Web search/fetch only; never writes files or runs shell commands.
---

# Company Preview

Research analyst workflow. Follow the steps below in order. Do not skip the identity check.

## 1. Inputs

Arrive as key=value pairs after the `/company-preview` trigger:

- `name` — company name. **Required.**
- `domain` — company website domain (e.g. `acme.com`). **Required.**
- `newsroom_url` — the company's press/news page, if already known. **Optional.** Missing, empty, or explicitly `null` all mean "unknown" — treat as null and run newsroom discovery (step 3).
- `known_urls` — comma-separated list of source URLs already suggested for this company in a prior run (accepted or rejected both count). **Optional.** Missing/empty means nothing suggested yet.
- `sections` — which part of the work to do. **Optional.** Missing/empty means the full run (all 5 sections, steps 2-10 in order). See step 1a.
- `fetch_budget` — integer web-fetch budget for THIS call, overriding the per-section table in step 6. **Optional.** Applies per section when `sections` names more than one.
- `company_type` — `public` or `private`, already determined by the caller. **Optional.** When given, skip re-deriving it (use it to decide whether to read `references/private-company-playbook.md`).
- `context_brief` — 1-2 sentences of cross-cutting context about the company from the caller. **Optional.** Background only — it orients the research, it is never itself a fact and is never cited.

## 1a. Run mode — read this before anything else

`sections` selects one of three modes. They exist so a caller can split the work across
several bounded calls instead of one long one; the research rules themselves are
identical in every mode.

| `sections` | Mode | Do these steps |
|---|---|---|
| *(unset/empty)* | **Full run** (default, unchanged) | 2 → 10, all 5 sections |
| `scout` | **Scout** | step 2, step 3, and a public/private call — nothing else |
| one or more section slugs | **Per-section** | steps 5-10 for *only* those sections |

`scout` is a reserved value, not a section name — never treat it as a section slug.

**Scout mode (`sections=scout`).** Do the identity check (step 2) and newsroom discovery
(step 3), classify the company as `public` (listed on a public exchange, files with a
securities regulator) or `private` (everything else, including subsidiaries of public
companies — the operating entity is what's being researched), and write a 1-2 sentence
`context_brief` saying what the company is/does plus any cross-cutting signal a later
section pass should know. Run **no** section research and emit **no** facts. Spend ~2
web fetches total; this is a cheap orienting pass, not a research task. Output shape:

```json
{
  "identity_ok": true,
  "canonical_name": "…",
  "domain": "…",
  "newsroom_url": "… or null",
  "company_type": "public",
  "context_brief": "…",
  "stop_reason": null
}
```

On an identity mismatch, emit `identity_ok: false` with `stop_reason` set to the same
plain-language explanation step 2 describes, and leave the rest best-effort. The caller
stops the whole job there — do not research either company.

**Per-section mode (`sections=growth_signals,financials`).** The caller has already run the scout,
so **skip step 2 (identity check) and step 3 (newsroom discovery) entirely** — trust
`name`, `domain`, and `newsroom_url` as given. Do step 5 (newsroom pass) and step 6
(external pass) for *only* the named sections, then steps 7-9 for the facts you found.
Emit **no `tldr`** (the caller writes it after merging every section) and no
`newsroom_url` (the scout already supplied it). Output shape:

```json
{ "section": "growth_signals", "facts": [ … ], "notes": "… or null" }
```

`notes` is one short line for the caller's log — coverage gaps, why a section came back
empty, anything odd. Not a fact, never rendered. When `sections` names several sections,
the caller supplies a schema that accepts them; follow it.

Cross-section grouping is **not** your job in per-section mode — the caller merges and
de-dupes across sections. Apply step 7's grouping only *within* the section you were
given.

## 2. Identity check — do this FIRST, before any other step

*(Full run and `sections=scout` only — per-section mode skips this; the scout already did it.)*

`name` and `domain` must plausibly be the same company. Check this before touching the newsroom, before any per-section search, before anything else.

- Use what you already know first. Most mismatches are obvious without a search (e.g. a well-known medtech name paired with an unrelated startup's domain).
- Only if genuinely unsure, do one quick lookup (a single WebSearch or WebFetch of the domain) to see what company it resolves to. This check must stay fast — it is a refusal path, not a research task. Do not run newsroom discovery or any section search while resolving this.
- If `name` and `domain` clearly point to different companies: **stop immediately.** Do not proceed to newsroom discovery, the newsroom pass, or any per-section search. Never guess which company was actually meant and never research either company under a guessed identity. Emit schema-valid output:
  - `facts: []`
  - `newsroom_url: null`
  - `tldr`: states the mismatch plainly, e.g. `"STOP: <name> and <domain> do not appear to be the same company — <domain> belongs to <what it actually is>."`
- If they match (including reasonable cases — a holding-company name vs. a product-brand domain that's genuinely the same business, a regional TLD, etc.), proceed to step 3.

## 3. Newsroom discovery (only when `newsroom_url` is null)

*(Full run and `sections=scout` only — per-section mode skips this.)*

- Search for the company's press/newsroom page: `"<domain> press"`, `"<domain> newsroom"`, `"<company> news"`, or check `<domain>/news`, `<domain>/press`, `<domain>/newsroom` directly.
- Put whatever you find in the output `newsroom_url` field, so the runner can save it back. If genuinely nothing exists, set `newsroom_url: null` — do not guess a URL.
- If `newsroom_url` was given as input, skip discovery and echo it back unchanged in the output.

## 4. Sections & freshness windows

The 5 sections and their per-section date windows (2026-07-17 PDF pivot §C — the
windows drive inclusion automatically, so the reader gets the right recency without
curating). A fact whose `fact_date` falls outside its section's window is dropped,
not emitted:

| Section slug | Window |
|---|---|
| `leadership` | last **6 months** |
| `acquisitions_partnerships` | last **12 months** |
| `financials` | public: the most recent quarter · private: the most recent funding round |
| `growth_signals` | last **6 months** |
| `risk_flags` | last **6 months** |

**There is no general news/announcements section, deliberately** (retired 2026-08-12).
File every item by what the event fundamentally **is**, never by how it was announced —
a press release about a partnership is a partnership, not "news". If an item fits none
of the 5, drop it rather than forcing it in.

Routing rules where events could plausibly land in two places:

- A second named organization is the point of the story → `acquisitions_partnerships`.
  This wins over everything else, **including when the announcement reads as a customer
  win, deployment, or go-live.** ("UNC Health selects <company>" is a partnership.)
- FDA clearances/approvals, CMS or payer coverage **wins** → `growth_signals`.
  Recalls, warning letters, coverage **denials**, investigations → `risk_flags`.
  Regulatory items split by which way they cut, not by being regulatory.
- Product launches, clinical/tech milestones, market or geographic expansion,
  contract and customer wins with no named partner, hiring/headcount, conference
  presence → `growth_signals`.
- Earnings, guidance, funding rounds, valuation, capital structure → `financials`.
  A funding round is `financials` even though investors are named organizations.

Emit each event **once**, in exactly one section. Do not also file it elsewhere
"because it's newsworthy" — a duplicate under a second `group_key` survives the
caller's de-dupe and prints twice.

## 5. Newsroom pass

- Read the newsroom's headlines and articles (within the windows above; recent-first).
- Sort each usable item into one of the 5 sections as a candidate fact, using step 4's routing rules. Items that don't fit any section (generic marketing copy, unrelated content, an announcement whose only content is that an announcement happened) are dropped, not forced in — there is no catch-all section to absorb them. In per-section mode, keep only the items that sort into the section(s) you were given and ignore the rest — another call is covering them.
- These are candidates — they still need sourcing per step 8 before they're kept.

## 6. Per-section external pass

For each section you were asked for (all 5 on a full run, otherwise just the ones named in `sections`), open its reference file and run its search tactics for third-party coverage (press, trade publications, regulatory databases, job boards — whatever that section calls for):

- `references/leadership.md`
- `references/acquisitions_partnerships.md`
- `references/financials.md`
- `references/growth_signals.md`
- `references/risk_flags.md`

If the target is privately held (most targets are — see `BUILD.md`), also read `references/private-company-playbook.md` for substitute sources (funding press, job boards, LinkedIn, conference programs, case studies, local business journals) in place of public filings. When `company_type` was given as an input, use it rather than working it out again.

### Per-section research budget (soft cap)

Each section gets a rough web-fetch budget. Spend up to it, then stop and move on — extra depth past the budget rarely changes the top facts and just burns tokens and wall-clock. Stop *early* whenever the coverage checklist is satisfied or "nothing found" is clearly the honest answer; hitting the cap is a ceiling, never a target.

| Section | Web-fetch budget | Notes |
|---|---|---|
| `leadership` | ~4 | narrow 6-month window |
| `growth_signals` | ~6 | widest remit (launches, expansion, regulatory wins, hiring) — took the retired `news` budget |
| `risk_flags` | ~5 | |
| `acquisitions_partnerships` | ~6 | |
| `financials` | ~8 | deepest: filings + funding press |

Budgets are per section and additive; the identity check (step 2), newsroom discovery (step 3), and newsroom pass (step 5) sit outside them. The runner also enforces a hard wall-clock timeout — this budget keeps any single section from eating the whole run before the others get their turn.

If the `fetch_budget` input is given it **replaces** the number in this table for the sections in this call — the caller is driving one section per call and owns the budget. The table is the fallback when the caller says nothing.

## 7. Group + dedup

- If the newsroom pass and the external pass surface the same underlying story (e.g. a funding round covered by both the company's own press release and TechCrunch), merge them into **one fact** with multiple sources, not two facts.
- Give that fact a `group_key`: a short slug, e.g. `<company-slug>-<short-topic>` (`cohere-health-series-c`, `medtronic-fda-clearance-q3`).
- Distinct stories get distinct `group_key`s, or `null` if there's nothing else to group it with. Never reuse a `group_key` across unrelated stories just to fill the field.
- If `known_urls` was given: a fact whose only sources are already in that list isn't new — drop it, and don't burn a search re-fetching a URL you already have. This is a budget hint, not the authoritative check (the runner de-dupes independently) — still report a story if you find it under a genuinely new URL.

## 8. Sourcing rules — non-negotiable

These apply to every fact in every section, no exceptions:

- Every fact carries 2–3 links. Minimum 1, enforced by the schema.
- Every link must point at the specific article/page that supports the fact — never a bare homepage or section-index URL (e.g. `https://news.medtronic.com` on its own). If the specific URL can't be found, don't use the homepage as a stand-in — search for the actual article or drop that source.
- No link → the item is not included. Ever.
- "Nothing found" is a valid result for any section — omit facts for that section entirely. Never pad with filler to look complete.
- Every fact carries a `fact_date` (YYYY-MM-DD). Use the primary source's publication date; if only a month or year is known, use its first day and add "(date approximate)" to the fact text. Never invent day-level precision silently.
- Rumors and unconfirmed reports are labeled "rumor" in the fact text itself, and still carry a source link.
- Private-company financials (revenue, valuation, headcount, growth rate) are labeled as estimates with the source named in the text — never stated as bare fact.
- Zero invented numbers. If you can't cite it, don't state it.

## 9. Score + stats — every fact

- **`importance`** (0-10, required) from the fixed rubric — human taste decides the
  scale, don't re-derive it: **9-10** acquisition / major funding / CEO change /
  layoffs / lawsuit; **6-8** significant partnership, major product launch, large
  contract win, exec hire; **4-5** clinical or regulatory milestone, expansion,
  notable award; **1-3** conference appearance, routine PR, minor personnel note.
  (Report ordering, for context: recency is a hard per-section window gate at
  render time, and the runner re-ranks each section with a dedicated Sonnet
  pass after every enrichment — so the score you emit here is the initial /
  fallback order, not the final word. Score it honestly anyway.)
- **`stats`** (object or null, required): the structured numbers a source actually
  states, in the per-type shape documented in `references/output-schema.json`
  (funding, acquisition, partnership, public_fin, leadership, growth). Omit keys no
  source states — a valuation is only ever set when an article states it outright,
  never derived. Facts with no stat shape (e.g. a risk flag) carry `stats: null`.

## 10. Emit JSON only

Output via the schema-enforced structured output. No prose commentary outside the JSON —
no preamble, no summary, no "here's what I found." The caller supplies the schema for the
mode it asked for; match it exactly:

- **Full run** — `references/output-schema.json` (`newsroom_url` + `tldr` + `facts`).
- **Scout** — the scout shape in step 1a. No `facts`, no `tldr`.
- **Per-section** — `{ section, facts, notes }`. No `tldr`, no `newsroom_url`.

Individual facts carry the same shape in every mode — `references/output-schema.json`'s
fact definition is the one source of truth for it.

On a full run, read `references/tldr-contract.md` before writing the `tldr` field and follow it exactly (sentence 1 = what the company is/does; sentence 2 = trajectory signal from the headlines; sentence 3 only if there's a qualifying acquisition/partnership in the last 3 months). Per-section and scout modes emit no `tldr` at all — the caller writes it once, after merging every section.

## Constraints

This skill is research-only: web search and web fetch, nothing else. It never writes files, never runs shell commands, never uses any tool outside search/fetch and the structured-output call. All persistence (saving facts, sources, newsroom_url, tldr to the database) is the runner's job, not this skill's.
