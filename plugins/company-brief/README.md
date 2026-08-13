# Company Brief

Give it a company name and domain; get back a two-page Company Brief as a Word
document. Financials, growth signals, acquisitions and partnerships, news,
leadership, risk flags — every claim carrying a dated link to a specific
article.

One package, four places it runs. The folder layout is the Agent Skills open
format, which Claude and Microsoft Copilot both read.

## Install

**Microsoft 365 Copilot (Cowork)** — no admin, no app package:

```
cp -r plugins/company-brief \
  ~/Library/CloudStorage/OneDrive-*/Documents/Cowork/Skills/company-brief
```

Then share the skill with your team from Cowork's Customize tab; your edits flow
out to them automatically. Ask Cowork for "a company brief on <company>".

**Copilot Studio agent** — governed, and the only Copilot surface that runs the
bundled renderer:

```
cd plugins/company-brief
zip -r ../../company-brief.zip . -x '.claude-plugin/*' '*__pycache__*' '*.pyc'
```

Then in Copilot Studio: your agent → **Build** → **Skills +** → upload the zip.
Note that Studio agents bill Copilot Credits per run.

**claude.ai** — the same zip, uploaded under Settings → Capabilities → Skills.

**Claude Code**:

```
claude plugin marketplace add ck22coding/king-research
claude plugin install company-brief
```

## What is in here

| Path | Purpose |
|---|---|
| `SKILL.md` | The workflow. Follows the PnP `SKILL-SCHEMA.md` body order |
| `references/brief-format.md` | Layout, word budgets, sourcing floors, dates, tone |
| `references/brief-schema.md` | The `brief.json` content contract |
| `references/public-vs-private.md` | Status line, metric tiles, and sources by company type |
| `references/private-company-playbook.md` | Substitute sources and estimate labelling |
| `references/<section>.md` | Search tactics for each of the six sections |
| `assets/Company_Brief_Template.docx` | The formatting source of truth |
| `scripts/build_brief.py` | Validator and renderer, standard library only |

## How it renders

The skill writes `brief.json` first, then renders it. Both rendering paths read
that same file, so content is identical whichever platform produced it — only
the fidelity of the Word formatting differs.

Where scripts can run:

```
python3 scripts/build_brief.py brief.json --check   # validate against the limits
python3 scripts/build_brief.py brief.json           # write the .docx
```

`build_brief.py` needs no dependencies. A `.docx` is a zip of XML and only
`word/document.xml` carries content, so the renderer is `zipfile` plus string
building — it runs anywhere Python 3.9+ exists.

Where scripts cannot run (Cowork today), the skill fills
`Company_Brief_Template.docx` directly in Word. The template holds one prototype
paragraph of each kind tagged with a `{{TOKEN}}`; `SKILL.md` has the token map.

**All formatting lives in the template**, not in the script. Restyle it in Word
and both paths follow — there are no style constants to drift.

## Changing the format

1. Edit `assets/Company_Brief_Template.docx` in Word. Keep the `{{TOKEN}}`
   placeholders intact.
2. Adjust the numbers in `references/brief-format.md` if the budgets moved.
3. Mirror any budget change in the constants at the top of `scripts/build_brief.py`.
4. Run `python3 tests/test_build_brief.py` from the repo root.

The test suite round-trips the approved Waystar brief: it renders the fixture and
asserts the output matches the source document paragraph for paragraph, then
checks every limit has a case that fails when the limit is removed.
