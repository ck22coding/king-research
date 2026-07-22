# TL;DR contract

Source: `BUILD.md` "TL;DR contract" (2026-07-15). Every `tldr` field must follow this exactly.

## Checklist

- [ ] Sentence 1 — what the company is/does.
- [ ] Sentence 2 — trajectory signal, informed by the headlines gathered during research (growing, contracting, pivoting, steady).
- [ ] Sentence 3 — **only if applicable**: acquisitions or partnerships in the last 3 months. Omit the sentence entirely if none — do not pad to 3 sentences.
- [ ] Every claim in the TL;DR traces back to a fact already in the `facts` array. No new information invented for the summary.
- [ ] No filler, no marketing language ("industry-leading", "innovative") — plain statements only.
- [ ] Tone matches the report's professional register (see the tone research at `~/Research/methodology-reusable/2026-07-22-research-report-tone-conventions/`): third person, active voice, no hedge words on reported facts, no unsupported adjectives. Sentence 1 may use the PitchBook-style categorical form where it reads naturally ("Provider of X software for Y customers…"), otherwise a plain subject-verb identity sentence.

## Examples

**2-sentence (no qualifying M&A/partnership in the last 3 months):**

> Cohere Health is a Boston-based prior-authorization and utilization-management software company serving health plans. Recent headlines show steady hiring and expanding health-plan partnerships, signaling continued growth.

**3-sentence (qualifying event in the last 3 months):**

> Medtronic is a Minneapolis-based medical device manufacturer spanning cardiovascular, neuroscience, medical-surgical, and diabetes portfolios. Headlines over the past year show continued FDA clearances and steady product launches across its core segments. In the last three months, Medtronic announced its acquisition of Acme Surgical Robotics, per the company newsroom.

**Exception — identity mismatch:** when the name/domain identity check fails, `tldr` is the single `STOP:` sentence explaining the mismatch and `facts` is empty. The 3-sentence contract does not apply to that output.
