# Financials — research prompt

Section slug: `financials` (renamed from `money`, 2026-07-17 PDF pivot §B).

## Freshness window

- **Public company**: the most recent quarterly report — near-term quarterly beats an older annual (§B). Include guidance changes and stock repurchase / buyback programs here.
- **Private company**: the most recent funding round — amount raised + participating investors, plus cumulative total raised if a source states it. (No PitchBook access — pull from press releases / news.)

## Coverage checklist

- [ ] Financial performance (public: latest quarter's earnings; private: labeled estimates only — never invented numbers)
- [ ] Funding rounds and investor announcements (private)
- [ ] Stock repurchase / buyback programs (public)
- [ ] Ownership structure (PE-backed / VC-backed / founder-owned)

**Boundary:** M&A activity and divestitures now belong in `acquisitions_partnerships`, not here.

## Search tactics

**Public companies**: earnings releases, 10-K/10-Q filings (SEC EDGAR), investor-relations press releases, earnings-call transcripts/recaps (Seeking Alpha, Motley Fool, company IR site). Cite the actual filing or earnings release, not a secondary aggregator when the primary is available.

**Private companies** (most targets — see `private-company-playbook.md` for the full private-company approach):
- Funding rounds: company press release + trade coverage — TechCrunch, MedCity News, Fierce Healthcare, Fierce Biotech, STAT News funding roundups, Crunchbase (as a pointer, not the sole source).
- Round size / lead investor / valuation: only from a named press source, never inferred from silence.
- SEC Form D filings (private placement notices) when accessible, for round-size confirmation.
- **PE / VC / founder-owned**: infer ownership structure from funding-round press (who's the lead investor, is it a PE buyout vs. VC growth round) and cite the announcement that names the investor. If no funding press exists, check the company's own "About/Investors" page for an ownership statement.

**Labeling rule**: every private-company financial or valuation figure must read "~$X (estimated based on <source>)" — never stated as bare fact. If sources disagree, cite both and give the range instead of picking one.

## Query pattern

`"<company> funding round <year>"`
`"<company> raises OR closes <year>"`
`"<company> earnings <year>"` (public only)
`"<company> investor <year>"`

## Notes

- No link → not included.
- "Nothing found" is valid for financials on a small, quiet private company — do not backfill with a guess.
- Unconfirmed funding talk or M&A speculation is a rumor — label it "rumor" in the text, still carry a source link.
