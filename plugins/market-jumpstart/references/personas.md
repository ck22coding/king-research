# Personas — research prompt

Section slug: `personas`.

## Recency rule

≤3 years.

## Coverage checklist

Two personas inside the scout's `customer_org_type`:

**Purchaser** — who decides and pays.

- [ ] ~6 real **job titles** that hold budget or sign off in this market
- [ ] ~4 **pain points** the purchaser feels
- [ ] ~3 **wants** — what a purchaser is trying to achieve

**User** — who uses the product or service day to day.

- [ ] ~5 real **job titles**
- [ ] ~6 **pain points**
- [ ] ~3 **wants**

**Shared** — where the two overlap.

- [ ] ~2 pain points and ~3 wants both personas hold

## Search tactics

- **Job postings** are the best free evidence for real titles: search the named vendors'
  and provider organizations' careers pages and job boards for who buys and who uses.
  Titles taken from live postings are verifiable and current.
- **Association job-title taxonomies and salary surveys** (HFMA, MGMA, AHIMA, HIMSS)
  publish role lists for exactly these functions.
- **Vendor case studies and webinars** name the buyer's and user's titles in the
  attribution line — citable, and label the vendor as the source.
- **Conference agendas** list speaker titles by track, which maps closely to who owns the
  problem.
- For pains and wants: association survey write-ups, trade-press practitioner interviews,
  published panel recaps, and the "challenges" material — a pain that shows up in a
  survey is far better evidence than a vendor's empathy-map graphic.
- **Analyst and press interviews** with named individuals give quotable, attributable
  pains.

## Query pattern

`"<market>" director job description`
`"<market>" manager responsibilities <association>`
`who buys "<market>" software`
`"<market>" buyer persona OR decision maker`
`"<market>" staff challenges survey`
`"<market>" interview "we struggle with"`

## Stats shapes

- `persona_item` → `{type:"persona_item", persona:"purchaser"|"user"|"shared",
  kind:"title"|"pain"|"want", value}`
  — `value` is the short phrase that will be rendered (a title, a pain, a want). One fact
  per item, so each carries its own source.

Keep `value` short — these land in small boxes. The full context goes in `text`.

## Feeds

The two persona columns (titles / pain points / wants) and the shared band between them.

## Notes

- **If there is genuinely no overlap, say so** rather than inventing shared pains. Emit a
  single `shared` fact whose value is `No significant shared pain points identified —
  needs diverge by persona`, and note it. Overlap is expected in most markets; this is the
  honest fallback, not the default.
- Titles must be **real and current** — from a posting, a survey taxonomy, or a named
  individual. Do not compose plausible-sounding titles.
- A purchaser pain and a user pain are usually different in kind: purchasers feel cost,
  risk, and vendor-management pain; users feel workflow, tooling, and volume pain. If your
  two lists look the same, you have one persona and need to dig further.
- Attribute quoted pains to the person or survey that stated them.
