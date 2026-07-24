# Processes — research prompt

Section slug: `processes`.

## Recency rule

≤3 years — pricing models drift quickly.

## Coverage checklist

The **2-3 alternative end-to-end ways** a buyer gets this job done. In most healthcare
sub-markets these are some version of: do it in-house · buy software and do it yourself ·
outsource it to a service. Use whatever the market's real alternatives are, named the way
the market names them.

For each process:

- [ ] Its **name** as practitioners say it
- [ ] Its **pricing model and cost structure** — how money changes hands (% of
      collections, per-claim/per-transaction, PMPM, per-seat SaaS, FTE cost)
- [ ] Its **motivations** — why a buyer chooses this route
- [ ] Its **pain points** — what goes wrong with this route

Also capture, once for the market:

- [ ] What makes the process differ between organizations (size, category, payer mix,
      system in place)
- [ ] The **core activity** the whole market is built around, in one phrase

## Search tactics

- **Pricing pages and RFP/RFI documents** — public-sector and health-system RFPs are
  posted publicly and state pricing structures precisely. Search the market term plus
  `RFP` or `request for proposal`.
- **Association cost benchmarks** — HFMA cost-to-collect, MGMA cost surveys, AHIMA
  staffing benchmarks — give the in-house cost side that vendors never publish.
- **Vendor pricing disclosures and analyst pricing commentary** for the software and
  outsourced routes. Label vendor-sourced.
- **Contract award notices** (state and federal procurement portals) state real awarded
  values and pricing bases.
- **Buyer's-guide and comparison content** from trade press and KLAS-style summaries
  describes the alternatives and their trade-offs.
- For pains and motivations, reuse the `challenges` and `personas` sources — the same
  survey often supplies all three sections.

## Query pattern

`"<market>" pricing model vendors`
`"<market>" RFP pricing`
`"<market>" outsourcing vs in-house cost`
`"<market>" cost per claim OR per transaction`
`cost to collect benchmark <association>`
`"<market>" buyers guide`

## Stats shapes

- `process_item` → `{type:"process_item", process, kind:"cost"|"motivation"|"pain", value}`
  — `process` is the process name, repeated identically across all of its items.
- `pricing` → `{type:"pricing", model, basis, typical_range}` — use this for a cost item
  where a source states an actual rate or range. `typical_range` is copied verbatim from
  the source, never assembled from several sources.

## Feeds

The process-comparison table: one column per process, rows for pricing model, motivations,
and pain points.

## Notes

- **Cost items are the 🔴 stats of this section** — a pricing model with no number is
  weak. Chase a stated rate, range, or benchmark for at least one process.
- Never blend rates from different sources into a "typical" range. If two sources give
  different ranges, that's two facts with a shared `group_key`.
- Keep `value` short — these render as bullets in a table cell.
- If the market really has only two alternatives, emit two. Do not split one route into
  two to fill a column.
