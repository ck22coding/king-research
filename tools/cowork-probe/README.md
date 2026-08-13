# Cowork probe

Throwaway diagnostic. Run it once before trusting a host with the real skill.

It answers four questions we cannot answer from documentation:

1. Does the host load a skill from its `description` alone?
2. Can a skill read **sibling reference files** in its own folder, or must
   everything be inlined into `SKILL.md`?
3. Can a skill **execute bundled scripts**? Microsoft documents this for Copilot
   Studio agents but not for Cowork, so it has to be measured.
4. Can the host fill a **bundled `.docx` template** and keep its formatting?

Question 2 is the one that decides the shape of the package. If sibling files do
not load, `references/*.md` has to be folded into `SKILL.md` — which fits, since
Cowork allows 1 MB there.

## Run it

```
cp -r tools/cowork-probe \
  ~/Library/CloudStorage/OneDrive-*/Documents/Cowork/Skills/cowork-probe
```

Start a new Cowork conversation and say: **"run the cowork probe"**. Do not name
the skill file or paste its contents — whether the description alone triggers it
is check one.

Paste the five-line report back.

## Reading the result

| Result | What changes |
|---|---|
| All PASS | Ship `plugins/company-brief` to Cowork as-is |
| Reference files FAIL | Inline `references/*.md` into `SKILL.md` before shipping |
| Script execution FAIL | Expected on Cowork. The Word-fill path in `SKILL.md` covers it; Copilot Studio remains the route to byte-exact output |
| Template fill FAIL | The Copilot path cannot produce the approved format. Render on the Claude side and hand over the file |
| Web fetch capped low | Lower the per-section budgets in `SKILL.md` step 2 to fit, and expect thinner sections with coverage notes |

Delete the probe folder afterwards. It is not part of the product.
