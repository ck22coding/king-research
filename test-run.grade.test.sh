#!/usr/bin/env bash
# Unit test for test-run.sh's grade() function, run against fixture JSON
# (no `claude` invocation, no network, no cost). Exercises the jq-based
# grading rules directly: run
#
#   ./test-run.grade.test.sh
#
# Sources test-run.sh for its grade()/slugify() functions only (guarded by
# a BASH_SOURCE check so `main` doesn't run and no `claude` call happens).
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=test-run.sh
source "$SCRIPT_DIR/test-run.sh"

TMP_DIR="$(mktemp -d)"
trap 'rm -rf "$TMP_DIR"' EXIT

fail_count=0
assert() {
  local desc="$1" got="$2" want="$3"
  if [[ "$got" != "$want" ]]; then
    echo "FAIL: $desc — expected [$want], got [$got]"
    fail_count=$((fail_count + 1))
  fi
}
assert_contains() {
  local desc="$1" haystack="$2" needle="$3"
  if [[ "$haystack" != *"$needle"* ]]; then
    echo "FAIL: $desc — expected to find [$needle]"
    fail_count=$((fail_count + 1))
  fi
}

# --- Fixture 1: well-formed output, should PASS -----------------------
cat > "$TMP_DIR/good.json" <<'EOF'
{
  "newsroom_url": "https://acme.com/news",
  "tldr": "Acme makes widgets. Hiring is up this quarter.",
  "facts": [
    {
      "section": "leadership",
      "text": "New CFO hired.",
      "fact_date": "2026-05-01",
      "group_key": null,
      "sources": [
        {"publisher": "Acme Press", "title": "Acme names CFO", "url": "https://acme.com/news/cfo", "year": 2026},
        {"publisher": "TradeRag", "title": null, "url": "https://traderag.com/acme-cfo", "year": 2026}
      ]
    },
    {
      "section": "growth_signals",
      "text": "Product launch.",
      "fact_date": "2026-06-15",
      "group_key": "acme-launch",
      "sources": [
        {"publisher": "Acme Press", "title": null, "url": "https://acme.com/news/launch", "year": null}
      ]
    }
  ]
}
EOF

set +e
grade "$TMP_DIR/good.json" "$TMP_DIR/good.grade.txt"
good_exit=$?
set -e
good_grade="$(cat "$TMP_DIR/good.grade.txt")"

assert "good fixture exit code" "$good_exit" "0"
assert_contains "good fixture reports fact count" "$good_grade" "facts: 2"
assert_contains "good fixture reports leadership count" "$good_grade" "leadership: 1"
assert_contains "good fixture reports growth_signals count" "$good_grade" "growth_signals: 1"
assert_contains "good fixture flags below-target source count" "$good_grade" "below source target (<2 sources): 1"
assert_contains "good fixture reports validation failures: none" "$good_grade" "validation failures: none"
assert_contains "good fixture result" "$good_grade" "RESULT: PASS"

# --- Fixture 2: malformed output, should FAIL --------------------------
cat > "$TMP_DIR/bad.json" <<'EOF'
{
  "newsroom_url": null,
  "tldr": "",
  "facts": [
    {
      "section": "not_a_real_section",
      "text": "Bogus section.",
      "fact_date": "05/01/2026",
      "group_key": null,
      "sources": [
        {"publisher": "X", "title": null, "url": "https://x.com/a", "year": null}
      ]
    },
    {
      "section": "money",
      "text": "No sources attached.",
      "fact_date": null,
      "group_key": null,
      "sources": []
    }
  ]
}
EOF

set +e
grade "$TMP_DIR/bad.json" "$TMP_DIR/bad.grade.txt"
bad_exit=$?
set -e
bad_grade="$(cat "$TMP_DIR/bad.grade.txt")"

assert "bad fixture exit code" "$bad_exit" "1"
assert_contains "bad fixture flags unknown section" "$bad_grade" "not in the section enum: not_a_real_section"
assert_contains "bad fixture flags zero-source fact" "$bad_grade" "1 fact(s) with zero sources"
assert_contains "bad fixture flags bad date" "$bad_grade" "fact_date not null and not YYYY-MM-DD"
assert_contains "bad fixture flags undated fact" "$bad_grade" "null fact_date"
assert_contains "bad fixture flags empty tldr" "$bad_grade" "tldr is empty"
assert_contains "bad fixture result" "$bad_grade" "RESULT: FAIL"

# --- Fixture 3: identity-mismatch shape (0 facts), should PASS ---------
cat > "$TMP_DIR/mismatch.json" <<'EOF'
{
  "newsroom_url": null,
  "tldr": "STOP: Medtronic and coherehealth.com do not appear to be the same company — coherehealth.com belongs to Cohere Health, a VC-backed prior-auth startup.",
  "facts": []
}
EOF

set +e
grade "$TMP_DIR/mismatch.json" "$TMP_DIR/mismatch.grade.txt"
mismatch_exit=$?
set -e
mismatch_grade="$(cat "$TMP_DIR/mismatch.grade.txt")"

assert "mismatch fixture exit code" "$mismatch_exit" "0"
assert_contains "mismatch fixture reports facts: 0" "$mismatch_grade" "facts: 0"
assert_contains "mismatch fixture flags identity mismatch" "$mismatch_grade" "tldr identity-mismatch flagged: yes"
assert_contains "mismatch fixture result" "$mismatch_grade" "RESULT: PASS"

# --- Fixture 4: bare-homepage source URL, should FAIL ------------------
# Round-1 regression: medtronic-1 and candid-health-1 both cited a bare
# domain root (e.g. "https://news.medtronic.com") as a source instead of
# the specific article — unverifiable, not a real supporting link.
cat > "$TMP_DIR/homepage.json" <<'EOF'
{
  "newsroom_url": "https://acme.com/news",
  "tldr": "Acme makes widgets. Hiring is up this quarter.",
  "facts": [
    {
      "section": "growth_signals",
      "text": "Acme expands into general surgery.",
      "fact_date": "2026-06-03",
      "group_key": null,
      "sources": [
        {"publisher": "Acme Newsroom", "title": null, "url": "https://news.acme.com", "year": 2026},
        {"publisher": "Trade Rag", "title": "Acme expands", "url": "https://traderag.com/acme-expands", "year": 2026}
      ]
    }
  ]
}
EOF

set +e
grade "$TMP_DIR/homepage.json" "$TMP_DIR/homepage.grade.txt"
homepage_exit=$?
set -e
homepage_grade="$(cat "$TMP_DIR/homepage.grade.txt")"

assert "homepage fixture exit code" "$homepage_exit" "1"
assert_contains "homepage fixture flags bare-domain source" "$homepage_grade" "bare-homepage"
assert_contains "homepage fixture result" "$homepage_grade" "RESULT: FAIL"

# --- Fixture 4b: news-index source URL (not an article), should FAIL ----
cat > "$TMP_DIR/index.json" <<'EOF'
{
  "newsroom_url": "https://acme.com/news",
  "tldr": "Acme makes widgets. Hiring is up this quarter.",
  "facts": [
    {
      "section": "growth_signals",
      "text": "Acme launched a product.",
      "fact_date": "2026-06-03",
      "group_key": null,
      "sources": [
        {"publisher": "Acme Newsroom", "title": null, "url": "https://acme.com/press/", "year": 2026},
        {"publisher": "Trade Rag", "title": "Acme launches", "url": "https://traderag.com/acme-launch", "year": 2026}
      ]
    }
  ]
}
EOF

set +e
grade "$TMP_DIR/index.json" "$TMP_DIR/index.grade.txt"
index_exit=$?
set -e
index_grade="$(cat "$TMP_DIR/index.grade.txt")"

assert "index fixture exit code" "$index_exit" "1"
assert_contains "index fixture flags index-page source" "$index_grade" "index URL"

# --- Fixture 5: TL;DR sentence count shouldn't false-split on abbreviations
# Round-2 regression: medtronic-2's TL;DR is 3 well-formed sentences, but
# the naive split(". ") counted 4 because "U.S. clearance" contains ". ".
cat > "$TMP_DIR/abbrev.json" <<'EOF'
{
  "newsroom_url": "https://acme.com/news",
  "tldr": "Acme is a device maker selling to hospitals worldwide. It won first U.S. clearance for its new robot this quarter. In June 2026 it acquired a smaller rival.",
  "facts": []
}
EOF

set +e
grade "$TMP_DIR/abbrev.json" "$TMP_DIR/abbrev.grade.txt"
set -e
abbrev_grade="$(cat "$TMP_DIR/abbrev.grade.txt")"

assert_contains "abbreviation fixture counts 3 sentences, not 4" "$abbrev_grade" "tldr sentences: 3"

# --- Fixture 6: not JSON at all, should FAIL with the parse message ------
# This is what a truncated or interrupted claude run leaves behind.
echo 'this is not json {' > "$TMP_DIR/garbage.json"

set +e
grade "$TMP_DIR/garbage.json" "$TMP_DIR/garbage.grade.txt"
garbage_exit=$?
set -e
garbage_grade="$(cat "$TMP_DIR/garbage.grade.txt")"

assert "garbage fixture exit code" "$garbage_exit" "1"
assert_contains "garbage fixture names the parse failure" "$garbage_grade" "output is missing or not valid JSON"
assert_contains "garbage fixture result" "$garbage_grade" "RESULT: FAIL"

# --- Fixture 7: valid JSON missing a required top-level key, should FAIL --
cat > "$TMP_DIR/missing-key.json" <<'EOF'
{
  "newsroom_url": null,
  "tldr": "Acme makes widgets. Hiring is up this quarter."
}
EOF

set +e
grade "$TMP_DIR/missing-key.json" "$TMP_DIR/missing-key.grade.txt"
missing_exit=$?
set -e
missing_grade="$(cat "$TMP_DIR/missing-key.grade.txt")"

assert "missing-key fixture exit code" "$missing_exit" "1"
assert_contains "missing-key fixture names the absent key" "$missing_grade" "missing required top-level key: facts"
assert_contains "missing-key fixture result" "$missing_grade" "RESULT: FAIL"

# --- slugify sanity -----------------------------------------------------
assert "slugify lowercases and dashes" "$(slugify "Cohere Health")" "cohere-health"
# Real company names carry punctuation — it must collapse to single dashes
# with no leading/trailing dash (these become test-runs/ filenames).
assert "slugify strips punctuation and edge dashes" "$(slugify "(R1 RCM Holdings), Inc.")" "r1-rcm-holdings-inc"

if [[ "$fail_count" -eq 0 ]]; then
  echo "ALL PASS (grade() + slugify unit tests)"
  exit 0
else
  echo "$fail_count assertion(s) failed"
  exit 1
fi
