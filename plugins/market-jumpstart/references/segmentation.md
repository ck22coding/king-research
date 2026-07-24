# Segmentation — research prompt

Section slug: `segmentation`.

## Recency rule

≤5 years; prefix `(dated) ` when `stats.year` is more than 3 years old.

## Coverage checklist

**The three categories** (the scout's `categories`, used verbatim — never rename them,
never add a fourth). For each:

- [ ] Sub-types within it
- [ ] Named, well-known **examples** — real organizations or products, not archetypes
- [ ] Who typically owns or runs it
- [ ] Whether participation is mandatory, optional, or conditional (and under what rule)
- [ ] Benefits of participating in it

**Published splits**, each as a `segment_split` fact:

- [ ] By product / service type
- [ ] By end user (hospitals, physician groups, payers, …)
- [ ] By delivery model (software / outsourced service / in-house)
- [ ] By geography, where the assessment's scope makes it relevant

**Buyer segments** — the short list of who buys in this market (providers, payers,
employers, …), for the market-composition breakdown.

## Search tactics

- **Research firms segment markets in their free page copy** — "by component", "by
  deployment", "by end user" with percentage splits. This is the most reliable free
  source of published splits. Cite the specific report page.
- **Trade associations** publish end-user mixes and adoption breakdowns
  (HFMA, MGMA, AHA annual survey, KLAS public summaries).
- **Regulatory registries and program lists** are excellent for the "who owns / is it
  mandatory" columns — CMS program pages list participating entity types and whether
  participation is required.
- For named examples, prefer an association directory or a regulator's participant list
  over a vendor's customer-logo wall.

## Query pattern

`"<market>" market segmentation by end user`
`"<market>" market "by component" OR "by deployment"`
`"<market>" market share by "delivery model"`
`types of "<market>" <association>`
`"<category name>" examples healthcare`

## Stats shapes

- `segment_split` → `{type:"segment_split", dimension, year, segments:[{label, share_pct}]}`
  — `dimension` is the split's name ("By end user"). Shares are as published; if they
  don't sum to 100 in the source, leave them as published and say so in the text. **Never
  add a residual "Other" yourself.**

Category-descriptive facts (sub-types, examples, owners, benefits) usually carry
`stats: null`; keep the category name at the front of the fact text so the caller can
route it.

## Feeds

The three-category comparison table, the buyer-segment list, and the segment series in
the size chart.

## Notes

- The three categories must be the **same three strings** everywhere. If your research
  strongly suggests the scout picked badly, say so in `notes` — do not unilaterally
  rename them; a rename mid-fan-out desynchronizes every other section.
- A split published for the parent market is a parent-market split. Label it as such or
  drop it — it is not this sub-market's split.
- "Mandatory" claims need the rule that makes them mandatory. Cite the rule, and let
  `regulatory` carry the rule itself.
