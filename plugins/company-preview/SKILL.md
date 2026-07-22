---
name: company-preview
description: Research a company via the /company-preview trigger — inputs are name (required), domain (required), newsroom_url (optional, nullable) — and emit a structured JSON research brief across 8 sections (leadership, news, money, growth_signals, regulatory, risk_flags, segmentation, market_sizing). Web search/fetch only; never writes files or runs shell commands.
---

# Company Preview

Research analyst workflow. Follow the steps below in order. Do not skip the identity check.

## 1. Inputs

Arrive as key=value pairs after the `/company-preview` trigger:

- `name` — company name. **Required.**
- `domain` — company website domain (e.g. `acme.com`). **Required.**
- `newsroom_url` — the company's press/news page, if already known. **Optional.** Missing, empty, or explicitly `null` all mean "unknown" — treat as null and run newsroom discovery (step 3).
- `known_urls` — comma-separated list of source URLs already suggested for this company in a prior run (accepted or rejected both count). **Optional.** Missing/empty means nothing suggested yet.

## 2. Identity check — do this FIRST, before any other step

`name` and `domain` must plausibly be the same company. Check this before touching the newsroom, before any per-section search, before anything else.

- Use what you already know first. Most mismatches are obvious without a search (e.g. a well-known medtech name paired with an unrelated startup's domain).
- Only if genuinely unsure, do one quick lookup (a single WebSearch or WebFetch of the domain) to see what company it resolves to. This check must stay fast — it is a refusal path, not a research task. Do not run newsroom discovery or any section search while resolving this.
- If `name` and `domain` clearly point to different companies: **stop immediately.** Do not proceed to newsroom discovery, the newsroom pass, or any per-section search. Never guess which company was actually meant and never research either company under a guessed identity. Emit schema-valid output:
  - `facts: []`
  - `newsroom_url: null`
  - `tldr`: states the mismatch plainly, e.g. `"STOP: <name> and <domain> do not appear to be the same company — <domain> belongs to <what it actually is>."`
- If they match (including reasonable cases — a holding-company name vs. a product-brand domain that's genuinely the same business, a regional TLD, etc.), proceed to step 3.

## 3. Newsroom discovery (only when `newsroom_url` is null)

- Search for the company's press/newsroom page: `"<domain> press"`, `"<domain> newsroom"`, `"<company> news"`, or check `<domain>/news`, `<domain>/press`, `<domain>/newsroom` directly.
- Put whatever you find in the output `newsroom_url` field, so the runner can save it back. If genuinely nothing exists, set `newsroom_url: null` — do not guess a URL.
- If `newsroom_url` was given as input, skip discovery and echo it back unchanged in the output.

## 4. Newsroom pass

- Read the newsroom's headlines and articles (roughly the last 12 months; recent-first).
- Sort each item that's usable into one of the 8 sections as a candidate fact: `leadership`, `news`, `money`, `growth_signals`, `regulatory`, `risk_flags`, `segmentation`, `market_sizing`. Items that don't fit any section (generic marketing copy, unrelated content) are dropped, not forced in.
- These are candidates — they still need sourcing per step 7 before they're kept.

## 5. Per-section external pass

For each of the 8 sections, open its reference file and run its search tactics for third-party coverage (press, trade publications, regulatory databases, job boards — whatever that section calls for):

- `references/leadership.md`
- `references/news.md`
- `references/money.md`
- `references/growth_signals.md`
- `references/regulatory.md`
- `references/risk_flags.md`
- `references/segmentation.md`
- `references/market_sizing.md`

If the target is privately held (most targets are — see `BUILD.md`), also read `references/private-company-playbook.md` for substitute sources (funding press, job boards, LinkedIn, conference programs, case studies, local business journals) in place of public filings.

## 6. Group + dedup

- If the newsroom pass and the external pass surface the same underlying story (e.g. a funding round covered by both the company's own press release and TechCrunch), merge them into **one fact** with multiple sources, not two facts.
- Give that fact a `group_key`: a short slug, e.g. `<company-slug>-<short-topic>` (`cohere-health-series-c`, `medtronic-fda-clearance-q3`).
- Distinct stories get distinct `group_key`s, or `null` if there's nothing else to group it with. Never reuse a `group_key` across unrelated stories just to fill the field.
- If `known_urls` was given: a fact whose only sources are already in that list isn't new — drop it, and don't burn a search re-fetching a URL you already have. This is a budget hint, not the authoritative check (the runner de-dupes independently) — still report a story if you find it under a genuinely new URL.

## 7. Sourcing rules — non-negotiable

These apply to every fact in every section, no exceptions:

- Every fact carries 2–3 links. Minimum 1, enforced by the schema.
- Every link must point at the specific article/page that supports the fact — never a bare homepage or section-index URL (e.g. `https://news.medtronic.com` on its own). If the specific URL can't be found, don't use the homepage as a stand-in — search for the actual article or drop that source.
- No link → the item is not included. Ever.
- "Nothing found" is a valid result for any section — omit facts for that section entirely. Never pad with filler to look complete.
- Every fact carries a `fact_date` (YYYY-MM-DD). Use the primary source's publication date; if only a month or year is known, use its first day and add "(date approximate)" to the fact text. Never invent day-level precision silently.
- Rumors and unconfirmed reports are labeled "rumor" in the fact text itself, and still carry a source link.
- Private-company financials (revenue, valuation, headcount, growth rate) are labeled as estimates with the source named in the text — never stated as bare fact.
- Zero invented numbers. If you can't cite it, don't state it.

## 8. Emit JSON only

Output via the schema-enforced structured output, matching `references/output-schema.json` exactly. No prose commentary outside the JSON — no preamble, no summary, no "here's what I found."

Read `references/tldr-contract.md` before writing the `tldr` field and follow it exactly (sentence 1 = what the company is/does; sentence 2 = trajectory signal from the headlines; sentence 3 only if there's a qualifying acquisition/partnership in the last 3 months).

## Constraints

This skill is research-only: web search and web fetch, nothing else. It never writes files, never runs shell commands, never uses any tool outside search/fetch and the structured-output call. All persistence (saving facts, sources, newsroom_url, tldr to the database) is the runner's job, not this skill's.
