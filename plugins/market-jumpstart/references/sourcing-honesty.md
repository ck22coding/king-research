# Sourcing & honesty — the cross-cutting guardrails

Read this before the first fact in any section. Every section reference file assumes it.

The person this research is for does not calculate market figures. He cites them:
*"this market is growing at 6% per <source>."* Everything below follows from that.

## 1. Cite, never calculate

**Zero derived numbers.** Specifically, all of these are forbidden even when they look
harmless and defensible:

| Tempting move | Why it's out |
|---|---|
| Parent market × a percentage → sub-market size | The percentage is yours, not a source's |
| Averaging two disagreeing estimates | Both estimates are the finding — see §2 |
| Annualizing a quarterly or monthly figure | Arithmetic the source chose not to publish |
| Converting a currency, or scaling €→$ | Same |
| Summing published segments into a total | The gaps and overlaps are unknown |
| Interpolating a missing year in a series | Invents a data point |
| Deriving CAGR from two size figures | This is the single most tempting one. Still no. |
| "Roughly", "on the order of", "approximately $X" with no source | An unsourced number wearing a hedge |

If a source did the arithmetic and published the result, cite the source. If it didn't,
**the number does not exist** — write the coverage note instead.

## 2. Conflicting estimates are the deliverable

Free market-sizing sources disagree constantly — different definitions, different
geographies, different base years. Do not resolve the disagreement.

- Keep **every** estimate as its own fact.
- Give them the **same `group_key`** (e.g. `tam-us-2024`) so the caller renders them
  side by side.
- Say in each fact's text what makes them differ if a source explains it (scope,
  geography, base year). If no source explains it, say nothing — don't theorize.
- Never pick a winner, never label one "most credible", never drop an outlier.

An assessment that shows `$3.6B / $4.6B / $5.0B, three publishers, three definitions` is
more honest and more useful than one that shows a confident `$4.4B`.

## 3. Two dates, and the dated flag

- `fact_date` = **publication date** of the primary source.
- `stats.year` = the year **the figure itself refers to**.

They are usually different: a report published March 2025 sizing the 2024 market is
`fact_date: 2025-03-01`, `stats.year: 2024`.

Staleness is judged on `stats.year`. When `stats.year` is more than **3 years** before
today, prefix the fact text with `(dated) `:

> `(dated) US denials management was $3.6B in 2022 per Fortune Business Insights.`

A 2019 figure republished last month is still a 2019 figure. Publication recency never
launders a stale number.

## 4. "Limited free coverage" is a correct answer

There is no paid data access here — no PitchBook, no Gartner seat, no research-firm
subscription. Narrow sub-markets frequently are not broken out by anyone free; only the
parent market is.

When that happens, the honest output is: **no fact, plus a coverage note that names the
gap.**

Good coverage notes:

> No published vendor share split exists for this sub-market on the free web — only
> parent-market (RCM) shares, which are not a substitute.

> Free sources size prior authorization technology overall; none break out the payer-side
> decisioning segment separately.

Bad coverage notes — these are all just a derived number with an apology attached:

> Coverage is thin, so we estimate the sub-market at roughly 15% of the parent market.

> Sources vary, so we used the midpoint.

A coverage note exists so the figure can be **absent**. It is never a licence to supply
one anyway.

## 5. What counts as a source

Usable on the free web:

- Research-firm **public pages** — Grand View Research, MarketsandMarkets, Fortune
  Business Insights, Precedence, Mordor and peers state headline size, base year and CAGR
  in the free page copy. Cite that page. If the figure is only behind the paywall, you
  do not have it.
- **Trade associations and their surveys** — HFMA, AHA, MGMA, AHIMA, CAQH, AMA, KLAS
  (public summaries), Peterson-KFF, Kaufman Hall flash reports.
- **Government / regulator** — CMS, HHS, OIG, FDA, GAO, MedPAC, CBO, state legislature
  and insurance-department sites, Federal Register.
- **Trade press** — Fierce Healthcare, MedCity News, Healthcare Dive, Modern Healthcare,
  Becker's, STAT.
- **Primary vendor and investor announcements** — for deals, funding, and named players.
  Label vendor claims about their *own* market position as vendor-sourced.

Not usable as the only source for a number: content-farm "market research" blogspam,
press-release-rehost sites with no named publisher, AI-generated market summaries,
Wikipedia for a figure (fine as a pointer to the underlying citation — then cite that).

Every link must point at the **specific page** that states the fact — never a domain root
and never a report-index page.

## 6. Labeling rules

- **Forecasts** are labeled as forecasts in the text and carry `is_forecast: true`.
- **Vendor self-claims** read `per the vendor's own release` and never as neutral fact.
- **Rumored or unconfirmed** deals are labeled "rumor" and still carry a link.
- **Surveys** name the population and sample basis when the source gives it
  (`~60% of hospitals surveyed, HFMA 2025`), because a survey of 200 CFOs and a survey of
  all US hospitals are not the same claim.
- **Definitions differ between sources.** When two sources size "the same" market
  differently because they define it differently, say so — that is exactly the
  information a reader needs to judge the numbers.

## 7. The self-check before emitting

For every fact, in order:

1. Is there a link, and does the linked page actually state this?
2. Did I compute any part of this number? → if yes, delete it.
3. Does `stats.year` exist, and is the `(dated)` prefix correct for it?
4. Is a disagreeing estimate being quietly dropped? → if yes, restore it with the shared
   `group_key`.
5. If the section produced nothing, did I write the coverage note?
