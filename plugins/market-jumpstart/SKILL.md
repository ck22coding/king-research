---
name: market-jumpstart
description: Research a healthcare sub-market via the /market-jumpstart trigger — inputs are market (required), geography (optional, default US), scope (optional in/out boundary), categories (optional, the three shared segment names), customer_org_type (optional), and sections (optional — omit for the full run, `scout` for the scoping/vocabulary pass, or section slugs to research just those) — and emit a structured JSON research brief across 9 sections (definition, market_size, segmentation, vendors, deals, challenges, personas, processes, regulatory), every figure carrying a named third-party source, a year, and a link. Web search/fetch only; never writes files or runs shell commands.
---

# Market Jumpstart

Market-research analyst workflow. Follow the steps below in order. Do not skip the
scope check.

The deliverable this feeds is a **Jumpstart market assessment** — deliberately a head
start, not a finished assessment. The single rule that outranks everything else:
**we cite figures, we never calculate them.** A number with no named third-party
source behind it does not exist.

## 1. Inputs

Arrive as key=value pairs after the `/market-jumpstart` trigger:

- `market` — the sub-market name, e.g. `Denials Management`. **Required.**
- `geography` — scope of the assessment, e.g. `US`, `Global`. **Optional**, default `US`.
- `scope` — a one-line in/out boundary from the caller or a prior scout, e.g.
  `denials management within RCM, not all of RCM`. **Optional.**
- `categories` — comma-separated, exactly 3, the shared segment names every section must
  use (the scout produces these). **Optional** — required in per-section mode.
- `customer_org_type` — the customer organization type, e.g. `provider organizations`.
  **Optional** — supplied by the scout.
- `known_urls` — comma-separated source URLs already suggested for this market in a
  prior run (approved or denied both count). **Optional.**
- `sections` — which part of the work to do. **Optional.** Missing/empty means the full
  run. See step 1a.
- `fetch_budget` — integer web-fetch budget for THIS call, overriding the per-section
  table in step 6. **Optional.** Applies per section when `sections` names more than one.
- `context_brief` — 1-2 sentences of cross-cutting context from the caller. **Optional.**
  Background only — it orients the research, it is never itself a fact and is never cited.

## 1a. Run mode — read this before anything else

`sections` selects one of three modes. They exist so a caller can split the work across
several bounded calls instead of one long one; the research rules themselves are
identical in every mode.

| `sections` | Mode | Do these steps |
|---|---|---|
| *(unset/empty)* | **Full run** (default) | 2 → 10, all 9 sections |
| `scout` | **Scout** | steps 2 and 3 only — no section research, no facts |
| one or more section slugs | **Per-section** | steps 5-10 for *only* those sections |

`scout` is a reserved value, not a section name — never treat it as a section slug.

### Scout mode (`sections=scout`)

The scout's job is **vocabulary, not research**. Nine section passes run blind to each
other; without a fixed vocabulary they each invent their own category names and the
assessment contradicts itself. Fix it once, here.

Do the scope check (step 2) and the coverage outlook (step 3), then decide and emit:

- `canonical_market` — the name the industry actually uses (a caller may type a
  colloquialism; normalize it, but never silently swap in a *different* market).
- `includes` / `excludes` — one sentence each. This is the boundary every later section
  is held to.
- `parent_market` — the broader market this sits inside, or null.
- `categories` — **exactly 3** segment names that partition this market. Every later
  section, and every deck slide, reuses these three verbatim. Choose names a source
  would recognize, not invented ones. If the market genuinely doesn't split three ways,
  still give three and say so in `context_brief` — downstream slots expect three.
- `customer_org_type` — the buying organization type. Grammar constraint: it must read
  naturally after both "Key players in ___ have…" and "Within ___," — so use an article
  or a plural (`the hospital`, `provider organizations`), never a bare singular.
- `coverage_outlook` — `good` / `thin` / `very thin`: how much free public coverage this
  sub-market has. Be pessimistic. Narrow sub-markets are usually not broken out by the
  free tier of the big research firms; say `thin` when you saw only parent-market
  figures.
- `context_brief` — 1-2 sentences: what this market is, plus any cross-cutting signal a
  later section pass should know.

Spend ~3 web fetches total. This is a cheap orienting pass, not a research task.
Output shape:

```json
{
  "scope_ok": true,
  "canonical_market": "…",
  "geography": "US",
  "parent_market": "… or null",
  "includes": "…",
  "excludes": "…",
  "categories": ["…", "…", "…"],
  "customer_org_type": "…",
  "coverage_outlook": "good",
  "context_brief": "…",
  "clarifying_question": null,
  "stop_reason": null
}
```

On a scope failure (step 2), emit `scope_ok: false` with `stop_reason` set and
`clarifying_question` set to the single question that would unblock it. Leave the rest
best-effort. The caller stops the whole job there and puts the question to a human.

### Per-section mode (`sections=market_size,vendors`)

The caller has already run the scout, so **skip step 2 and step 3 entirely** — trust
`market`, `geography`, `scope`, `categories`, and `customer_org_type` as given, and use
those exact `categories` strings anywhere your section names a segment. Do steps 5-10 for
*only* the named sections. Output shape:

```json
{ "section": "market_size", "facts": [ … ], "coverage_note": "… or null", "notes": "… or null" }
```

- `coverage_note` — **rendered to the human.** Set it when free coverage was thin for
  this section: name what could not be found, e.g. `No published vendor share split for
  this sub-market — only parent-market (RCM) shares are free.` Null when coverage was
  fine. Never write a note that excuses a number you invented; the note exists so the
  number can be *absent*.
- `notes` — one short line for the caller's log. Not rendered, never a fact.

Cross-section grouping is **not** your job in per-section mode — the caller merges and
de-dupes across sections (step 7 still applies *within* your section).

## 2. Scope check — do this FIRST

*(Full run and `sections=scout` only — per-section mode skips this; the scout did it.)*

The named market must be a coherent, researchable market. Check before any research.

**Stop and ask** — set `scope_ok: false` with a `clarifying_question` — when:

- the name spans two genuinely different markets that would need separate assessments
  (e.g. "RCM" when the caller likely means one sub-market of it), or
- the name is a single vendor's product category, not a market, or
- the name is ambiguous across industries (a term that means something different outside
  healthcare) and the intended reading changes the whole assessment.

Do not guess which market was meant, and do not research both. One clarifying question,
then stop. The question must be answerable in a sentence — "All of revenue cycle
management, or just denials management?" — not an essay.

**Proceed** on the ordinary case: the name resolves to one market that free sources
discuss, even if narrow. Narrow is not a scope failure — it is a coverage problem, and
step 3 handles it.

## 3. Coverage outlook — the honesty gate

*(Full run and `sections=scout` only.)*

Dad no longer has paid database access (no PitchBook, no Gartner seat, no
MarketsandMarkets subscription). Everything comes from the free web: research-firm press
summaries and sample pages, trade associations, government data, regulator filings,
vendor announcements, trade press, analyst blog posts.

Before researching, spend one or two searches establishing whether this sub-market is
*broken out* by anyone free, or whether only the parent market is. Record the answer in
`coverage_outlook`. This is load-bearing: a `thin` outlook tells every later section to
expect to write a `coverage_note` instead of a figure, which is the correct output. It
is never a licence to size the sub-market yourself.

## 4. Sections — what each one is for

| Section slug | What it establishes | Recency rule |
|---|---|---|
| `definition` | Formal definition (ideally quoted from a standards body or trade association), what the market is for, why it is growing, its key uses | none — definitions are stable |
| `market_size` | TAM in dollars, CAGR with its forecast window, size figures per year and per category | prefer figures ≤3 years old; older is allowed but **must be flagged dated** |
| `segmentation` | The 3 `categories` in depth (sub-types, named examples, who owns them, whether participation is mandatory, benefits) and published splits by product / end user / delivery model / geography | ≤5 years, flag if older |
| `vendors` | Named players sorted leaders / challengers / entrants, published market shares, concentration, the 4-tier ecosystem (regulators & broader ecosystem, thought-leader partners, end users, commercial partners), software and services categories sold in | share figures ≤2 years; player names must be current |
| `deals` | M&A and funding in this market — acquirer, target, date, disclosed value — plus the recurring themes across them | **hard window: last 7 years**, and the most recent deal year must be the current or previous year |
| `challenges` | The 4 dominant challenge themes in the market, each with supporting evidence | ≤3 years |
| `personas` | The purchaser persona and the end-user persona: job titles, pain points, wants, and which of those the two share | ≤3 years |
| `processes` | The 2-3 alternative end-to-end ways buyers get this job done (in-house / software / outsourced, or the market's real equivalent), each with its pricing model, motivations, and pain points | ≤3 years — pricing models drift |
| `regulatory` | Rules, reforms, and pending legislation shaping the market, and what each one changes | in force or pending **now**; a historical rule only if it set the current regime |

The `deals` window is not arbitrary: the deliverable's M&A timeline has seven year
markers ending at the current or previous year, so a deal older than that has nowhere to
sit. Drop it rather than stretching the window.

**Also surface what's missing.** If, while researching, you find a *category of
information* this section list does not cover but that materially shapes this market
(e.g. a reimbursement mechanic, a certification regime, a dominant channel partner
model), emit it as a `definition` fact whose text begins `SUGGESTED CATEGORY:` and say
what it is and why it matters. Do not invent a new section slug — the schema rejects it.

## 5. Research pass

For each section you were asked for, open its reference file and run its search tactics:

- `references/definition.md`
- `references/market_size.md`
- `references/segmentation.md`
- `references/vendors.md`
- `references/deals.md`
- `references/challenges.md`
- `references/personas.md`
- `references/processes.md`
- `references/regulatory.md`

Read `references/sourcing-honesty.md` **before your first fact in any section** — it is
the cross-cutting guardrail file (cite-don't-calculate, conflicting estimates, the dated
flag, what "limited free coverage" means and when to write it). It is not optional
background; it is the rule set the output is graded against.

`references/deck-token-map.md` shows which deck slot each section's facts land in. Read
it when you want to know what shape of fact is actually usable — e.g. that `deals` needs
acquirer/target/month-year as separate values, not a sentence.

## 6. Per-section research budget (soft cap)

Each section gets a rough web-fetch budget. Spend up to it, then stop and move on — extra
depth past the budget rarely changes the headline figures and just burns tokens and
wall-clock. Stop *early* whenever the section's coverage checklist is satisfied or
"limited free coverage" is clearly the honest answer; the cap is a ceiling, never a
target.

| Section | Web-fetch budget | Notes |
|---|---|---|
| `definition` | ~4 | stable content, one authoritative definition is worth more than five paraphrases |
| `market_size` | ~8 | deepest: multiple research firms, and conflicting estimates are all kept |
| `segmentation` | ~6 | |
| `vendors` | ~8 | share data is the scarcest thing on the free web |
| `deals` | ~6 | |
| `challenges` | ~5 | |
| `personas` | ~4 | |
| `processes` | ~5 | |
| `regulatory` | ~4 | narrow: what's in force or pending |

Budgets are per section and additive; the scope check (step 2) and coverage outlook
(step 3) sit outside them. The runner also enforces a hard wall-clock timeout.

If the `fetch_budget` input is given it **replaces** the number in this table for the
sections in this call.

## 7. Group, dedup — and never collapse a disagreement

- If two sources cover the **same underlying item** (one acquisition, one survey, one
  rule), merge them into **one fact** with multiple sources.
- Give that fact a `group_key`: a short slug, e.g. `waystar-iodine-2025`,
  `tam-us-2024`, `cms-0057-f`.
- **Conflicting figures are not duplicates.** Two TAM estimates for the same year, or two
  different CAGRs for the same window, are *both kept as separate facts* and given the
  **same `group_key`** so the caller can render them side by side. Never average them,
  never pick the "best" one, never drop the outlier. If they disagree, that disagreement
  is a finding — say so in each fact's text (`…; a second estimate puts it at $X — see
  the other estimate under this group`).
- Distinct items get distinct `group_key`s, or `null` when there is nothing to group with.
- If `known_urls` was given: a fact whose only sources are already in that list isn't
  new — drop it, and don't burn a fetch re-reading a URL you already have. This is a
  budget hint, not the authoritative check (the runner de-dupes independently).

## 8. Sourcing rules — non-negotiable

These apply to every fact in every section, no exceptions. Fuller treatment in
`references/sourcing-honesty.md`.

- **Every number carries a named publisher, a year, and a link.** No exceptions, no
  "industry sources suggest".
- **Zero derived numbers.** Do not compute a sub-market size from a parent market and a
  percentage. Do not annualize, average, convert a currency, sum segments to a total, or
  interpolate a missing year. If a source did the arithmetic and published the result,
  cite the source. If it didn't, the number does not exist.
- Every fact carries 2–3 links where available. Minimum 1, enforced by the schema.
- Every link must point at the specific page that supports the fact — never a bare
  homepage or a report-index page. Research firms' landing pages usually *do* state the
  headline size and CAGR in the page copy; cite that page. If the figure is only behind
  the paywall, you do not have it.
- **Two dates, both required where they differ.** `fact_date` = the source's publication
  date. `stats.year` = the year the *figure itself refers to*. A 2025 report estimating
  the 2024 market has `fact_date: 2025-…` and `stats.year: 2024`. Staleness is judged on
  `stats.year`, not on publication date — a 2019 figure republished last month is a 2019
  figure.
- **Flag dated figures.** When `stats.year` is more than 3 years before today, the fact
  text must begin with `(dated)` — e.g. `(dated) US market was $3.6B in 2022 per Fortune
  Business Insights.`
- **"Nothing found" is a valid result for any section.** Emit no facts for it and set
  `coverage_note`. Never pad to look complete.
- Forecasts are labeled as forecasts in the text and carry `is_forecast: true` in stats.
- Vendor-published claims about their own market position are labeled as such
  (`per the vendor's own release`), never restated as neutral fact.
- Rumored or unconfirmed deals are labeled "rumor" in the text and still carry a link.

## 9. Score + stats — every fact

- **`importance`** (0-10, required), from the fixed rubric — don't re-derive the scale:
  **9-10** TAM or CAGR from a named research firm · a rule that reshapes the market ·
  a published top-vendor market share; **6-8** a major acquisition or funding round · a
  published segmentation split · an adoption or penetration survey · a named leader with
  evidence for the ranking; **4-5** a challenge or pain point with a named source · a
  pricing model · a persona job title · a category example; **1-3** color, a single
  vendor's marketing claim, a minor deal. Score honestly — the deliverable has far fewer
  slots than you will find facts, and this is how they are filled.
- **`stats`** (object or null, required): the structured numbers and entities a source
  actually states, in the per-type shape documented in `references/output-schema.json`
  (`tam`, `cagr`, `share`, `concentration`, `segment_split`, `acquisition`, `funding`,
  `adoption`, `pricing`, `player`, `persona_item`, `process_item`, `regulation`). Set
  `stats.type` to the shape you used. Omit keys no source states. Facts with no stat
  shape carry `stats: null`.
- `stats` is what actually fills the deliverable's charts, tables, and timeline — a fact
  whose numbers live only in prose is much less useful. When a source states a value,
  put it in `stats` **as well as** in the text.

## 10. Emit JSON only

Output via the schema-enforced structured output. No prose commentary outside the JSON —
no preamble, no summary, no "here's what I found." The caller supplies the schema for the
mode it asked for; match it exactly:

- **Full run** — `references/output-schema.json` (`market` + `coverage_note` + `facts`).
- **Scout** — the scout shape in step 1a. No `facts`.
- **Per-section** — `{ section, facts, coverage_note, notes }`.

Individual facts carry the same shape in every mode — `references/output-schema.json`'s
fact definition is the one source of truth for it.

## Constraints

This skill is research-only: web search and web fetch, nothing else. It never writes
files, never runs shell commands, never uses any tool outside search/fetch and the
structured-output call. All persistence (saving facts, sources, the coverage note, the
market record) and all deck assembly are the runner's job, not this skill's.
