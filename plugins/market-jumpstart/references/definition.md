# Definition — research prompt

Section slug: `definition`.

## Recency rule

None — definitions are stable. Prefer the most authoritative statement over the most
recent one.

## Coverage checklist

- [ ] A formal definition of the market, ideally **quoted** from a standards body, trade
      association, or regulator rather than paraphrased from a vendor
- [ ] What the market is *for* — the purpose and the impact when it works
- [ ] Why it is growing — demand drivers, policy tailwinds, technology shifts (a growth
      figure here is welcome but its home is `market_size`)
- [ ] The distinct **uses / purposes** the market serves — aim for a wide list of short,
      non-overlapping phrases, not three broad ones
- [ ] Where the boundary sits against adjacent markets, especially the parent market

## Search tactics

- Start with the **trade association or standards body** that owns the term. In US
  healthcare that usually means HFMA, AHIMA, MGMA, AHA, CAQH, NCQA, HL7, or a specialty
  society. Their definitions are quotable and neutral.
- Then a **regulator or government** definition if one exists — CMS manuals, Federal
  Register preambles and HHS glossaries define many healthcare market terms precisely,
  and a regulatory definition is the strongest kind to quote.
- Then **research-firm public pages**, whose opening paragraph is usually a serviceable
  market definition and states the scope their sizing uses. Note that scope — it explains
  why their number differs from another firm's.
- **Vendor category pages** last, and only for the uses list — vendors describe use cases
  well and define markets self-servingly.
- For the boundary: search the parent market's definition and note explicitly what it
  includes that this sub-market does not.

## Query pattern

`"<market>" definition <association>`
`what is "<market>" healthcare`
`"<market>" CMS OR HHS definition`
`"<market>" vs "<parent market>" difference`
`"<market>" use cases`

## Feeds

The market definition and scope statement, the purpose and growth-driver narrative, and
the key-uses list. Also the `SUGGESTED CATEGORY:` channel (SKILL.md step 4) — a category
of information the standard section list misses goes here.

## Notes

- A quoted definition beats a written one. If you find a good quote, put the quote in the
  fact text and attribute it inline.
- If two respected bodies define the market differently, that's a `group_key`-shared pair
  of facts, not a choice to make.
- `stats: null` is normal for most facts in this section.
- Do not restate the `includes`/`excludes` the scout already fixed — extend or evidence
  it, don't duplicate it.
