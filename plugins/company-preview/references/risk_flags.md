# Risk flags — research prompt

Section slug: `risk_flags`.

## Coverage checklist (data-checklist.md, verbatim)

- [ ] Layoffs or hiring freezes
- [ ] Restructuring
- [ ] Lawsuits or regulatory trouble
- [ ] Negative employee sentiment (Glassdoor reviews)

## Search tactics

- Layoffs/hiring freezes: trade press and layoff trackers (Fierce Biotech's/Fierce Healthcare's layoff coverage, MedCity News) plus the company's own WARN Act notice filings where the company is large enough and US-based (state labor department WARN notice databases).
- Restructuring: "reorganization", "restructuring", "cost-cutting", "consolidates", "closes facility" — trade press and local business journals.
- Lawsuits / regulatory trouble: court records via a general search (PACER is not searchable this way — rely on trade-press coverage of the suit), FDA warning letters (cross-reference with `regulatory.md` — a warning letter is both a regulatory fact and a risk flag; it's fine to emit it in both sections since they serve different UI purposes).
- Negative employee sentiment: Glassdoor reviews/ratings page for the company — cite the Glassdoor page directly, note the rating and any recurring theme in recent reviews if visible without fabricating specifics.

## Query pattern

`"<company> layoffs OR hiring freeze <year>"`
`"<company> restructuring OR reorganization last 3 months"`
`"<company> lawsuit OR sued <year>"`
`"<company> Glassdoor reviews"`

## Notes

- No link → not included.
- "Nothing found" is valid and common — most companies most of the time have no risk flags; report that honestly rather than stretching a neutral story into a "risk."
- Keep risk flags factual and dated, not speculative — a rumor of layoffs is a rumor and must be labeled as such.
