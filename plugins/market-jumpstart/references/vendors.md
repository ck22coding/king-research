# Vendors & ecosystem — research prompt

Section slug: `vendors`.

## Recency rule

Share figures ≤2 years (share moves fast; `(dated) ` prefix beyond 3). Player names must
be **current** — verify a named vendor still exists and still sells here before listing
it. Acquired vendors move to `deals`.

## Coverage checklist

- [ ] **Leaders** — the vendors a source actually names as leading, with the evidence for
      the ranking (share figure, analyst grid, association survey)
- [ ] **Challengers** — established but not leading
- [ ] **Recent entrants** — newly funded or newly launched
- [ ] **Published market shares** per player, where any source publishes them
- [ ] **Concentration**, when stated ("top 5 vendors hold 60% per …")
- [ ] The **4-tier ecosystem**: regulators & broader ecosystem · thought-leader partners
      (associations, academic centers, standards bodies) · end users · commercial
      partners / vendors
- [ ] **Software categories** sold into this market
- [ ] **Services / solution categories** sold into this market
- [ ] **Delivery and business-model trends** (cloud vs on-prem, platform vs point
      solution, services vs software)

## Search tactics

- **KLAS, Black Book, and Peer60 public summaries** name leaders in healthcare IT
  categories and are the closest free thing to an analyst grid.
- **Research-firm "key players" lists** on the free report page — usually a plain list
  with no shares, still citable for who competes.
- **Association vendor directories and conference exhibitor lists** (HFMA, HIMSS, AHIMA)
  are excellent for a current, comprehensive player list including small entrants.
- **Trade-press "who's who" and funding round-ups** for entrants.
- **Regulator participant and certification lists** (e.g. ONC certified health IT) for
  the regulated tiers.
- Share percentages are genuinely scarce free. Check: research-firm page copy, a
  vendor's own investor deck (label as vendor-sourced), an association survey of vendor
  usage, and a public company's 10-K market-position statement.

## Query pattern

`"<market>" vendors leaders KLAS`
`"<market>" market share vendors <year>`
`top "<market>" companies <year>`
`"<market>" market "key players"`
`"<market>" exhibitors OR directory <association>`
`largest "<market>" vendors "market share"`

## Stats shapes

- `player` → `{type:"player", name, domain, tier, category, why}`
  — `tier` is `leader` / `challenger` / `entrant` for the competitive view, or
  `regulator` / `thought_leader` / `end_user` / `commercial` for the ecosystem view.
  `why` is one clause on why they matter. **Fill `domain` whenever you see it** — it is
  what lets the tool fetch a logo and enqueue the company for its own research brief.
- `share` → `{type:"share", player, share_pct, year, basis}` — `basis` names what the
  share is *of* (revenue, installed base, claims volume).
- `concentration` → `{type:"concentration", top_n, share_pct, year}`

## Feeds

The competitive-landscape grouping, the market-share chart, the four ecosystem tiers with
their logos, and the software/services category lists.

**Company-queue feed:** every `player` fact is a candidate for the individual company
research queue — one market assessment doubles as company-pipeline sourcing. This is why
`name` + `domain` + `why` matter more than a nicely-written sentence.

## Notes

- **Never invent a share split to fill the chart.** If no source publishes shares, emit
  the named players with no `share` facts and write the coverage note. A chart with
  invented slices is the single worst failure mode of this section.
- Do not add a residual "Other" percentage yourself — if the source doesn't state it,
  the caller renders what exists.
- A vendor's own claim to be "the leader" is a `player` fact labeled vendor-sourced, not
  a `share` fact.
- Watch for vendors that were acquired: name the current owner, and let `deals` carry the
  transaction.
