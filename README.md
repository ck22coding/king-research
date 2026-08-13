# King Research

Research skills that produce finished deliverables. Written in the Agent Skills
open format, so the same folder runs on Claude and on Microsoft Copilot.

| Skill | Produces |
|---|---|
| **[company-brief](plugins/company-brief)** | A two-page Company Brief on one company, as a Word document |
| [market-jumpstart](plugins/market-jumpstart) | A structured research brief on a healthcare sub-market |
| ~~company-preview~~ | **Deprecated** — superseded by `company-brief` |

## Install

**Claude Code** (no GitHub account needed):

```
claude plugin marketplace add ck22coding/king-research
claude plugin install company-brief
```

**Microsoft 365 Copilot, claude.ai, Copilot Studio** — see
[plugins/company-brief/README.md](plugins/company-brief/README.md) for all four
deployment paths.

## Development

```
python3 tests/test_build_brief.py     # renderer round-trip + budget assertions
./test-run.sh                         # company-preview research run (deprecated skill)
./check-market-skill.sh               # market-jumpstart lint
```

`tools/` holds dev utilities that are **not** shipped inside any skill:

| Tool | Purpose |
|---|---|
| `make_template.py` | Rebuilds `Company_Brief_Template.docx` from the approved source brief |
| `make_fixture.py` | Rebuilds the golden test fixture from the same source |
| `cowork-probe/` | Throwaway skill that measures what a Copilot host can actually do |

## Why company-preview was retired

It emitted JSON for the King Research CRM runner — a local worker paired to a
Supabase-backed web app. That stack is frozen. `company-brief` keeps the research
rules, drops the runner, and produces the Word document directly, which is what
the deliverable always was.
