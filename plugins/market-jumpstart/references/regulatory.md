# Regulatory — research prompt

Section slug: `regulatory`.

## Recency rule

**In force or pending now.** A historical rule qualifies only when it set the regime the
market operates under today — say that explicitly in the text. Everything else is out.
Pending and proposed rules with real timelines are in scope and are often the most
valuable facts in the whole assessment.

## Coverage checklist

- [ ] Federal rules currently shaping the market — what each one requires, and **from
      when**
- [ ] Pending rules, proposed rules, and comment periods with dates
- [ ] State-level activity where it's material (state legislation trackers)
- [ ] Enforcement and penalty regimes that change buyer urgency
- [ ] Reimbursement or payment-policy changes that change what the market is worth
- [ ] Certification, accreditation, or reporting requirements that create mandatory demand
- [ ] For each: **what it changes** for buyers and vendors — a rule with no consequence
      stated is not yet a useful fact

## Search tactics

- **CMS newsroom fact sheets** are the single best free source for US healthcare rules:
  they state the rule number, the requirement, and the compliance date in plain language.
  Cite the fact sheet, and the Federal Register entry when a precise date is needed.
- **Federal Register** for status (proposed / final) and effective dates.
- **HHS, OIG, ONC, FDA** for their respective domains.
- **Association policy trackers** — AMA, AHA, MGMA and specialty societies maintain
  state-law trackers and rule summaries that are more readable than the source and are
  citable.
- **Law-firm client alerts** are reliable, dated, and free, and explain consequence well.
  Cite the firm as publisher.
- **Trade press regulatory coverage** for what the industry thinks a rule means.

## Query pattern

`CMS "<market>" final rule`
`"<market>" regulation <year> requirements`
`"<market>" CMS fact sheet compliance date`
`"<market>" state law tracker <association>`
`Federal Register "<market>" proposed rule`
`"<market>" penalties enforcement`

## Stats shapes

- `regulation` → `{type:"regulation", rule, authority, status:"in_force"|"pending"|
  "proposed", effective_date, changes}`
  — `rule` is the citable identifier (e.g. `CMS-0057-F`), `authority` the issuing body,
  `changes` one clause on what it changes. `effective_date` is `YYYY-MM-DD` when a source
  states it; null when genuinely unannounced — never guess a compliance date.

## Feeds

The regulatory drivers inside the growth narrative, the regulatory challenges, and the
opportunity themes a rule creates.

## Notes

- **Rule identifiers matter.** `CMS-0057-F` is checkable; "a recent CMS rule" is not.
  Always carry the identifier when one exists.
- Distinguish **finalized** from **proposed** in the text every time. A proposed rule
  presented as settled is the most damaging error this section can make.
- A compliance deadline in the future is a market driver — say what it drives.
- State activity: summarize the pattern and cite a tracker rather than enumerating fifty
  states.
- If nothing regulatory shapes this market, say so plainly in the coverage note. Some
  markets are genuinely unregulated, and pretending otherwise is worse than an empty
  section.
