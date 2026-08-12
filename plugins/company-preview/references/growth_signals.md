# Growth signals — research prompt

Section slug: `growth_signals`.

This section absorbed the retired `news` section (2026-08-12). It is not "company
news" — it is **evidence the company is getting bigger or stronger under its own
steam**. If an item doesn't answer "is this company gaining ground?", it belongs in
another section or nowhere.

## Coverage checklist

- [ ] Job postings (company careers page, LinkedIn, Glassdoor, other job boards)
- [ ] Headcount trend over the last 6–12 months
- [ ] Contract awards and customer wins (GPO contracts, health-system deals, case studies)
- [ ] Product launches, breakthroughs, clinical/tech milestones
- [ ] Market or geographic expansion
- [ ] Regulatory and reimbursement **wins** — FDA clearances/approvals, CMS or payer
      coverage decisions that go the company's way
- [ ] Conference presence (exhibiting or speaking — HIMSS, JPM, specialty meetings)

**Boundaries** — these look like growth signals but aren't:

- A second named organization is the point of the story → `acquisitions_partnerships`,
  **even when it reads as a customer win or go-live.** "UNC Health selects <company>"
  is a partnership, not a growth signal. A contract win belongs here only when no
  partner organization is named as a counterparty.
- A funding round → `financials`, not here, despite naming investors.
- A recall, warning letter, coverage **denial**, or investigation → `risk_flags`.
  Regulatory items split by which way they cut, not by being regulatory.
- A hiring freeze → `risk_flags`, never here.

## Search tactics

**Newsroom pass first** (see SKILL.md): read the discovered press page and sort each
headline before doing any external search.

**Job postings / headcount**:
- Company careers page directly — open-role count and role mix (is hiring concentrated in sales, clinical, engineering?) is itself a signal even without a link to every posting.
- LinkedIn Jobs — search the company name, note posting volume and roles.
- Glassdoor and Indeed — cross-check posting volume and read the "company overview" employee-count figure.
- LinkedIn company page employee count for headcount trend — cite LinkedIn, label as approximate ("approximately N employees (estimated based on LinkedIn company page)").
- A 6–12 month trend needs two points — if only a current snapshot is available, say so and give the snapshot as a dated fact rather than inventing a trend.

**Contract awards / customer wins**:
- GPO (group purchasing organization) contract announcements — press releases naming Vizient, Premier, HealthTrust, or similar GPOs alongside the company.
- Health-system deals — search the health system's own newsroom too, since these are often announced by the customer. Remember the boundary above: if the health system is named as a counterparty, the fact belongs in `acquisitions_partnerships`.
- Case studies on the company's own customer-story pages — usable as a source, but label as company-published (not third-party) in the fact text.
- Trade press coverage of the deal — stronger than a company-only source.

**Launches, milestones, expansion**:
- Healthcare/medtech trade press for third-party coverage: MedCity News, Fierce Healthcare, Fierce Biotech, MedTech Dive, STAT News, Healthcare Dive, Becker's Hospital Review/Payer Issues.
- Expansion language: "opens new facility", "expands into", "launches in <region/state/country>".

**Regulatory / reimbursement wins** (from the retired regulatory section):
- FDA primary sources: 510(k) database, PMA database (searchable by company). Trade press (MedTech Dive, Fierce Biotech, RAPS Regulatory Focus) picks these up fast and cites well.
- CMS/payer: CMS.gov coverage determinations and rule announcements; named payers' policy-update pages.
- Date regulatory items precisely — FDA/CMS records carry exact dates.

**Conference presence** — check by name, not just generic search:
- **HIMSS** (Healthcare Information and Management Systems Society annual conference) — exhibitor list, speaker list, session abstracts at himss.org for the current/most recent year.
- **JPM Healthcare Conference** (J.P. Morgan Healthcare Conference, January, San Francisco) — presenting-company list on jpmorgan.com's healthcare conference page, or third-party recap coverage (Fierce, Endpoints News) naming presenters.
- Specialty meetings relevant to the company's product area — e.g. RSNA (radiology), HLTH, ViVE, AHIP (payers), device-specific society meetings (AAOS for ortho, ACC for cardiology). Match the specialty to what the company actually makes/sells.
- A conference mention counts even without a product launch attached — "exhibited at HIMSS 2026" is a valid, dated, linkable fact. Score it 1–3 per the importance rubric; it will rarely outrank a launch or a contract win, and that's correct.

## Query pattern

`"<company> hiring OR jobs <year>"`
`"<company> Glassdoor jobs"` / `"<company> jobs LinkedIn <year>"` — run this one even if the other queries already turned up hiring news; it's the only source for open-role count and headcount, and it's cheap (same page also feeds the risk_flags employee-sentiment check).
`"<company> layoffs OR hiring freeze last 3 months"` (cross-check against risk_flags — a hiring freeze is a risk flag, not a growth signal)
`"<company> GPO contract <year>"`
`"<company> product launch <year>"`
`"<company> expands OR opens <year>"`
`"<company> FDA clearance OR approval <year>"`
`"<company> CMS reimbursement <year>"`
`"<company> HIMSS <year>"` / `"<company> JPM Healthcare Conference <year>"`
`"<company> case study <year>"`

## Notes

- No link → not included.
- "Nothing found" is valid for growth signals on a small/quiet private company — do not backfill with a guess.
- This is a running-list section — carry more sources per item than the 2–3 baseline where coverage exists.
- Group newsroom + third-party coverage of the same event under one fact/`group_key` — don't emit duplicates. Derive the key from the event itself per the schema's rule, never from the headline you happened to read.
- See `private-company-playbook.md` for the fuller private-company sourcing list (same job-board/LinkedIn/Glassdoor sources, more detail on labeling estimates).
