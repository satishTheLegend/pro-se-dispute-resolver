#!/usr/bin/env python3
# =============================================================================
# deadline_calc.py - deterministic deadline / SOL window calculator
# pro-se-dispute-resolver | Phase 2 (Deadline / SOL Computation)
#
# PURPOSE
#   Compute consumer-dispute deadline windows deterministically so NO date is
#   ever asserted from memory. Federal day-count windows (FCBA 60d, Reg E 60d,
#   FDCPA 30d, FCRA 30->45d) are computed precisely with datetime. State-specific
#   items (security-deposit return deadline, suit statute of limitations) are
#   NEVER fabricated: the script returns a typical RANGE plus a lookup procedure
#   and marks verify:true. Every result carries rule + assumptions + VERIFY flag.
#
# USAGE
#   python3 deadline_calc.py --type chargeback-credit --statement-date 2026-01-02
#   python3 deadline_calc.py --type fdcpa --first-contact-date 2026-06-10
#   python3 deadline_calc.py --type fcra --event-date 2026-04-01
#   python3 deadline_calc.py --type deposit --state CA --event-date 2026-05-01
#   python3 deadline_calc.py --type sol --state CA --claim-type written-contract \
#       --event-date 2026-05-01
#   python3 deadline_calc.py --case ./case/case.json --type fdcpa --write
#
# FLAGS
#   --type {deposit,chargeback-credit,chargeback-debit,fdcpa,fcra,sol}  (required)
#   --event-date YYYY-MM-DD          trigger event (per the deadline catalog)
#   --statement-date YYYY-MM-DD      for chargeback-* (statement transmittal date)
#   --first-contact-date YYYY-MM-DD  for fdcpa (date written notice RECEIVED)
#   --state XX                       for deposit/sol lookup string (2-letter)
#   --claim-type {written-contract,oral-contract,tort,udap,warranty}  for sol
#   --case PATH                      read missing inputs from case.json
#   --write                          write result into case.json.deadlines[]
#   --format {json,text,both}        output format (default: both)
#
# OUTPUT
#   One result object per invocation with: name, trigger_date, rule_applied,
#   computed_date_or_range, federal_or_state, assumptions[], verify(true),
#   source_to_confirm. Federal items emit a single ISO date; state items emit a
#   range string or "LOOKUP REQUIRED".
#
# CONSTRAINTS
#   Python 3 stdlib only (argparse, datetime, json, sys). No third-party libs,
#   no network, no secrets, no clock-time dependence (dates come from inputs).
#   --write is the ONLY mutation and it never clobbers fields it does not own.
# =============================================================================

import argparse
import datetime
import json
import sys


# --- date helpers ------------------------------------------------------------

def parse_iso(label, value):
    """Parse a strict YYYY-MM-DD date or exit with a clear error."""
    try:
        return datetime.date.fromisoformat(value)
    except (ValueError, TypeError):
        sys.stderr.write(
            "ERROR: %s must be a valid date in YYYY-MM-DD format (got %r)\n"
            % (label, value)
        )
        sys.exit(2)


def add_days(d, n):
    return d + datetime.timedelta(days=n)


# --- per-type computation ----------------------------------------------------

def compute_chargeback_credit(args):
    stmt = require_date(args, "statement_date", "--statement-date",
                        "chargeback-credit")
    due = add_days(stmt, 60)
    return {
        "name": "FCBA credit-card billing-error window",
        "trigger_date": stmt.isoformat(),
        "rule_applied": ("statement_date + 60 calendar days "
                         "(15 U.S.C. § 1666 / Reg Z 12 C.F.R. § 1026.13)"),
        "computed_date_or_range": due.isoformat(),
        "federal_or_state": "federal",
        "assumptions": [
            "Statement date is the transmittal date of the first statement "
            "showing the error",
            "Calendar days, not business days",
            "Notice must REACH the issuer by this date, not merely be postmarked",
            "60 days runs from the STATEMENT, not from the charge date",
        ],
        "verify": True,
        "source_to_confirm": ("Your cardholder agreement and the statement's "
                              "closing/transmittal date"),
    }


def compute_chargeback_debit(args):
    stmt = require_date(args, "statement_date", "--statement-date",
                        "chargeback-debit")
    due = add_days(stmt, 60)
    return {
        "name": "Reg E debit/EFT error-notice window",
        "trigger_date": stmt.isoformat(),
        "rule_applied": ("statement_date + 60 calendar days "
                         "(EFTA 15 U.S.C. § 1693f / Reg E 12 C.F.R. § 1005.6, .11)"),
        "computed_date_or_range": due.isoformat(),
        "federal_or_state": "federal",
        "assumptions": [
            "Statement date is the transmittal of the first statement showing "
            "the unauthorized/erroneous EFT",
            "Calendar days, not business days",
            "Liability tiers apply: reporting within 2 business days caps "
            "liability at $50; after 2 business days but within 60 days caps at "
            "$500; after 60 days liability for later transfers can be unlimited",
            "Bank must resolve within 10 business days of receiving notice "
            "(extendable to 45 days if it provisionally credits you)",
        ],
        "verify": True,
        "source_to_confirm": ("Your deposit-account agreement and the "
                              "statement's transmittal date; report ASAP — debit "
                              "fraud is more time-sensitive than credit"),
    }


def compute_fdcpa(args):
    first = require_date(args, "first_contact_date", "--first-contact-date",
                         "fdcpa")
    due = add_days(first, 30)
    return {
        "name": "FDCPA debt-validation window",
        "trigger_date": first.isoformat(),
        "rule_applied": ("first_written_contact_received + 30 calendar days "
                         "(15 U.S.C. § 1692g)"),
        "computed_date_or_range": due.isoformat(),
        "federal_or_state": "federal",
        "assumptions": [
            "Clock starts at RECEIPT of the collector's first written "
            "communication (or the validation notice due within 5 days of first "
            "contact) — a phone call alone does not start it",
            "Calendar days, not business days",
            "A timely written dispute forces the collector to CEASE collection "
            "until it validates the debt",
            "Disputing after 30 days is still your right but loses the automatic "
            "cease-collection leverage",
        ],
        "verify": True,
        "source_to_confirm": ("The postmark/receipt date of the collector's "
                              "first written notice (keep the envelope)"),
    }


def compute_fcra(args):
    ev = require_date(args, "event_date", "--event-date", "fcra")
    due30 = add_days(ev, 30)
    due45 = add_days(ev, 45)
    return {
        "name": "FCRA reinvestigation window",
        "trigger_date": ev.isoformat(),
        "rule_applied": ("bureau_receives_dispute + 30 calendar days, extended "
                         "to 45 days if you supply additional relevant info "
                         "during the 30-day window "
                         "(15 U.S.C. § 1681i(a); furnisher duty § 1681s-2(b))"),
        "computed_date_or_range": due30.isoformat(),
        "federal_or_state": "federal",
        "assumptions": [
            "Clock starts when the credit bureau (CRA) RECEIVES your dispute",
            "Calendar days, not business days",
            "The 45-day extension is conditional on you adding relevant info "
            "during the original 30-day period — extended date would be "
            + due45.isoformat(),
            "Dispute with BOTH the bureau AND the furnisher; both must "
            "reinvestigate within this window",
        ],
        "verify": True,
        "source_to_confirm": ("Your delivery confirmation / certified-mail "
                              "receipt showing when the bureau received the "
                              "dispute; 45-day extended date is "
                              + due45.isoformat()),
    }


# State-specific items: NEVER fabricate a number. Range + lookup only.

def compute_deposit(args):
    state = args.state.upper() if args.state else "[STATE]"
    trigger = args.event_date or None
    return {
        "name": "Security-deposit return / itemization deadline",
        "trigger_date": (trigger or "tenancy-end (state defines the event)"),
        "rule_applied": ("STATE-SPECIFIC day count from end of tenancy — "
                         "LOOKUP REQUIRED, never asserted"),
        "computed_date_or_range": "LOOKUP REQUIRED (typical range 14-60 days; "
                                  "many states cluster near 21 or 30 days)",
        "federal_or_state": "state",
        "assumptions": [
            "The event that starts the clock is itself state-specific (end of "
            "lease term vs. surrender of possession vs. return of keys vs. "
            "tenant providing a forwarding address) — do not assume",
            "Some states impose a penalty multiplier (e.g., 2x or 3x) for a "
            "bad-faith missed deadline — also state-specific",
            "Your lease may set tighter terms but generally cannot waive the "
            "statutory floor",
        ],
        "verify": True,
        "source_to_confirm": (
            "LOOKUP PROCEDURE for %s: "
            "(1) Search '%s security deposit return statute' and prefer the "
            "official state legislature/code site (.gov), not a blog. "
            "(2) Find the statute section (landlord-tenant or civil/property "
            "code); note the number of days, what event starts the count, "
            "whether an itemized statement is required, and any penalty "
            "multiplier. "
            "(3) Cross-check your lease. "
            "(4) Record the statute citation and URL in case.json and on the "
            "demand letter." % (state, state)
        ),
    }


SOL_RANGES = {
    "written-contract": "commonly 3-10 years",
    "oral-contract": "commonly 2-6 years",
    "tort": "commonly 1-6 years",
    "udap": "often its own period, commonly 2-6 years",
    "warranty": "UCC default 4 years from tender (§ 2-725); Mag-Moss borrows "
                "state SOL — state variation applies",
}


def compute_sol(args):
    state = args.state.upper() if args.state else "[STATE]"
    claim = args.claim_type or "written-contract"
    rng = SOL_RANGES.get(claim, "STATE-SPECIFIC, claim-type-specific")
    accrual = args.event_date or "date of breach/injury (accrual)"
    return {
        "name": "Statute of limitations for the underlying suit (%s)" % claim,
        "trigger_date": accrual,
        "rule_applied": ("STATE-SPECIFIC and claim-type-specific from accrual — "
                         "LOOKUP REQUIRED, RANGE ONLY, never asserted as a date"),
        "computed_date_or_range": "RANGE ONLY: %s — VERIFY against %s code" % (
            rng, state),
        "federal_or_state": "state",
        "assumptions": [
            "Highest-liability number: if the SOL has run, a valid claim is "
            "permanently barred",
            "Accrual is usually the date of breach or injury, but discovery "
            "rules and tolling can move it — confirm",
            "If your facts fit more than one claim type, note ALL applicable "
            "periods; the shortest one that bars your strongest theory binds",
            "If the SOL is close or possibly expired, this is an "
            "attorney-escalation trigger — do not gamble",
        ],
        "verify": True,
        "source_to_confirm": (
            "LOOKUP PROCEDURE for %s: "
            "(1) Search '%s statute of limitations %s' on the official state "
            "code site. "
            "(2) Identify the accrual date (when the clock started). "
            "(3) Note ALL applicable claim-type periods. "
            "(4) If close or expired, route to an attorney — see "
            "references/not-legal-advice-and-escalation.md." % (
                state, state, claim)
        ),
    }


COMPUTERS = {
    "chargeback-credit": compute_chargeback_credit,
    "chargeback-debit": compute_chargeback_debit,
    "fdcpa": compute_fdcpa,
    "fcra": compute_fcra,
    "deposit": compute_deposit,
    "sol": compute_sol,
}


# --- input resolution (flags, then case.json fallback) -----------------------

def require_date(args, attr, flag, dtype):
    value = getattr(args, attr, None)
    if not value:
        sys.stderr.write(
            "ERROR: --type %s requires %s (or a value in case.json)\n"
            % (dtype, flag)
        )
        sys.exit(2)
    return parse_iso(flag, value)


def load_case(path):
    try:
        with open(path, "r", encoding="utf-8") as fh:
            return json.load(fh)
    except FileNotFoundError:
        sys.stderr.write("ERROR: --case file not found: %s\n" % path)
        sys.exit(2)
    except (ValueError, OSError) as exc:
        sys.stderr.write("ERROR: could not read case.json (%s): %s\n"
                         % (path, exc))
        sys.exit(2)


def backfill_from_case(args, case):
    """Fill missing date/state inputs from case.json without overriding flags.

    key_dates may be a list of {label, date} objects or a dict; we pull a few
    well-known keys by best effort. Flags always win over case values.
    """
    if not args.state and case.get("state"):
        args.state = case.get("state")

    kd = case.get("key_dates")
    lookup = {}
    if isinstance(kd, dict):
        lookup = {str(k): str(v) for k, v in kd.items()}
    elif isinstance(kd, list):
        for item in kd:
            if isinstance(item, dict):
                label = item.get("label") or item.get("name")
                date = item.get("date") or item.get("value")
                if label and date:
                    lookup[str(label)] = str(date)

    def pick(*names):
        for n in names:
            if n in lookup:
                return lookup[n]
        return None

    if not args.statement_date:
        args.statement_date = pick("statement_date", "statement-date",
                                   "statement")
    if not args.first_contact_date:
        args.first_contact_date = pick("first_contact_date",
                                       "first-contact-date", "first_contact")
    if not args.event_date:
        args.event_date = pick("event_date", "event-date", "event",
                               "tenancy_end", "accrual", "breach")


def write_to_case(path, case, result):
    """Append/replace the result in case.json.deadlines[] by name. Only this
    array and `phase`/`next_action` hints are touched; nothing else is mutated.
    """
    deadlines = case.get("deadlines")
    if not isinstance(deadlines, list):
        deadlines = []
    replaced = False
    for i, existing in enumerate(deadlines):
        if isinstance(existing, dict) and existing.get("name") == result["name"]:
            deadlines[i] = result
            replaced = True
            break
    if not replaced:
        deadlines.append(result)
    case["deadlines"] = deadlines
    try:
        with open(path, "w", encoding="utf-8") as fh:
            json.dump(case, fh, indent=2, ensure_ascii=False)
            fh.write("\n")
    except OSError as exc:
        sys.stderr.write("ERROR: could not write case.json (%s): %s\n"
                         % (path, exc))
        sys.exit(2)
    return "replaced" if replaced else "appended"


# --- rendering ---------------------------------------------------------------

def render_text(result):
    lines = []
    lines.append("DEADLINE: %s" % result["name"])
    lines.append("  Trigger date:  %s" % result["trigger_date"])
    lines.append("  Rule applied:  %s" % result["rule_applied"])
    lines.append("  Computed:      %s" % result["computed_date_or_range"])
    lines.append("  Scope:         %s" % result["federal_or_state"])
    lines.append("  Assumptions:")
    for a in result["assumptions"]:
        lines.append("    - %s" % a)
    lines.append("  VERIFY:        %s (verify=%s)"
                 % (result["source_to_confirm"], str(result["verify"]).lower()))
    return "\n".join(lines)


# --- main --------------------------------------------------------------------

def build_parser():
    p = argparse.ArgumentParser(
        description="Deterministically compute consumer-dispute deadline / SOL "
                    "windows. Federal windows are computed precisely; state "
                    "items return a range + lookup procedure (never fabricated).",
    )
    p.add_argument("--type", required=True, choices=sorted(COMPUTERS.keys()),
                   help="Which deadline to compute")
    p.add_argument("--event-date", dest="event_date",
                   help="Trigger event date YYYY-MM-DD (per deadline catalog)")
    p.add_argument("--statement-date", dest="statement_date",
                   help="Statement transmittal date YYYY-MM-DD (chargeback-*)")
    p.add_argument("--first-contact-date", dest="first_contact_date",
                   help="Date written collector notice RECEIVED YYYY-MM-DD "
                        "(fdcpa)")
    p.add_argument("--state", help="Two-letter state code (deposit/sol lookup)")
    p.add_argument("--claim-type", dest="claim_type",
                   choices=sorted(SOL_RANGES.keys()),
                   help="Claim type for sol")
    p.add_argument("--case", dest="case_path",
                   help="Path to case.json to backfill inputs and/or write to")
    p.add_argument("--write", action="store_true",
                   help="Write result into case.json.deadlines[] (requires "
                        "--case)")
    p.add_argument("--format", choices=["json", "text", "both"], default="both",
                   help="Output format (default: both)")
    return p


def main(argv=None):
    args = build_parser().parse_args(argv)

    if args.write and not args.case_path:
        sys.stderr.write("ERROR: --write requires --case PATH\n")
        sys.exit(2)

    case = None
    if args.case_path:
        case = load_case(args.case_path)
        backfill_from_case(args, case)

    result = COMPUTERS[args.type](args)

    if args.write:
        action = write_to_case(args.case_path, case, result)
        sys.stderr.write("case.json: %s deadline %r\n"
                         % (action, result["name"]))

    if args.format in ("text", "both"):
        sys.stdout.write(render_text(result) + "\n")
    if args.format == "both":
        sys.stdout.write("\n")
    if args.format in ("json", "both"):
        sys.stdout.write(json.dumps(result, indent=2, ensure_ascii=False) + "\n")

    return 0


if __name__ == "__main__":
    sys.exit(main())
