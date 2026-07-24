# Deals — M&A and funding — research prompt

Section slug: `deals`.

## Recency rule

**Hard window: the last 7 years, and the most recent deal must fall in the current or
previous year.** This is not a style preference — the deliverable's timeline has seven
year markers anchored to the present, so an older deal has nowhere to sit. Drop it rather
than stretching the window. No `(dated) ` escape hatch here.

Aim for up to **10** acquisitions, chosen for significance, spread across the window
rather than clustered in one year where possible.

## Coverage checklist

- [ ] Acquisitions: **acquirer**, **target**, **month + year**, and deal value where
      disclosed
- [ ] Funding rounds: company, amount, round, lead investors
- [ ] PE take-privates and platform roll-ups — often the biggest structural events in a
      healthcare sub-market and easy to miss by searching only "acquisition"
- [ ] The **recurring themes** across the deals — what capability buyers keep buying
      (e.g. "clinical AI", "payer connectivity", "coding automation"). Short phrases,
      ~2 words each.
- [ ] Whether the market is consolidating, fragmenting, or steady, per what the deals show

## Search tactics

- **Trade press deal coverage**: Fierce Healthcare, MedCity News, Healthcare Dive,
  Modern Healthcare, Becker's, Axios Pro Rata healthcare, STAT.
- **Acquirer newsrooms** for the primary announcement — always prefer the press release
  over an aggregator for acquirer/target/date, then add trade coverage as the second link.
- **Healthcare-IT M&A round-ups** published quarterly or annually by banks and advisors
  are dense with deals and usually free.
- **Public-company filings** (8-K, 10-K "Acquisitions" note) confirm dates and values
  when press coverage is vague.
- **Funding**: Crunchbase as a pointer only, then the company's release and the trade
  story that names the round size and lead investor.
- Search the **named vendors from `vendors`** individually — market-level deal searches
  miss deals that only trade press covered under the vendor's name.

## Query pattern

`"<market>" acquisition <year>`
`"<market>" M&A consolidation`
`"<vendor name>" acquires`
`"<vendor name>" raises Series`
`healthcare "<market>" private equity take-private`
`"<market>" funding round <year>`

## Stats shapes

- `acquisition` → `{type:"acquisition", acquirer, target, deal_value, announced}`
  — `announced` is `YYYY-MM-DD`; the timeline needs month precision, so chase the month.
  Omit `deal_value` when undisclosed; never estimate it.
- `funding` → `{type:"funding", company, amount, round, lead_investors:[…]}`

## Feeds

The acquisitions timeline (acquirer, target, and the deal date under the matching year
marker), the consolidation-themes list, and the market-activity takeaway.

## Notes

- **Month precision matters.** A deal dated to the year only cannot be placed on the
  timeline. Chase the month; if it's genuinely unavailable, say `(date approximate)` in
  the text and use the first of the month you believe it landed in — and only when you
  have real evidence for that month.
- Rumored deals are labeled "rumor", still linked, and never placed on the timeline —
  the caller decides.
- One deal covered by five outlets is **one** fact with several sources, not five facts.
- Deals *adjacent* to the market (the acquirer bought a company in the parent market)
  belong only if a source ties the rationale to this market. Say the tie in the text.
