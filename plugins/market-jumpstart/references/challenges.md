# Challenges — research prompt

Section slug: `challenges`.

## Recency rule

≤3 years. Structural challenges older than that are fine if a recent source still names
them as current — cite the recent source.

## Coverage checklist

- [ ] The **4 dominant challenge themes** in this market — the things that make the work
      hard, expensive, or slow for the organizations in it
- [ ] Up to **5 supporting details** per theme, each with a source: a figure, a survey
      result, a named constraint, a quoted practitioner
- [ ] The overall difficulty/cost picture in one line — what all four themes add up to
- [ ] The **restraints on the market's growth**, which are related but distinct: what
      could slow adoption or spending (budget pressure, consolidation of buyers,
      skepticism, competing priorities)

Themes should be *about the market's work*, not about vendors' sales problems, unless
the market's customers are vendors.

## Search tactics

- **Association surveys and benchmark reports** are the richest free source of
  quantified challenges — HFMA, MGMA, AHIMA, AHA, KFF, Peterson-KFF, Kaufman Hall. They
  routinely publish "top challenges facing X" with percentages.
- **Government and oversight reports** — GAO, HHS OIG, MedPAC — describe structural
  problems precisely and are strongly citable.
- **Trade-press "state of the market" features** and conference session titles surface
  what practitioners actually complain about.
- **Research-firm "restraints" paragraphs**: nearly every free market-report page has a
  "market restraints" section. It is short but citable and maps directly to growth
  restraints.
- **Practitioner communities** (association forums, published panel recaps) for the
  texture — always paired with a citable source, never on their own.

## Query pattern

`"<market>" challenges <association> survey`
`top challenges "<market>" <year>`
`"<market>" market restraints`
`"<market>" barriers to adoption`
`GAO OR OIG report "<market>"`
`why "<market>" is difficult`

## Stats shapes

Usually `stats: null`. Where a challenge is quantified by a survey, use:

- `adoption` → `{type:"adoption", metric, value_pct, population, year}` — works for any
  "X% of <population> report <metric>" statistic, which is the common shape here.

## Feeds

The four challenge cards with their supporting bullets, the overall-difficulty summary,
and the growth-restraints narrative.

## Notes

- Keep the theme **headers short** — a few words. The detail goes in the supporting facts.
- Put the theme name at the front of each supporting fact's text so the caller can group
  them without guessing.
- Four themes is the target because the deliverable has four slots. If the market
  genuinely has three, emit three and say so in `notes` — do not manufacture a fourth.
- A vendor's marketing framing of a "challenge" it happens to solve is weak evidence.
  Prefer a survey, a regulator, or a neutral publication; label vendor-sourced ones.
