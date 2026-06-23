#!/usr/bin/env bash
# =============================================================================
# case_scaffold.sh - create the persistent case workspace + case.json ledger
# pro-se-dispute-resolver | Phase 8 spine (Persistent Case Tracker)
#
# PURPOSE
#   Create the case workspace and the machine-readable case.json ledger that
#   powers deterministic phase gates. The ledger is the determinism spine: phase
#   gates check fields here, not the model's memory. Also lays down the folder
#   structure (exhibits, letters, complaints, small-claims) and the banner-headed
#   chronology.md and tracker.md skeletons.
#
# USAGE
#   ./case_scaffold.sh [CASE_DIR] [options]
#     CASE_DIR            target directory (default: ./case)
#
#   Options (all optional; seed values for case.json):
#     --type VALUE          dispute_type (deposit|chargeback|debt-collection|
#                           credit-report|goods-services|wage-clawback)
#     --state XX            two-letter state code
#     --role VALUE          tenant|cardholder|debtor|consumer|employee
#     --amount VALUE        dollar amount in dispute (number)
#     --counterparty VALUE  the other side (landlord/merchant/collector/bureau)
#     --force               overwrite an existing case dir (NON-default; explicit)
#     -h, --help            show this help and exit
#
# EXAMPLES
#   ./case_scaffold.sh
#   ./case_scaffold.sh ./mycase --type deposit --state CA --role tenant \
#       --amount 1800 --counterparty "Acme Property Mgmt"
#
# BEHAVIOR
#   - Idempotent / SAFE BY DEFAULT: refuses to clobber an existing non-empty case
#     dir unless --force is given. No destructive defaults.
#   - Writes valid case.json via python3 if available, else a portable here-doc.
#   - Pure bash + coreutils (mkdir, printf, here-docs). No network, no secrets,
#     no credentials, no auto-submission to any portal.
# =============================================================================

set -euo pipefail

# ---- defaults ---------------------------------------------------------------
CASE_DIR="./case"
DISPUTE_TYPE=""
STATE=""
ROLE=""
AMOUNT=""
COUNTERPARTY=""
FORCE=0

BANNER_MD='> **NOT LEGAL ADVICE.** This is self-help preparation, not a lawyer and not
> legal representation. It does not guarantee any outcome. Verify every fact,
> citation, address, and deadline before you send or file anything. For anything
> beyond small-claims scope, consult a licensed attorney in your state.'

usage() {
    sed -n '2,/^# ====/p' "$0" | sed 's/^# \{0,1\}//' | sed '$d'
}

# ---- arg parsing ------------------------------------------------------------
POSITIONAL_SET=0
while [ "$#" -gt 0 ]; do
    case "$1" in
        --type)         DISPUTE_TYPE="${2:-}"; shift 2 ;;
        --state)        STATE="${2:-}"; shift 2 ;;
        --role)         ROLE="${2:-}"; shift 2 ;;
        --amount)       AMOUNT="${2:-}"; shift 2 ;;
        --counterparty) COUNTERPARTY="${2:-}"; shift 2 ;;
        --force)        FORCE=1; shift ;;
        -h|--help)      usage; exit 0 ;;
        --*)
            printf 'ERROR: unknown option: %s\n' "$1" >&2
            exit 2 ;;
        *)
            if [ "$POSITIONAL_SET" -eq 0 ]; then
                CASE_DIR="$1"; POSITIONAL_SET=1; shift
            else
                printf 'ERROR: unexpected extra argument: %s\n' "$1" >&2
                exit 2
            fi ;;
    esac
done

# ---- guard: do not clobber --------------------------------------------------
if [ -e "$CASE_DIR" ]; then
    if [ "$FORCE" -ne 1 ]; then
        if [ -n "$(ls -A "$CASE_DIR" 2>/dev/null || true)" ]; then
            printf 'ERROR: %s already exists and is not empty.\n' "$CASE_DIR" >&2
            printf 'Refusing to overwrite. Re-run with --force to proceed.\n' >&2
            exit 1
        fi
    else
        printf 'WARNING: --force given; reusing existing dir %s\n' "$CASE_DIR" >&2
    fi
fi

# ---- create folder structure ------------------------------------------------
mkdir -p \
    "$CASE_DIR" \
    "$CASE_DIR/exhibits" \
    "$CASE_DIR/letters" \
    "$CASE_DIR/complaints" \
    "$CASE_DIR/small-claims"

# ---- chronology.md ----------------------------------------------------------
write_if_absent() {
    # write_if_absent PATH  (reads body from stdin); honors --force
    local path="$1"
    if [ -e "$path" ] && [ "$FORCE" -ne 1 ]; then
        printf 'skip (exists): %s\n' "$path" >&2
        cat >/dev/null
        return 0
    fi
    cat >"$path"
    printf 'wrote: %s\n' "$path" >&2
}

write_if_absent "$CASE_DIR/chronology.md" <<EOF
# Case Chronology

$BANNER_MD

A dated timeline of every relevant event. Keep it factual and neutral — no
conclusions, no admissions. Cite the exhibit that proves each entry.

| Date (YYYY-MM-DD) | Event | Source / Exhibit | Notes |
| --- | --- | --- | --- |
|  |  |  |  |

## Evidence gaps to close
- (List facts you cannot yet prove. Flag case-critical gaps loudly.)
EOF

# ---- exhibits/EXHIBIT-INDEX.md ---------------------------------------------
write_if_absent "$CASE_DIR/exhibits/EXHIBIT-INDEX.md" <<EOF
# Exhibit Index

$BANNER_MD

Label every piece of evidence (Exhibit A, B, C, ...). Keep originals; file
copies here. Note for each: what it proves and which chronology entry it backs.

| Exhibit | Description | What it proves | Date | File |
| --- | --- | --- | --- | --- |
| A |  |  |  |  |
EOF

# ---- tracker.md -------------------------------------------------------------
write_if_absent "$CASE_DIR/tracker.md" <<EOF
# Case Tracker

$BANNER_MD

This is the at-a-glance status. The machine-readable source of truth is
\`case.json\`. Always keep the SOONEST deadline and the single NEXT ACTION current.

- **Dispute type:** ${DISPUTE_TYPE:-(unset)}
- **Role:** ${ROLE:-(unset)}
- **State:** ${STATE:-(unset)}
- **Counterparty:** ${COUNTERPARTY:-(unset)}
- **Amount:** ${AMOUNT:-(unset)}
- **Current phase:** 0 (Issue Classification)

## Soonest deadline
- (none computed yet — run scripts/deadline_calc.py at Phase 2)

## Next action
- Complete Phase 0 classification (dispute_type, role, state, counterparty,
  amount, key_dates, one-line problem statement).

## Sent / received log
| Date | Direction | Item | Method | Reply deadline |
| --- | --- | --- | --- | --- |
|  |  |  |  |  |
EOF

# ---- case.json (ledger) -----------------------------------------------------
CASE_JSON="$CASE_DIR/case.json"

if [ -e "$CASE_JSON" ] && [ "$FORCE" -ne 1 ]; then
    printf 'skip (exists): %s\n' "$CASE_JSON" >&2
else
    if command -v python3 >/dev/null 2>&1; then
        # Preferred path: python3 guarantees valid JSON and safe escaping.
        DISPUTE_TYPE="$DISPUTE_TYPE" STATE="$STATE" ROLE="$ROLE" \
        AMOUNT="$AMOUNT" COUNTERPARTY="$COUNTERPARTY" CASE_JSON="$CASE_JSON" \
        python3 - <<'PY'
import json, os

def opt(name):
    v = os.environ.get(name, "")
    return v if v != "" else None

amount = opt("AMOUNT")
if amount is not None:
    try:
        amount = float(amount) if ("." in amount) else int(amount)
    except ValueError:
        pass  # leave as string if not numeric

ledger = {
    "dispute_type": opt("DISPUTE_TYPE"),
    "role": opt("ROLE"),
    "state": opt("STATE"),
    "counterparty": opt("COUNTERPARTY"),
    "amount": amount,
    "key_dates": [],
    "governing_law": [],
    "forum_order": [],
    "deadlines": [],
    "evidence_gaps": [],
    "assessment": {},
    "sent_log": [],
    "escalation": {},
    "small_claims": {},
    "phase": 0,
    "next_action": "Complete Phase 0 classification (dispute_type, role, state, "
                   "counterparty, amount, key_dates, problem statement).",
}

with open(os.environ["CASE_JSON"], "w", encoding="utf-8") as fh:
    json.dump(ledger, fh, indent=2, ensure_ascii=False)
    fh.write("\n")
PY
        printf 'wrote: %s (via python3)\n' "$CASE_JSON" >&2
    else
        # Portable fallback: emit JSON with a here-doc. JSON-escape the few
        # free-text fields that could contain quotes/backslashes.
        json_escape() {
            printf '%s' "$1" | sed -e 's/\\/\\\\/g' -e 's/"/\\"/g'
        }
        json_field() {
            # json_field VALUE  -> "value" or null (numbers left bare for amount)
            if [ -z "$1" ]; then printf 'null'; else printf '"%s"' "$(json_escape "$1")"; fi
        }
        json_amount() {
            if [ -z "$1" ]; then printf 'null'
            elif printf '%s' "$1" | grep -Eq '^[0-9]+(\.[0-9]+)?$'; then printf '%s' "$1"
            else printf '"%s"' "$(json_escape "$1")"; fi
        }
        {
            printf '{\n'
            printf '  "dispute_type": %s,\n' "$(json_field "$DISPUTE_TYPE")"
            printf '  "role": %s,\n' "$(json_field "$ROLE")"
            printf '  "state": %s,\n' "$(json_field "$STATE")"
            printf '  "counterparty": %s,\n' "$(json_field "$COUNTERPARTY")"
            printf '  "amount": %s,\n' "$(json_amount "$AMOUNT")"
            printf '  "key_dates": [],\n'
            printf '  "governing_law": [],\n'
            printf '  "forum_order": [],\n'
            printf '  "deadlines": [],\n'
            printf '  "evidence_gaps": [],\n'
            printf '  "assessment": {},\n'
            printf '  "sent_log": [],\n'
            printf '  "escalation": {},\n'
            printf '  "small_claims": {},\n'
            printf '  "phase": 0,\n'
            printf '  "next_action": "Complete Phase 0 classification (dispute_type, role, state, counterparty, amount, key_dates, problem statement)."\n'
            printf '}\n'
        } >"$CASE_JSON"
        printf 'wrote: %s (via here-doc fallback)\n' "$CASE_JSON" >&2
    fi
fi

# ---- summary ----------------------------------------------------------------
printf '\nCase workspace ready at: %s\n' "$CASE_DIR"
printf '  folders : exhibits/ letters/ complaints/ small-claims/\n'
printf '  files   : case.json chronology.md tracker.md exhibits/EXHIBIT-INDEX.md\n'
printf '  next    : Phase 0 classification, then deadline_calc.py at Phase 2\n'
