# What the deliverable needs from each section

The Jumpstart is assembled into a 15-slide deck by a later, separate step that reads
**only approved facts**. This file exists so research aims at slots that actually exist —
knowing that the timeline holds exactly 10 acquisitions, or that a persona title lands in
a small box, changes what you go looking for and how you shape the fact.

Nothing here is a licence to fabricate a value to fill a slot. **An empty slot is a
correct outcome**; an invented one is not. Slots the research can't fill are dropped by
the assembly step, and the coverage note explains why.

## Section → slot map

| Section | Slots it fills | Shape and count that fits |
|---|---|---|
| `definition` | Market definition quote · what the market is for · why it's growing · key uses | 1 quotable definition · 2-3 sentences on purpose · 2-3 on growth · **~11 short use phrases** |
| `market_size` | Size-over-time chart · CAGR callouts · unit label · geography | Cited year→value points only; 3 CAGR callouts (highest / middle / lowest series); one unit for all values |
| `segmentation` | The 3-category comparison table · buyer segments · size-chart series names | Per category: sub-types, examples, owner, mandatory?, benefits · **4 buyer segments** · the same 3 category names everywhere |
| `vendors` | Market-share chart · 4-tier ecosystem map · software categories · services categories · delivery trends | **4 named players + a residual** for the chart (only if shares are published) · tier name + one-line description per tier · **~6 software** and **~6 services** categories · **3 trends** |
| `deals` | M&A timeline · consolidation themes · activity takeaway | **Up to 10 deals**, each needing acquirer + target + `Mon YYYY` · **~10 two-word themes** · 1 takeaway sentence · 7 year markers ending at the current or previous year |
| `challenges` | 4 challenge cards · difficulty summary | **4 headers** (short phrases) · up to 5 supporting bullets each (the 4th card takes 3) · 1 summary sentence |
| `personas` | Purchaser column · user column · shared band | **6 purchaser titles, 4 pains, 3 wants** · **5 user titles, 6 pains, 3 wants** · **2 shared pains, 3 shared wants** — all short phrases |
| `processes` | Process comparison table | **2-3 processes**, each with pricing/cost bullets, motivations, and pain points — short bullets |
| `regulatory` | Regulatory drivers, regulatory challenges, rule-driven opportunities | Rule identifier + authority + status + date + what it changes |

## Written by the assembly step, not by research

These are synthesized from the approved facts after review. Do not research them
directly, and do not emit facts that are just opinions about them:

- The executive summary and the closing conclusions.
- **Opportunity themes** — five of them, each with a discussion question and a rationale.
  Research *evidence* that bears on an opportunity (a rule creating demand, an unserved
  segment named by a source, a capability everyone is acquiring) and file it under the
  section it belongs to. The opportunity framing is a synthesis job over reviewed facts.
- The market-trajectory phrase and the vendor-landscape sentence.
- Speaker notes.

## Slot-count discipline

Where the table names a count, treat it as the **target**, not a quota:

- Over-supplying is fine and useful — the assembly step ranks by `importance` and takes
  the top N. Give it more good facts than it needs.
- Under-supplying is honest when the evidence isn't there. Say so in the coverage note.
- **Never pad to a count.** A fifth challenge card invented to fill a slot is worse than
  four real ones and a gap.

## Two shapes that are easy to get wrong

**Deals need parts, not prose.** `"Waystar bought Iodine Software in October 2025"` is a
usable sentence but an unusable timeline entry. The timeline needs `acquirer`, `target`,
and a month-precise date as separate values in `stats` — write the sentence *and* fill
the stats.

**Persona and process items need one fact each.** A single fact listing six job titles
can't be split back apart with its sourcing intact. One title, one pain, one want = one
fact, each with its own source and its own `persona_item` / `process_item` stats.
