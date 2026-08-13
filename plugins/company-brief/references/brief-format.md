# Company Brief — format and limits

Every rule here is measured from the approved brief, not invented. Where a
number appears, `scripts/build_brief.py` enforces it, so a brief that breaks one
of these fails the build rather than reaching the reader.

## Document anatomy

```
COMPANY BRIEF                                        kicker, caps, teal
Waystar                                              company name, large navy
Public — NASDAQ: WAY  ·  Lehi, UT / Louisville, KY   status line
Reflects activity through August 12, 2026            run date, italic grey

[ $319.7M ][ +18% ][ $1.10B ][ 1,453 ][ ~111% ]      metric strip: 3-5 tiles
[ Q2'26 REVENUE ][ Q2 YOY GROWTH ][ … ]              value over CAPS label

COMPANY SUMMARY               one paragraph, no bullets
FINANCIALS                    lead-in → bullets → closing
GROWTH SIGNALS
ACQUISITIONS & PARTNERSHIPS
NEWS & ANNOUNCEMENTS
LEADERSHIP & PEOPLE
RISK FLAGS
SOURCES                       publisher names, comma separated, no URLs
```

**Section order is fixed and is not the order the research runs in.** Financials
and Growth Signals lead because a reader scanning the first half wants the
trajectory; Leadership sits late. Never reorder to match what you found first.

## Section shape

Every fact section is three parts, in order:

1. **Lead-in** — one sentence, **12–30 words**, ending in a colon. It states the
   through-line the bullets evidence. Not a scene-setter.
2. **Bullets** — each opens with a **bold label, then a colon, then prose**.
3. **Closing** — one short paragraph, **0–60 words**, carrying the assessment.

**The closing is conditional.** If the lead-in is already evaluative, omit the
closing — Risk Flags in the approved brief has none, because its lead-in
("…reflecting a market debate over growth durability rather than a fundamental
miss:") already delivers the judgement. If the lead-in is descriptive, a closing
is required. Never write both as description.

### The bullet label

All 23 bullets in the approved brief open with a bold label. The label is
whichever anchor is most useful to a scanning reader:

| Label kind | Example | Typical sections |
|---|---|---|
| Date or period | `FY2025:` · `Q4 2025:` · `Mar 2026 (HIMSS26):` | financials, news |
| Named entity | `Iodine Software (closed Oct 1, 2025):` · `Google Cloud (expanded Mar 2026):` | acquisitions_partnerships |
| Role | `CFO:` · `CPO:` | leadership |
| Theme | `Beat streak:` · `Hiring is cooling:` · `Legal overhang:` | growth_signals, risk_flags |

Write the label **without** the colon — the renderer adds it. Keep labels to
one to four words unless the label is an entity name with a date in parentheses.

## Word budgets

Measured baseline: Summary 91 · Financials 162 · Growth 141 · Acquisitions 168 ·
News 163 · Leadership 122 · Risk 155. Body total 1,002.

| Element | Min | Max |
|---|---|---|
| Body total (excl. header and SOURCES) | 900 | 1,300 |
| COMPANY SUMMARY | 70 | 110 |
| Section total | 110 | 200 |
| Lead-in | 12 | 30 |
| Bullet (label + text together) | 8 | 65 |
| Closing | 0 | 60 |
| Metric tiles | 3 | 5 (or omit the strip) |

The document must fit **2 pages**. On overflow, drop the lowest-ranked bullets
first — never shrink the font, never delete a whole section to make room.

## Bullets per section

| Section | Min | Max |
|---|---|---|
| `financials` | 3 | 6 |
| `growth_signals` | 3 | 5 |
| `news` | 3 | 5 |
| `risk_flags` | 3 | 5 |
| `acquisitions_partnerships` | 2 | 5 |
| `leadership` | 2 | 4 |

Leadership and Acquisitions floor at 2 because "only two exec moves happened
this period" is a truthful result, not a research failure.

## Sourcing floors

| Rule | Value |
|---|---|
| Distinct articles **researched** per section | ≥ 4 (≥ 3 for `leadership`, `acquisitions_partnerships`) |
| Source links **cited** per bullet | ≥ 1, target 2 |
| Links for an estimate, rumour, or contested figure | 2, from independent publishers |
| Distinct publishers in SOURCES | ≥ 8 |

- Every link must resolve to **the specific article**. A bare homepage or a
  section index is never acceptable — find the article or drop the claim.
- **No link → the claim does not go in.** Never soften an unsourced claim into a
  hedge; delete it.
- Company-published sources (press releases, customer stories) are usable, but
  label them as company-published in the text, and never let one be the *only*
  support for a financial or growth claim.
- Paywalled sources are citable only when the visible headline or abstract
  supports the claim. Never infer what sits behind the wall.
- **Zero invented numbers.** If you cannot cite it, do not state it.

## Dates

| Section | Window |
|---|---|
| `growth_signals` | last 3 months |
| `leadership` | last 6 months |
| `news` | last 6 months |
| `risk_flags` | last 6 months |
| `acquisitions_partnerships` | last 12 months |
| `financials` | most recent quarter (public) / most recent round (private) |

- **Every fact carries a `fact_date` (YYYY-MM-DD)** in `brief.json`. It drives
  the window gate. A fact whose date cannot be established is **dropped** — it
  cannot prove its own freshness.
- **Printing the date in the bullet is required for events, not standing
  states.** "Delivery capacity: the company still lists 38 open roles" needs no
  date; "Apr 2026: launched AltitudeAI Recoupment Manager" is dated by its
  label. Forcing a date onto a standing fact produces worse prose.
- Month-only precision → use the first of that month and add "(date
  approximate)". Never invent day-level precision.
- **`financials` has no month cutoff.** A private company's most recent round may
  be years old; report it rather than omit the section, and say so when it is
  **older than 18 months** ("last disclosed round, March 2023").
- The header always reads `Reflects activity through <today>`.

## Thin and missing sections

Hit the floor, or say why not. **Never pad** — padding manufactures prose the
facts do not support and breaks the tone rules below.

| State | What to do |
|---|---|
| Meets the floors | Render normally |
| Below a floor, ≥ 1 sourced fact | Render it, and set `coverage_note`: *"Limited public reporting in the last N months — N item(s) found."* |
| Zero qualifying facts | Omit the section entirely, and name it in `not_covered` so the reader sees the gap |
| Fewer than 3 sections have content | Do not ship a near-empty document. Say plainly that public reporting on this company is too thin for a brief, and list what you did find |

## SOURCES

A flat, comma-separated list of **publisher names** — not URLs, not titles.
De-duplicate. The full links live in `brief.json`, which is where anyone
verifying a claim should look.

## TONE

Professional and matter-of-fact, modelled on equity research, rating-agency
opinions, and PitchBook profiles:

- Third person for the company. Use "we" only for this brief's own
  forward-looking inference ("we expect", "we assess"), never for facts a source
  already reported.
- Open every paragraph with the fact or assessment plus its driver in one
  sentence. No scene-setting openers ("In an evolving market…", "As the industry
  shifts…").
- Active voice; always name the actor ("X acquired Y for $725 million", never
  "changes were made to leadership").
- Pair numbers with a comparator the facts provide (prior period, peer,
  baseline); never a bare figure when a comparator exists, never an invented one.
- State reported facts plainly with light attribution ("per the announcement",
  "per the 8-K"); no hedge words on things a source stated as fact. Reserve
  "likely / appears to / could" for this brief's own inference, and make
  forward-looking claims conditional ("could pressure margins if integration
  slips").
- Risk Flags: terse consequence-paired sentences ("Elevated integration
  workload, with new-vendor onboarding flagged as at risk through H2 2026, is the
  primary watch item.").
- Plain vocabulary. Never: exclamation points; second person; marketing language
  even when a press release supplies it (restate neutrally); unsupported
  adjectives or superlatives ("innovative", "world-class", "robust" without a
  stated driver); opinions without a named metric or driver; filler ("It is worth
  noting that…").

**Tone anchors — register only, never copy their content:** "The stable outlook
reflects our expectation that the company will maintain its solid capital
adequacy and liquidity buffers." / "Downward pressure could occur in the event of
a substantial and multiyear deterioration in asset quality." / "Operator of an
interactive technology platform intended to aggregate local real estate data into
a 3-D map display."
