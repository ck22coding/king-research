# Market sizing — research prompt

Section slug: `market_sizing`.

## Coverage checklist (data-checklist.md, verbatim)

- [ ] if possible, maybe we can find SAM and base it off of industry TAM

(DESIGN.md's fuller framing of the same item: "Market sizing (best-effort) — SAM estimate derived from industry TAM, only when a credible third-party source exists. Clearly labeled with the source and method.")

## Search tactics

- This section is best-effort by design — only emit a fact when a credible third-party TAM figure exists. Do not estimate a TAM from scratch.
- Find a credible third-party TAM for the company's specific market segment (not the whole healthcare/medtech industry) — market-research firms (Grand View Research, Fortune Business Insights, MarketsandMarkets, Frost & Sullivan, Evaluate/EvaluateMedTech), industry association reports (AdvaMed for medtech), or a public competitor's 10-K/investor deck that cites a TAM figure with its own source.
- **SAM-from-TAM method**: take the third-party TAM and narrow it to the company's actual addressable slice using an explicit, stated method — e.g. "TAM for X is $Y billion (source); the company serves only the <sub-segment/geography> portion, roughly Z% per <source or stated rationale>, giving an estimated SAM of ~$W."
- Every market-sizing fact must state both the **source** (who published the TAM number) and the **method** (how TAM was narrowed to SAM) in the fact text itself — not just a link. A number without a stated method is not usable here.
- If no credible third-party TAM exists for the specific niche, "nothing found" is the correct output — do not back into a number from the company's own revenue or a generic "healthcare IT market" figure that doesn't match what the company actually sells.

## Query pattern

`"<company market segment> TAM OR market size <year>"`
`"<company market segment> industry report <year>"`
`"<company> total addressable market"`

## Notes

- No link → not included.
- Never invent a TAM or SAM figure. Zero-fact output for this section is common and acceptable — most private, narrow-niche companies won't have a matching third-party market report.
- `fact_date` still applies here — a market report always has a publication date even when the estimate itself is undated. Use the report's publish year as `YYYY-01-01` if no more specific date is given. Don't leave `fact_date` null just because the market figure is an estimate.
