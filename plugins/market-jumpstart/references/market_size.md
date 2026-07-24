# Market size — research prompt

Section slug: `market_size`. **The highest-value section in the assessment** — the reader
called the equivalent slide "super important" — and the one where the
cite-don't-calculate rule is hardest to hold. Re-read `sourcing-honesty.md` §1 before
starting.

## Recency rule

Prefer figures whose `stats.year` is within 3 years. Older figures are allowed when
nothing fresher exists, but the fact text **must** start with `(dated) `.

## Coverage checklist

- [ ] TAM in dollars for the market, with geography, base year, and publisher
- [ ] **Every disagreeing estimate you find** — all kept, same `group_key`, none dropped
- [ ] CAGR with its explicit forecast window (`8.4% CAGR 2024–2030 per …`)
- [ ] Forecast end-point size, when a source publishes one (that's a second `tam` fact
      with `is_forecast: true`)
- [ ] Any additional **year → value points** a source publishes, each as its own `tam`
      fact — these are what a size-over-time chart can honestly be built from
- [ ] Per-category size, if any source sizes the scout's three `categories` separately
- [ ] The unit every figure is stated in (`$B`, `$M`) — do not convert between them

## Search tactics

- **Research-firm public pages** are the primary source: Grand View Research,
  MarketsandMarkets, Fortune Business Insights, Precedence Research, Mordor Intelligence,
  Verified Market Research, Global Market Insights. Their free page copy states size, base
  year, forecast year, and CAGR. Cite the specific report page.
- Collect **at least three** firms before settling. Disagreement is expected and is
  itself a finding.
- **Press coverage of a report** often quotes the figure with the definition attached and
  is sometimes clearer than the firm's own page. Both are citable.
- **Trade associations and government** occasionally publish spend figures that are
  better than any vendor research (CMS National Health Expenditure data, MedPAC, AHA
  annual survey, CAQH Index for transaction volumes). Prefer these when they exist.
- If **only the parent market** is sized: record the parent-market figure as a
  `definition`-adjacent context fact clearly labeled as the *parent* market, and write
  the coverage note saying the sub-market is not broken out. **Do not apply a percentage
  to it.**

## Query pattern

`"<market>" market size <year>`
`"<market>" market size CAGR forecast`
`"<market>" market worth billion <year>`
`"<market>" market report <firm name>`
`"<geography>" "<market>" spending <association>`

## Stats shapes

- `tam` → `{type:"tam", value, unit, year, geography, segment, basis, is_forecast}`
  — `segment` is one of the scout's three `categories`, or null for the whole market.
- `cagr` → `{type:"cagr", rate_pct, window_start, window_end, geography, segment, is_forecast}`

Set `value` exactly as the source states it in the unit the source uses. If one source
says `$4.6 billion` and another `$4,600 million`, keep each in its own unit — do not
normalize.

## Feeds

The market-size figure and range, the growth rate and its window, the size-over-time
chart, and the CAGR callouts.

**Chart honesty rule:** the size-over-time chart is built **only from cited year→value
points**. Never interpolate a missing year and never back-cast a series from a CAGR. A
series with fewer than two cited points is omitted from the chart and named in the
coverage note. It is correct and expected for a narrow sub-market to yield one series of
two or three points rather than three full series.

## Notes

- A figure with no stated base year is close to useless — chase the year, or drop the
  figure.
- Global and US figures are different facts. Never present one as the other.
- Watch for a firm restating another firm's number; if both trace to one study, that is
  one estimate with two links, not two estimates.
