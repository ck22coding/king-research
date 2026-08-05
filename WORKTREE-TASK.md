# Worktree Task: 2.1 — Wire tone spec into the generate prompt

## Branch
`dung/2.1-tone-spec-wiring`

## Task Description
Wire the researched report-tone conventions into the company-brief generation prompt (the `kind='generate'` path):
- Source: paste-ready do/don't rules in `~/Research/methodology-reusable/2026-07-22-research-report-tone-conventions/output.md`
- Target: the brief-generation prompt in this skill repo

LESSON (commit `69609c5` in the runner repo): bare `claude -p` calls extracted from a skill silently lose SKILL.md's ambient rules. An A/B on the live model proved prompt wording alone does NOT fix it — bind rules at the `--json-schema` field description where they must hold. Apply the same thinking here: put tone rules where the generate call actually reads them, and add a red-without/green-with regression test.

## Dependencies (all complete)
None

## Downstream Impact
These tasks are waiting on this one:
None — no tasks depend on this one.

## Project Context
- Full roadmap: `/Users/carterking/Projects/dad/ROADMAP.md`
- Narrative status: `/Users/carterking/Projects/dad/PROJECT.md`
- Tone research: `~/Research/methodology-reusable/2026-07-22-research-report-tone-conventions/output.md`

## Instructions
1. Read this file to understand your task scope.
2. Run `/opusplan` to create a detailed implementation plan.
3. Get user approval on the plan before building.
4. When done, commit your changes to this branch and run the skill suite (incl. `check-market-skill.sh` drift check if touched).

## Cleanup
When this task is complete:
1. Mark 2.1 as `[x]` in `/Users/carterking/Projects/dad/ROADMAP.md`
2. Run `git worktree remove .claude/worktrees/dung-2.1-tone-spec-wiring` from the main repo

## Verify-and-close note (2026-08-05)

Investigated — `kind='generate'` lives in `runner/index.mjs` `runSynthesisPass`, not
in this repo. This skill is research-only (SKILL.md line 212: never writes files,
never runs shell, only search/fetch + structured output) — there is no generate
prompt here to wire the tone spec into. The one prose touchpoint this skill does
own, the `tldr` field (full-run mode, SKILL.md step 10), was already tone-aligned
on `main` before this branch existed (`05e8564`, 2026-07-22, in
`references/tldr-contract.md`). That path runs with the plugin loaded (real
SKILL.md ambient rules + file-read access to `tldr-contract.md`), so it isn't
subject to the "field description outranks prompt" bug (`69609c5`) — same scoping
that commit itself used to exclude this path.

Root-cause schema-description fix is tracked/landed in the runner repo (see that
repo's commit for the actual change), not this one.

Baseline re-confirmed green in this session:
- `bash test-run.grade.test.sh` → `ALL PASS (grade() + slugify unit tests)`
- `bash check-market-skill.sh` → `RESULT: PASS`

This worktree's diff is documentation-only. Not marking ROADMAP.md 2.1 as `[x]`
from here — that's Task 1's call once the runner-repo fix lands.
