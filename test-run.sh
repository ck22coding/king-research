#!/usr/bin/env bash
# Headless test/grading harness for the company-preview skill.
#
# Usage:
#   ./test-run.sh <company_name> <domain> <newsroom_url|""> <run_number>
#
# Example:
#   ./test-run.sh "Medtronic" "coherehealth.com" "" 0
#
# Runs the skill via `claude -p` exactly the way the Phase 4 runner will
# (plugin loaded from this tree, structured JSON output enforced by
# output-schema.json, web search/fetch only), saves raw + structured
# output under ../test-runs/, grades the structured output against
# output-schema.json's rules, and prints/saves a pass/fail summary.
#
# ponytail: hand-rolled, schema-specific jq checks below, not a general
# JSON-Schema validator. Fine while output-schema.json stays this simple;
# reach for a real validator (e.g. ajv) if the schema grows more rules.
#
# This file is also `source`d by test-run.grade.test.sh to unit-test the
# grade()/slugify() functions against fixture JSON, with no `claude` call
# and no network. Sourcing is safe: `main` only runs when this file is
# executed directly (see the BASH_SOURCE guard at the bottom).
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PLUGIN_DIR="$SCRIPT_DIR/plugins/company-preview"
SCHEMA_FILE="$PLUGIN_DIR/references/output-schema.json"
TEST_RUNS_DIR="$SCRIPT_DIR/../test-runs"
SECTIONS=(leadership news money growth_signals regulatory risk_flags segmentation market_sizing)

slugify() {
  echo "$1" | tr '[:upper:]' '[:lower:]' | sed -E 's/[^a-z0-9]+/-/g; s/^-+//; s/-+$//'
}

# grade <structured_output_json_file> <grade_txt_out_file>
# Writes the pass/fail summary to grade_txt_out_file (and stdout).
# Returns 0 on pass, 1 on fail.
grade() {
  local json_file="$1" grade_file="$2"
  local failures=()

  if [[ ! -s "$json_file" ]] || ! jq -e . "$json_file" >/dev/null 2>&1; then
    {
      echo "RESULT: FAIL"
      echo "validation failures:"
      echo "  - output is missing or not valid JSON"
    } | tee "$grade_file"
    return 1
  fi

  for key in newsroom_url tldr facts; do
    if ! jq -e "has(\"$key\")" "$json_file" >/dev/null 2>&1; then
      failures+=("missing required top-level key: $key")
    fi
  done

  local fact_count tldr
  fact_count=$(jq '(.facts // []) | length' "$json_file")
  tldr=$(jq -r '.tldr // ""' "$json_file")

  local section_lines=()
  for s in "${SECTIONS[@]}"; do
    local c
    c=$(jq --arg s "$s" '[(.facts // [])[] | select(.section == $s)] | length' "$json_file")
    section_lines+=("  $s: $c")
  done

  local valid_json bad_sections
  valid_json=$(printf '%s\n' "${SECTIONS[@]}" | jq -R . | jq -s .)
  bad_sections=$(jq -r --argjson valid "$valid_json" \
    '[(.facts // [])[] | select(([.section] - $valid) != []) | .section] | unique | .[]' \
    "$json_file" 2>/dev/null || true)
  if [[ -n "$bad_sections" ]]; then
    while IFS= read -r bs; do
      failures+=("fact.section not in the 8-value enum: $bs")
    done <<< "$bad_sections"
  fi

  local zero_source_count below_target_count
  zero_source_count=$(jq '[(.facts // [])[] | select((.sources // []) | length < 1)] | length' "$json_file")
  below_target_count=$(jq '[(.facts // [])[] | select((.sources // []) | length >= 1 and length < 2)] | length' "$json_file")
  if [[ "$zero_source_count" -gt 0 ]]; then
    failures+=("$zero_source_count fact(s) with zero sources")
  fi

  # A source url with no path (just the domain root) doesn't point at the
  # specific article — round-1 regression (medtronic-1, candid-health-1).
  local bare_homepage_count
  bare_homepage_count=$(jq '[(.facts // [])[].sources[]?.url | select(test("^https?://[^/]+/?$") or test("^https?://[^/]+/(news|press|newsroom|media|blog|press-releases|insights)/?$"; "i"))] | length' "$json_file")
  if [[ "$bare_homepage_count" -gt 0 ]]; then
    failures+=("$bare_homepage_count source(s) with a bare-homepage/index URL (no article path) — link to the specific article, not the domain root or a news index")
  fi

  local avg_links
  if [[ "$fact_count" -gt 0 ]]; then
    avg_links=$(jq '[(.facts // [])[].sources | length] | add / length' "$json_file")
  else
    avg_links="n/a"
  fi

  local bad_dates_count dated_count pct_dated
  bad_dates_count=$(jq '[(.facts // [])[] | select(.fact_date != null and ((.fact_date | test("^[0-9]{4}-[0-9]{2}-[0-9]{2}$")) | not))] | length' "$json_file")
  dated_count=$(jq '[(.facts // [])[] | select(.fact_date != null)] | length' "$json_file")
  if [[ "$bad_dates_count" -gt 0 ]]; then
    failures+=("$bad_dates_count fact(s) with fact_date not null and not YYYY-MM-DD")
  fi
  # DESIGN.md: "Every item is date-labeled" — a null fact_date fails grading.
  # (Schema stays nullable to mirror the DB column; the grader is the bar.)
  if [[ "$fact_count" -gt 0 && "$dated_count" -lt "$fact_count" ]]; then
    failures+=("$((fact_count - dated_count)) fact(s) with null fact_date — every fact must be dated (label approximate dates in the text)")
  fi
  if [[ "$fact_count" -gt 0 ]]; then
    pct_dated=$(jq -n --argjson d "$dated_count" --argjson t "$fact_count" '(($d / $t) * 100 | floor)')
  else
    pct_dated="n/a"
  fi

  local sentence_count
  if [[ -z "$tldr" ]]; then
    failures+=("tldr is empty")
    sentence_count=0
  else
    # Split on a period that ends a sentence (preceded by a lowercase
    # letter/digit, followed by a capital) — plain split(". ") false-
    # positives on abbreviations like "U.S." (round-2 regression).
    sentence_count=$(jq -rn --arg t "$tldr" '$t | [splits("(?<=[a-z0-9])[.!?]\\s+(?=[A-Z])")] | length')
  fi

  local mismatch_flag="no"
  if [[ "$fact_count" -eq 0 && "$tldr" == *STOP* ]]; then
    mismatch_flag="yes"
  fi

  {
    echo "facts: $fact_count"
    echo "sections:"
    printf '%s\n' "${section_lines[@]}"
    echo ""
    echo "avg links/fact: $avg_links"
    echo "facts below source target (<2 sources): $below_target_count"
    if [[ "$fact_count" -gt 0 ]]; then
      echo "facts with date: ${pct_dated}% (${dated_count}/${fact_count})"
    else
      echo "facts with date: n/a (0 facts)"
    fi
    echo "tldr sentences: $sentence_count"
    echo "tldr identity-mismatch flagged: $mismatch_flag"
    echo ""
    if [[ "${#failures[@]}" -eq 0 ]]; then
      echo "validation failures: none"
    else
      echo "validation failures:"
      printf '  - %s\n' "${failures[@]}"
    fi
    echo ""
    if [[ "${#failures[@]}" -eq 0 ]]; then
      echo "RESULT: PASS"
    else
      echo "RESULT: FAIL"
    fi
  } | tee "$grade_file"

  [[ "${#failures[@]}" -eq 0 ]]
}

main() {
  if [[ $# -ne 4 ]]; then
    echo "Usage: $0 <company_name> <domain> <newsroom_url|\"\"> <run_number>" >&2
    exit 2
  fi
  local name="$1" domain="$2" newsroom="$3" run="$4"

  # These values are interpolated into the claude prompt's key="value"
  # fields — reject anything that could break out of them (codex review).
  if [[ "$name" == *'"'* || "$name" == *$'\n'* ]]; then
    echo "ERROR: company name must not contain double quotes or newlines" >&2
    exit 2
  fi
  if [[ ! "$domain" =~ ^[A-Za-z0-9.-]+$ ]]; then
    echo "ERROR: domain must be a bare domain (letters/digits/dots/dashes only)" >&2
    exit 2
  fi
  if [[ -n "$newsroom" && ! "$newsroom" =~ ^https?://[^\"[:space:]]+$ ]]; then
    echo "ERROR: newsroom_url must be an http(s) URL with no quotes or whitespace" >&2
    exit 2
  fi

  mkdir -p "$TEST_RUNS_DIR"

  local slug raw_file out_file grade_file
  slug=$(slugify "$name")
  raw_file="$TEST_RUNS_DIR/${slug}-${run}.raw.json"
  out_file="$TEST_RUNS_DIR/${slug}-${run}.json"
  grade_file="$TEST_RUNS_DIR/${slug}-${run}.grade.txt"

  local prompt="/company-preview name=\"$name\" domain=\"$domain\" newsroom_url=\"$newsroom\""

  echo "Running: $prompt"
  echo "(plugin: $PLUGIN_DIR)"

  claude -p "$prompt" \
    --plugin-dir "$PLUGIN_DIR" \
    --output-format json \
    --tools "WebSearch,WebFetch" \
    --permission-mode dontAsk \
    --json-schema "$(cat "$SCHEMA_FILE")" \
    > "$raw_file"

  # Fail loudly when there's no structured_output — otherwise a CLI error or
  # schema refusal writes `null` here and grades as "missing keys", hiding
  # the real failure (codex review).
  if ! jq -e '(type == "array") and ((.[-1].structured_output? | type) == "object")' "$raw_file" >/dev/null 2>&1; then
    echo "FATAL: no structured_output in raw output (CLI error or schema refusal) — see $raw_file" >&2
    jq -r 'if type == "array" then (.[-1].result // "no result field") else . end' "$raw_file" 2>/dev/null | head -5 >&2 || true
    exit 1
  fi
  jq '.[-1].structured_output' "$raw_file" > "$out_file"

  echo ""
  echo "raw output:        $raw_file"
  echo "structured output: $out_file"
  echo "grade:              $grade_file"
  echo ""

  grade "$out_file" "$grade_file"
}

if [[ "${BASH_SOURCE[0]}" == "${0}" ]]; then
  main "$@"
fi
