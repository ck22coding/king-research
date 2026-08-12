# Risk flags — research prompt

Section slug: `risk_flags`.

## Coverage checklist

- [ ] Layoffs or hiring freezes
- [ ] Restructuring
- [ ] Lawsuits, investigations, or regulatory trouble
- [ ] Recalls, FDA warning letters, coverage denials
- [ ] Negative employee sentiment (Glassdoor reviews)

**Boundary:** regulatory items split by which way they cut, not by being regulatory.
A clearance, approval, or favorable coverage decision is a `growth_signals` fact; a
recall, warning letter, denial, or investigation is a risk flag. Emit each event in
exactly ONE section — the old "it's fine to emit it in both" rule is gone (2026-08-12),
because a duplicate under a second `group_key` survives the caller's de-dupe and prints
twice.

## Search tactics

- Layoffs/hiring freezes: trade press and layoff trackers (Fierce Biotech's/Fierce Healthcare's layoff coverage, MedCity News) plus the company's own WARN Act notice filings where the company is large enough and US-based (state labor department WARN notice databases).
- Restructuring: "reorganization", "restructuring", "cost-cutting", "consolidates", "closes facility" — trade press and local business journals.
- Lawsuits: court records via a general search (PACER is not searchable this way — rely on trade-press coverage of the suit).
- Regulatory trouble: FDA recalls/enforcement reports and the warning-letters database (both searchable by company); CMS/payer coverage denials and unfavorable policy updates. Trade press (MedTech Dive, Fierce Biotech, RAPS Regulatory Focus) picks these up fast and cites well. Date them precisely — FDA/CMS records carry exact dates.
- Negative employee sentiment: Glassdoor reviews/ratings page for the company — cite the Glassdoor page directly, note the rating and any recurring theme in recent reviews if visible without fabricating specifics.

## Query pattern

`"<company> layoffs OR hiring freeze <year>"`
`"<company> restructuring OR reorganization last 3 months"`
`"<company> lawsuit OR sued <year>"`
`"<company> FDA warning letter OR recall <year>"`
`"<company> Glassdoor reviews"`

## Notes

- No link → not included.
- "Nothing found" is valid and common — most companies most of the time have no risk flags; report that honestly rather than stretching a neutral story into a "risk."
- Keep risk flags factual and dated, not speculative — a rumor of layoffs is a rumor and must be labeled as such.
