#!/usr/bin/env bash
# Drift check for the market-jumpstart plugin. No network, no `claude` call.
#
#   ./check-market-skill.sh
#
# The market skill's section list lives in three places that must agree, and
# nothing at runtime notices when they don't: a section missing from the schema
# enum is silently unemittable, and a section with no reference file sends the
# model looking for a file that isn't there. This asserts all three agree, plus
# the marketplace wiring.
#
# ponytail: three-way string comparison, not a JSON-Schema validator — the
# fields below are the ones that actually drift. Reach for ajv if the schema
# grows real rules.
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PLUGIN_DIR="$SCRIPT_DIR/plugins/market-jumpstart"
SCHEMA="$PLUGIN_DIR/references/output-schema.json"
SKILL="$PLUGIN_DIR/SKILL.md"
MARKETPLACE="$SCRIPT_DIR/.claude-plugin/marketplace.json"

failures=()
fail() { failures+=("$1"); }

# --- 1. the JSON files parse -------------------------------------------------
for f in "$SCHEMA" "$MARKETPLACE" "$PLUGIN_DIR/.claude-plugin/plugin.json"; do
  [[ -f "$f" ]] || { fail "missing file: ${f#"$SCRIPT_DIR"/}"; continue; }
  jq -e . "$f" >/dev/null 2>&1 || fail "not valid JSON: ${f#"$SCRIPT_DIR"/}"
done
[[ -f "$SKILL" ]] || fail "missing file: ${SKILL#"$SCRIPT_DIR"/}"
if [[ "${#failures[@]}" -gt 0 ]]; then
  printf 'FAIL\n'; printf '  - %s\n' "${failures[@]}"; exit 1
fi

# --- 2. schema enum vs reference files ---------------------------------------
# Reference files that are cross-cutting guidance, not sections.
NON_SECTION_REFS=(sourcing-honesty deck-token-map)

enum_sections=$(jq -r '.properties.facts.items.properties.section.enum[]' "$SCHEMA" | sort)
ref_sections=$(
  for f in "$PLUGIN_DIR"/references/*.md; do basename "$f" .md; done |
    grep -vxF -f <(printf '%s\n' "${NON_SECTION_REFS[@]}") | sort
)

if [[ "$enum_sections" != "$ref_sections" ]]; then
  while IFS= read -r s; do
    [[ -n "$s" ]] && fail "section '$s' is in the schema enum but has no references/$s.md"
  done < <(comm -23 <(echo "$enum_sections") <(echo "$ref_sections"))
  while IFS= read -r s; do
    [[ -n "$s" ]] && fail "references/$s.md exists but '$s' is not in the schema enum (add it, or list it in NON_SECTION_REFS)"
  done < <(comm -13 <(echo "$enum_sections") <(echo "$ref_sections"))
fi

# --- 3. every enum section is documented in SKILL.md --------------------------
# Each must appear in the step-4 section table, the step-5 reference list, and
# the step-6 budget table. All three are `slug`-quoted or a references/ path, so
# count occurrences rather than parsing markdown tables.
while IFS= read -r s; do
  [[ -n "$s" ]] || continue
  grep -qF "\`$s\`" "$SKILL" || fail "section '$s' is never named in SKILL.md"
  grep -qF "references/$s.md" "$SKILL" || fail "section '$s' is missing from SKILL.md's step-5 reference list"
  # Budget table rows look like: | `market_size` | ~8 | …
  grep -qE "^\| \`$s\` \| ~[0-9]+ \|" "$SKILL" || fail "section '$s' has no row in SKILL.md's step-6 budget table"
done <<< "$enum_sections"

# --- 4. marketplace wiring ----------------------------------------------------
plugin_name=$(jq -r '.name' "$PLUGIN_DIR/.claude-plugin/plugin.json")
[[ "$plugin_name" == "market-jumpstart" ]] || fail "plugin.json name is '$plugin_name', expected 'market-jumpstart'"
jq -e '.plugins[] | select(.name == "market-jumpstart" and .source == "./plugins/market-jumpstart")' \
  "$MARKETPLACE" >/dev/null 2>&1 || fail "marketplace.json has no market-jumpstart entry pointing at ./plugins/market-jumpstart"

# The SKILL.md frontmatter name is the trigger users type — a mismatch means
# /market-jumpstart resolves to nothing.
skill_name=$(awk '/^name:/ {print $2; exit}' "$SKILL")
[[ "$skill_name" == "market-jumpstart" ]] || fail "SKILL.md frontmatter name is '$skill_name', expected 'market-jumpstart'"

# --- report ------------------------------------------------------------------
echo "sections ($(wc -l <<< "$enum_sections" | tr -d ' ')): $(tr '\n' ' ' <<< "$enum_sections")"
if [[ "${#failures[@]}" -eq 0 ]]; then
  echo "RESULT: PASS"
else
  echo "RESULT: FAIL"
  printf '  - %s\n' "${failures[@]}"
  exit 1
fi
