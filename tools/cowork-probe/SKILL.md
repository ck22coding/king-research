---
name: cowork-probe
description: Diagnostic probe that reports which capabilities are available in this environment — reading bundled reference files, web research, bundled script execution, and creating a Word document from a bundled template. Use when asked to run the cowork probe, check skill capabilities, or test what this environment can do.
---

# Cowork Probe

Throwaway diagnostic. It answers four questions about a host before we build a
real skill for it. Run it, paste the report back.

## Before Starting

No inputs. Everything needed is in this folder.

## Output Structure

A five-line report, one line per check, each `PASS` or `FAIL` with one sentence
of evidence. Nothing else.

## Step 1: Bundled reference files

Read `references/canary.md` in this skill's folder and report the canary string
it contains. If you cannot read sibling files, say so plainly — do not guess the
string.

## Step 2: Web research

Search the web for Waystar's most recent quarterly revenue. Report the figure,
the publication date, and the specific article URL. Then report **how many web
fetches you are able to make in one run** — if there is a cap, name it.

## Step 3: Bundled script execution

Run `scripts/probe.py` in this skill's folder and report its output verbatim. If
you cannot execute bundled scripts, say so — that is a valid and useful result.

## Step 4: Word document from a bundled template

Open `assets/probe-template.docx`, replace every `{{TOKEN}}` with the word
`FILLED`, and save it as `probe-output.docx`. Report whether the saved file kept
the original fonts, colours, and the shaded five-cell table.

## Step 5: Ignored folders

Report whether this folder contains anything you ignored or could not read,
specifically `.claude-plugin/`.

## Rules

- Report what actually happened. A `FAIL` is a useful result, not a problem to
  work around.
- Do not substitute an alternative approach for a failed check — the point is to
  learn the boundary, not to succeed anyway.

## Validation Checklist

- [ ] Five lines, each PASS or FAIL
- [ ] The canary string was read, not guessed
- [ ] The fetch cap is named, or stated as "no cap observed"
- [ ] Script output is verbatim, or execution is reported unavailable
