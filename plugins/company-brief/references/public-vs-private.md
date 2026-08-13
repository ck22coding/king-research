# Public versus private companies

Most targets are private. The **section list and order never change** — only the
elements below do. Decide `company_type` in the scout step and carry it through.

A private subsidiary of a public parent is researched as the **operating
entity**, not the parent.

## Status line

Format: `<ownership> — <qualifier>  ·  <HQ>`, separator `·` with two spaces
either side.

| Case | Status line |
|---|---|
| Public | `Public — NASDAQ: WAY  ·  Lehi, UT / Louisville, KY` |
| Venture-backed private | `Private — Series C  ·  Boston, MA` |
| PE-owned private | `Private — PE-backed (Thoma Bravo)  ·  Nashville, TN` |
| Founder-owned / bootstrapped | `Private  ·  Austin, TX` |
| Listed under 1 full quarter | `Public — NYSE: ABC (IPO Jun 2026)  ·  Chicago, IL` |
| Acquired inside the window | `Acquired by Stryker (Mar 2026) — formerly NASDAQ: VCRA  ·  Boston, MA` |

Give a second location only when the company genuinely operates dual
headquarters, as Waystar does.

## Metric tiles

3–5 tiles, in this priority order. Take them from the top; skip any the sources
do not state. **Below 3 sourced tiles, omit the strip entirely** — a two-tile
strip looks broken.

**Public**

1. Most recent quarter revenue — `$319.7M` / `Q2'26 REVENUE`
2. Year-over-year growth — `+18%` / `Q2 YOY GROWTH`
3. Full-year revenue — `$1.10B` / `FY2025 REVENUE`
4. Headline business metric — `1,453` / `$100K+ ACV CLIENTS`
5. Retention or margin — `~111%` / `NET REV. RETENTION`

**Private**

1. Total raised — `$310M` / `TOTAL RAISED`
2. Last round — `$85M` / `SERIES C (MAR 2026)`
3. Valuation — `$1.2B` / `VALUATION` — **only when a source states it outright**
4. Headcount — `~450` / `EMPLOYEES (EST.)`
5. Open roles or named customers — `38` / `OPEN ROLES`

**Never compute a tile.** No deriving YoY from two revenue figures, no summing
rounds into a total the sources do not give, no inferring valuation from round
size. If no source states it, the tile does not exist.

## What FINANCIALS covers

| | Public | Private |
|---|---|---|
| Core | Most recent quarter and full-year revenue, YoY, margin | Most recent round: amount, stage, lead investor, date |
| Also | Guidance, buybacks, ownership changes, analyst-relevant metrics | Cumulative raised, prior rounds, valuation *if stated*, ownership structure |
| Revenue | Stated plainly from filings | Only when a source states it — always labelled as an estimate, source named |
| Window | Most recent quarter | Most recent round, however old. Note it when older than 18 months |

## Where the facts come from

| | Public | Private |
|---|---|---|
| Primary | IR page, SEC filings (8-K, 10-Q, 10-K), earnings call transcripts | Funding press releases, SEC Form D |
| Trade | Wires (PR Newswire, Business Wire), trade press | Trade press, local business journals (Bizjournals city editions) |
| People | Proxy statements, company leadership page | LinkedIn, company leadership page, conference speaker lists |
| Growth | Segment disclosures, contract announcements | Job boards, LinkedIn headcount, Glassdoor, customer case studies |

For private targets, read `private-company-playbook.md` in addition to the
per-section files. It carries the substitute sources and the exact
estimate-labelling format.

## What tends to fill GROWTH SIGNALS and RISK FLAGS

| | Public | Private |
|---|---|---|
| Growth | ACV or customer cohorts, contract wins, segment growth, capacity hiring | Headcount trend, job-posting counts by function, new logos, geographic expansion |
| Risk | Share-price reaction, analyst target cuts, shareholder suits, guidance risk, integration load | Runway and funding gaps, key-person dependency, customer concentration, competitive displacement, regulatory exposure |

## Labelling numbers

Public figures are stated plainly. **Every private-company financial or headcount
figure is labelled as an estimate with the source named**, in the format
`private-company-playbook.md` specifies:

> "~$40M revenue (estimated based on Sacra)"
> "approximately 450 employees (estimated based on LinkedIn company page)"

If two sources disagree, **cite both and give the range** — never pick one and
never average silently. The disagreement is itself the finding.

## Edge cases

| Case | What to do |
|---|---|
| IPO under one full quarter ago | No YoY tile; note the listing date in the status line; FINANCIALS covers the prospectus and the first partial quarter |
| Bootstrapped, no disclosed funding | Tile set will fall short of 3 → omit the strip. FINANCIALS may be `not_covered` |
| Went private inside the window | Status line shows the take-private and the former ticker; FINANCIALS covers the last public results plus the deal |
| Company itself acquired inside the window | Status line leads with the acquisition; the deal is also a bullet in `acquisitions_partnerships` |
| Public parent, private operating unit named | Research the operating unit; say in COMPANY SUMMARY which parent it sits under |
