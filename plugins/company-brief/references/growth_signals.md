# Growth signals — research prompt

Section slug: `growth_signals`.

## Coverage checklist (data-checklist.md, verbatim)

- [ ] Job postings (company careers page, LinkedIn, Glassdoor, other job boards)
- [ ] Headcount trend over the last 6–12 months
- [ ] Contract awards and customer wins (GPO contracts, health-system partnerships, case studies)

## Search tactics

**Job postings / headcount**:
- Company careers page directly — open-role count and role mix (is hiring concentrated in sales, clinical, engineering?) is itself a signal even without a link to every posting.
- LinkedIn Jobs — search the company name, note posting volume and roles.
- Glassdoor and Indeed — cross-check posting volume and read the "company overview" employee-count figure.
- LinkedIn company page employee count for headcount trend — cite LinkedIn, label as approximate ("approximately N employees (estimated based on LinkedIn company page)").
- A 6–12 month trend needs two points — if only a current snapshot is available, say so and give the snapshot as a dated fact rather than inventing a trend.

**Contract awards / customer wins**:
- GPO (group purchasing organization) contract announcements — press releases naming Vizient, Premier, HealthTrust, or similar GPOs alongside the company.
- Health-system partnership announcements — search the health system's own newsroom too (e.g. "Cleveland Clinic partners with <company>") since these are often announced by the customer, not the vendor.
- Case studies on the company's own website's customer-story pages — usable as a source, but label as company-published (not third-party) in the fact text.
- Trade press coverage of the deal (MedCity News, Healthcare Dive, Fierce Healthcare) if it exists — stronger than a company-only source.

## Query pattern

`"<company> hiring OR jobs <year>"`
`"<company> Glassdoor jobs"` / `"<company> jobs LinkedIn <year>"` — run this one even if the other queries already turned up hiring news; it's the only source for open-role count and headcount, and it's cheap (same page also feeds the risk_flags employee-sentiment check).
`"<company> layoffs OR hiring freeze last 3 months"` (cross-check against risk_flags — a hiring freeze is a risk flag, not a growth signal)
`"<company> GPO contract <year>"`
`"<company> health system partnership last 3 months"`
`"<company> case study <year>"`

## Notes

- No link → not included.
- "Nothing found" is valid for growth signals on a small/quiet private company — do not backfill with a guess.
- See `private-company-playbook.md` for the fuller private-company sourcing list (same job-board/LinkedIn/Glassdoor sources, more detail on labeling estimates).
