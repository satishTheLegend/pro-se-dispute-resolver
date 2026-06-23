> **NOT LEGAL ADVICE.** This skill is a pro-se PREP and ORGANIZER, not a lawyer.
> It does not practice law, does not guarantee outcomes, and does not file
> anything for you. Every deadline below is presented with the rule applied and
> the assumptions made, and every state-specific or suit-related date carries a
> **`VERIFY`** flag. You must confirm each date against your state's statute, the
> court's local rules, and the entity's contract/terms BEFORE you rely on it. A
> blown deadline can permanently destroy a claim — treat every date as
> provisional until you have confirmed it from an official source.

# Statute of Limitations & Deadlines

**Load this reference at Phase 2 (Deadline / SOL Computation).** It is the
highest-liability reference in the skill, because one wrong limitations date can
bar a valid claim forever. The governing design rule (from the golden rules) is:
**never assert a deadline or SOL date as legal fact.** Compute it with
`scripts/deadline_calc.py`, present the rule and the assumptions, attach a
`VERIFY` flag, and write the result to `case.json.deadlines[]` so it is auditable.

This file gives you:

1. The two categories of deadline and why the difference matters.
2. A deadline catalog with a decision table (every windowed action).
3. The federal windows you CAN compute precisely (uniform nationwide).
4. The state-specific windows you CANNOT assert (deposit return, SOL) and the
   lookup procedure to find them.
5. The `deadline_calc.py` input/output contract and how it maps to these rules.
6. The verification protocol (what to print with every date).
7. Worked examples, end to end.
8. Edge cases (tolling, weekends/holidays, mailbox rule, re-aging, partial
   payment restarting the clock).

---

## 1. Two categories of deadline — never conflate them

There are two fundamentally different kinds of deadline in a consumer dispute,
and treating one like the other is a classic pro-se error.

| | **Action / procedural windows** | **Statute of limitations (SOL)** |
| --- | --- | --- |
| **What it governs** | A specific right that exists only if you act in time (dispute a charge, request validation, dispute a credit item) | Whether you can SUE on the underlying wrong at all |
| **Where it lives** | Mostly **federal** statute/regulation — uniform in all 50 states | Almost always **state** law — varies widely by state AND by claim type |
| **Effect of missing it** | You lose that particular protected right, but other remedies may remain (you can still chargeback-fail and then sue, etc.) | The defendant can move to dismiss; a valid claim is permanently barred |
| **Can the skill compute it?** | YES, precisely — these are fixed day-counts from a trigger event | NO — present a RANGE and a lookup procedure, never a single asserted date |
| **Confidence** | High (federal, fixed) | LOW until verified against the state statute |

**Rule of thumb:** the skill computes action/procedural windows itself and labels
them high-confidence (still with a confirm-against-your-contract note). For SOL,
the skill produces a *range* plus a *lookup procedure* and marks it `VERIFY:true`
in bold. It never picks a single SOL date for the user.

---

## 2. Deadline catalog & decision table

Every windowed action a consumer dispute can require. The "Rule" column is the
day-count the skill applies; "Tier" is federal (computable) vs state (lookup).

| Deadline name | Trigger event (the clock starts at…) | Rule applied | Tier | Confidence / VERIFY |
| --- | --- | --- | --- | --- |
| **FCBA billing-error window** (credit card) | The **postmark/date of the FIRST periodic statement** showing the error | Written notice must REACH the issuer within **60 calendar days** | Federal — `15 U.S.C. § 1666` / Reg Z `12 C.F.R. § 1026.13` | High. Confirm the statement date on the statement itself. |
| **Reg E error-notice window** (debit/ACH/EFT) | The transmittal of the **first statement** showing the unauthorized/erroneous EFT | Notify the bank within **60 calendar days** of statement transmittal | Federal — EFTA `15 U.S.C. § 1693f` / Reg E `12 C.F.R. § 1005.6, .11` | High. Note liability tiers below (§4). |
| **Reg E bank investigation period** | The date the bank RECEIVES your notice of error | Bank must resolve within **10 business days** (extendable to **45 calendar days** if it provisionally credits you; **20/90** for new accounts, POS, foreign) | Federal — `12 C.F.R. § 1005.11(c)` | High. |
| **FDCPA debt-validation window** | The date you **receive** the collector's first written communication (or the validation notice within 5 days of first contact) | You may dispute / request validation in writing within **30 calendar days**; timely dispute forces the collector to **cease collection until it validates** | Federal — `15 U.S.C. § 1692g` | High. Disputing after 30 days is still allowed but loses the automatic cease-collection leverage. |
| **FCRA reinvestigation period (consumer-initiated dispute)** | The date the **credit bureau (CRA) receives** your dispute | CRA must reinvestigate within **30 calendar days** (extended to **45 days** if you supply additional relevant info during the 30-day window) | Federal — `15 U.S.C. § 1681i(a)` | High. The 45-day extension is conditional; see §4. |
| **FCRA furnisher investigation period** | The date the furnisher receives the dispute forwarded by the CRA | Furnisher must investigate and report back to the CRA within the same **30/45-day** reinvestigation window | Federal — `15 U.S.C. § 1681s-2(b)` | High. |
| **Security-deposit return / itemization deadline** | The date the tenancy **ends** (lease term ends, possession surrendered, or keys returned — state defines which) | **STATE-SPECIFIC day count** (commonly 14–60 days; many states ~21 or ~30). **LOOKUP REQUIRED.** | **State** | **VERIFY — never asserted.** See §5. |
| **Statute of limitations — written contract** | The date of **breach / accrual** (often when payment was due and not made, or the wrong occurred) | **STATE-SPECIFIC, claim-type-specific.** Written contracts commonly 3–10 years. **LOOKUP REQUIRED.** | **State** | **VERIFY — range only.** See §5. |
| **Statute of limitations — oral contract** | Date of breach / accrual | **STATE-SPECIFIC, commonly 2–6 years.** LOOKUP REQUIRED. | **State** | **VERIFY — range only.** |
| **Statute of limitations — tort / consumer-protection (e.g., state UDAP)** | Date of injury / discovery | **STATE-SPECIFIC, commonly 1–6 years; some UDAP statutes have their own period.** LOOKUP REQUIRED. | **State** | **VERIFY — range only.** |
| **FDCPA private-suit SOL** | The date of the **FDCPA violation** | Suit must be filed within **1 year** of the violation | Federal — `15 U.S.C. § 1692k(d)` | Medium-high. Confirm the violation date; courts differ on accrual. |
| **FCRA private-suit SOL** | The **earlier** of: (a) **2 years** from discovery of the violation, or (b) **5 years** from the violation | 2-years-from-discovery / 5-year outer cap | Federal — `15 U.S.C. § 1681p` | Medium. Discovery date is fact-dependent. |
| **EFTA private-suit SOL** | The date of the EFTA violation | **1 year** from the violation | Federal — `15 U.S.C. § 1693m(g)` | Medium-high. |
| **Magnuson-Moss / UCC warranty suit SOL** | Tender of delivery (UCC default) or breach | UCC default **4 years** from tender (`§ 2-725`); Mag-Moss borrows state SOL. **State variation — LOOKUP.** | Mixed | **VERIFY — range only.** |

> **Order-of-operations reminder:** these windows interact. For a duplicate
> credit-card charge you generally use the **FCBA billing-error window FIRST**
> (chargeback) and keep the much-longer suit SOL in reserve. For a debt you
> **validate within 30 days (FDCPA) BEFORE** worrying about the suit SOL. Getting
> this order right is the #1 pro-se failure mode — see `forum-selection.md`.

---

## 3. Federal windows you CAN compute precisely

These are fixed day-counts from a trigger event, uniform in all 50 states. The
skill computes them with `deadline_calc.py` and labels them high-confidence
(still with a "confirm the trigger date" note, because the *input* date is what
goes wrong most often).

### 3.1 FCBA credit-card billing-error window — 60 days

- **Statute:** Fair Credit Billing Act, `15 U.S.C. § 1666`; Regulation Z,
  `12 C.F.R. § 1026.13`.
- **Counts from:** the date the issuer **transmitted the first periodic
  statement** on which the error appeared (NOT the transaction date, NOT the date
  you noticed it).
- **Computation:** `statement_date + 60 calendar days`. Your written billing-error
  notice must **reach the issuer** by that date.
- **What it buys you:** the issuer must acknowledge within 30 days and resolve
  within **two billing cycles (max 90 days)**; you may withhold payment on the
  disputed amount; the issuer may not report it delinquent during the dispute.
- **Common trap:** people count 60 days from the *charge*. It is 60 days from the
  *statement*. If the charge posted 2025-12-20 and the statement closed
  2026-01-02, the clock starts 2026-01-02.

### 3.2 Reg E debit/EFT error-notice window — 60 days + liability tiers

- **Statute:** EFTA, `15 U.S.C. § 1693f`; Regulation E, `12 C.F.R. § 1005.6`
  (liability) and `§ 1005.11` (error resolution).
- **Counts from:** transmittal of the **first statement** showing the
  unauthorized EFT or error.
- **Notice window:** 60 calendar days from statement transmittal to report.
- **Liability tiers for UNAUTHORIZED transfers (debit card / EFT):**
  - Report within **2 business days** of learning of loss/theft → liability
    capped at **$50**.
  - Report after 2 business days but within 60 days of statement → liability
    capped at **$500**.
  - Report **after 60 days** → potentially **unlimited** liability for transfers
    after the 60-day mark. This is why debit fraud is more time-sensitive than
    credit-card fraud.
- **Bank's clock:** must investigate within **10 business days** of your notice
  (or provisionally credit you and take up to **45 calendar days**; **20/90** for
  new accounts, point-of-sale, or foreign-initiated transfers).

### 3.3 FDCPA debt-validation window — 30 days

- **Statute:** Fair Debt Collection Practices Act, `15 U.S.C. § 1692g`.
- **Counts from:** the date you **receive** the collector's written validation
  notice (which must be sent within 5 days of first contact).
- **Computation:** `first_written_contact_received + 30 calendar days`.
- **What it buys you:** if you dispute IN WRITING within the 30 days, the
  collector **must cease all collection** until it mails you verification of the
  debt. This is the single highest-leverage move in a debt dispute.
- **Trap:** the 30-day clock is from RECEIPT, and a phone call alone does not
  start it — the written notice does. Disputing after 30 days is still your right
  but loses the automatic cease-collection effect.

### 3.4 FCRA reinvestigation window — 30 days (→ 45)

- **Statute:** `15 U.S.C. § 1681i(a)` (CRA duty); `§ 1681s-2(b)` (furnisher duty).
- **Counts from:** the date the **credit bureau receives** your dispute.
- **Computation:** `cra_receipt + 30 calendar days`, extended to **45** only if
  you provide additional relevant information during the original 30-day period.
- **What it buys you:** the bureau must reinvestigate; if the item can't be
  verified it must be **deleted or corrected**, and you get a free updated report.
  Dispute with BOTH the bureau AND the furnisher (see `dispute-type-playbooks.md`).
- **Trap:** "reinvestigation" must be a real investigation, not a rubber-stamp
  "verified." Keep the dispute date stamped (certified mail / online confirmation)
  so you can prove the clock started.

---

## 4. State-specific windows you CANNOT assert — lookup procedure

For these, the skill **never prints a single number as fact.** It prints a
typical range, marks it `VERIFY:true`, and gives the lookup procedure. This is the
UPL guardrail: a wrong state SOL date is the exact harm the design must prevent.

### 4.1 Security-deposit return deadline

- **Why it's state-specific:** every state sets its own deadline for the landlord
  to return the deposit and/or provide an itemized statement of deductions.
  Typical range: **14 to 60 days** after tenancy ends; many cluster around 21 or
  30 days. Some states impose a **penalty multiplier** (e.g., 2x or 3x the
  deposit) if the landlord misses the deadline in bad faith — also state-specific.
- **What the clock counts from is itself state-specific:** end of lease term vs.
  surrender of possession vs. return of keys vs. tenant providing a forwarding
  address. Do not assume.
- **Lookup procedure (give this to the user verbatim):**
  1. Search: `"[STATE] security deposit return statute"` and prefer the official
     state legislature/code site (e.g., a `.gov` or official `legislature.[state]`
     domain), not a blog.
  2. Find the specific statute section (commonly in the state's landlord-tenant
     or civil/property code). Note: the **number of days**, what event starts the
     count, whether an **itemized statement** is required, and any **penalty
     multiplier**.
  3. Cross-check against your **lease**, which may set tighter terms (it cannot
     waive the statutory floor in most states).
  4. Record the statute citation and URL in `case.json` and on the demand letter
     so the deadline is grounded, not assumed.

### 4.2 Statute of limitations for the underlying suit

- **Why it's the highest-liability number:** if it has run, a valid claim is
  permanently barred. It varies by **state** AND by **claim type** (written
  contract vs. oral contract vs. tort vs. state consumer-protection/UDAP).
- **Typical ranges (NOT to be presented as your state's value):**
  - Written contract: commonly **3–10 years**.
  - Oral contract: commonly **2–6 years**.
  - Tort / personal property: commonly **1–6 years**.
  - State UDAP/consumer-protection: often its own period, commonly **2–6 years**.
- **Lookup procedure:**
  1. Search: `"[STATE] statute of limitations [claim type]"` on the official
     state code site.
  2. Identify the **accrual date** (when the clock started) — usually the date of
     breach or injury, but **discovery rules** and **tolling** can move it (§7).
  3. If your facts could fit more than one claim type (e.g., a defective product
     could be contract OR warranty OR UDAP), note ALL applicable periods; the
     shortest one that bars your strongest theory is the binding constraint.
  4. If the SOL is close or possibly expired, this is an **attorney-escalation
     trigger** — route to `not-legal-advice-and-escalation.md`. Do not gamble.

> **Never** output a sentence like "In your state the SOL is 4 years." Output:
> "Written-contract SOL is commonly **3–10 years**; **VERIFY** the exact period
> for [STATE] at its official code site before relying on any filing date.
> Accrual likely began [date] (breach), but confirm — discovery/tolling can
> change it."

---

## 5. `deadline_calc.py` — input/output contract

The script is the deterministic engine. The skill calls it; it never eyeballs a
date. Stdlib only (`argparse`, `datetime`, `json`, `sys`) — no network, no
secrets.

### 5.1 Inputs

```
python3 scripts/deadline_calc.py \
  --type {deposit,chargeback-credit,chargeback-debit,fdcpa,fcra,sol} \
  --event-date YYYY-MM-DD            # the trigger event (see catalog "counts from")
  [--state XX]                       # required for deposit/sol to emit the right lookup string
  [--statement-date YYYY-MM-DD]      # for chargeback-* (the statement date)
  [--first-contact-date YYYY-MM-DD]  # for fdcpa (date written notice received)
  [--claim-type {written-contract,oral-contract,tort,udap,warranty}]  # for sol
  [--case PATH]                      # read inputs from case.json instead of flags
  [--write]                          # write results into case.json.deadlines[]
```

| `--type` | What it computes | Date math |
| --- | --- | --- |
| `chargeback-credit` | FCBA 60-day billing-error window | `statement-date + 60d` |
| `chargeback-debit` | Reg E 60-day notice window + investigation period note | `statement-date + 60d` |
| `fdcpa` | 30-day validation window | `first-contact-date + 30d` |
| `fcra` | 30-day (→45) reinvestigation window | `event-date + 30d`; emits 45d note |
| `deposit` | State deposit deadline — **range + LOOKUP** | no fixed math; returns range + lookup string keyed to `--state` |
| `sol` | Suit SOL — **range + LOOKUP** | no fixed math; returns range by `--claim-type` + lookup string |

### 5.2 Output (one object per deadline)

```json
{
  "name": "FCBA billing-error window",
  "trigger_date": "2026-01-02",
  "rule_applied": "statement_date + 60 calendar days (15 U.S.C. § 1666 / Reg Z 12 C.F.R. § 1026.13)",
  "computed_date_or_range": "2026-03-03",
  "federal_or_state": "federal",
  "assumptions": [
    "Statement date is the transmittal date of the first statement showing the error",
    "Calendar days, not business days",
    "Notice must REACH the issuer by this date, not merely be postmarked"
  ],
  "verify": true,
  "source_to_confirm": "Your cardholder agreement and the statement's closing date"
}
```

- **Federal items:** `computed_date_or_range` is a single ISO date; `verify` is
  still `true` (the user must confirm the *input* date and the contract).
- **State items (`deposit`, `sol`):** `computed_date_or_range` is a **range string
  or `"LOOKUP REQUIRED"`**, `federal_or_state` is `"state"`, and
  `source_to_confirm` contains the lookup procedure. The script never fabricates a
  state-specific number.

### 5.3 Determinism & gate contract

- Same inputs → same outputs, always. No clock-time dependence except where the
  user explicitly passes "today" as a date.
- With `--write`, results append/replace into `case.json.deadlines[]`. **Phase 2's
  exit gate** requires every entry to carry `name`, `computed_date_or_range`,
  `rule_applied`, `assumptions`, `verify:true`, and `source_to_confirm`. The skill
  does not advance to Phase 3 until those fields exist for every relevant deadline.

---

## 6. Verification protocol — what to print with EVERY date

This is mandatory. No date is ever output bare. Every deadline the skill surfaces
to the user must carry all five elements:

1. **The name** of the deadline and which action it gates.
2. **The rule applied** (the day-count) WITH the statute/regulation citation for
   federal items, or "STATE-SPECIFIC — LOOKUP" for state items.
3. **The trigger date** and the **assumptions** (calendar vs. business days; which
   event started the clock; receipt vs. postmark).
4. **The `VERIFY` flag** in bold, naming the source to confirm against (the
   contract/cardholder agreement, the state statute, the court's local rules).
5. **What happens if missed** (lose the protected right; claim barred) so the user
   understands the stakes.

**Template the skill should follow when reporting a deadline:**

```
DEADLINE: FDCPA debt-validation window
  Action it gates: dispute the debt in writing to force cease-collection
  Rule applied:    first written contact received + 30 calendar days
                   (15 U.S.C. § 1692g)
  Trigger date:    2026-06-10 (date you RECEIVED the collector's letter)
  Computed:        2026-07-10
  Assumptions:     calendar days; clock starts at RECEIPT of the written notice
  VERIFY:          confirm the receipt date (keep the envelope/postmark);
                   federal rule, uniform nationwide
  If missed:       you keep the right to dispute, but lose the automatic
                   cease-collection leverage the timely dispute would trigger
```

---

## 7. Edge cases that move the clock

These are the things that quietly destroy pro-se cases. Surface any that apply and
flag for attorney review if the analysis is non-trivial.

- **Weekends & holidays.** Many courts roll a filing deadline that lands on a
  weekend/holiday to the next business day; the FEDERAL notice windows above are
  calendar-day counts and do NOT automatically roll. Do not assume a roll —
  `VERIFY` against the specific court's local rules for any *filing* deadline.
- **Mailbox rule vs. receipt.** Some deadlines require the notice to be *received*
  (FCBA: reach the issuer); some courts treat a court filing as timely when
  *mailed*. These are opposite rules. Default to the stricter (receipt) and send
  early via certified mail with return receipt to prove the date.
- **Discovery rule (delays accrual).** For some claims the SOL clock starts when
  the harm was or reasonably should have been *discovered*, not when it occurred
  (common with hidden defects or fraud). This can extend the window — but it is
  fact-specific and state-specific. `VERIFY`; do not assume it applies.
- **Tolling (pauses the clock).** Minority, mental incapacity, the defendant
  leaving the state, fraudulent concealment, or a pending bankruptcy stay can
  pause an SOL. Complex; an attorney-escalation trigger if the case may depend on
  it.
- **Partial payment / written acknowledgment can RESTART a contract SOL.** In many
  states, making a payment on a debt or acknowledging it in writing **restarts**
  the limitations clock from zero. This is a trap in debt-collection cases:
  **never make a "good-faith" partial payment on a time-barred debt without
  understanding this** — it can revive a dead claim against you. Flag loudly in
  any debt scenario.
- **Re-aging of credit-report items (FCRA).** A delinquency generally must drop
  off your report **7 years** from the original delinquency date; a collector
  cannot lawfully "re-age" it by resetting that date when it buys the debt. If a
  date appears reset, that itself may be an FCRA dispute. `VERIFY` the original
  delinquency date on the report.
- **Time-barred ≠ uncollectible-by-letter.** An SOL that has run bars a *lawsuit*,
  but a collector may still ask you to pay and may still report (within the FCRA
  7-year window). Knowing the SOL has run is leverage for a dispute, not a license
  to ignore the debt entirely.

---

## 8. Worked examples (end to end)

### Example A — Duplicate credit-card charge (FCBA)

- Facts: Charged twice for the same hotel. The duplicate first appeared on the
  statement that **closed 2026-05-01**.
- Compute: `chargeback-credit`, statement-date `2026-05-01`.
- `2026-05-01 + 60 days = 2026-06-30`.
- Output to user:
  > **FCBA billing-error window: your written dispute must REACH the card issuer
  > by 2026-06-30** (statement date 2026-05-01 + 60 calendar days,
  > `15 U.S.C. § 1666` / Reg Z). Send certified mail, return receipt, to the
  > issuer's *billing inquiries* address (NOT the payment address).
  > **VERIFY** the statement closing date on the statement itself and the dispute
  > address in your cardholder agreement. If you miss this window you lose the
  > FCBA billing-error protections, though other remedies may remain.

### Example B — Debt collector, "not my debt" (FDCPA)

- Facts: First collection letter **received 2026-06-10** about a $600 debt the user
  doesn't recognize.
- Compute: `fdcpa`, first-contact-date `2026-06-10`.
- `2026-06-10 + 30 days = 2026-07-10`.
- Output to user:
  > **FDCPA validation window: dispute in writing so it REACHES the collector by
  > 2026-07-10** (receipt 2026-06-10 + 30 calendar days, `15 U.S.C. § 1692g`).
  > A timely written dispute forces the collector to **cease collection until it
  > validates** the debt. **VERIFY** the receipt date — keep the envelope. Do NOT
  > make any payment or admission before you have validation; a partial payment can
  > restart the suit SOL against you in many states. Federal rule, uniform
  > nationwide.

### Example C — Withheld security deposit (state SOL + deposit deadline)

- Facts: Tenant moved out (possession surrendered) **2026-05-12** in a given state;
  landlord hasn't returned the $1,800 deposit.
- Compute: `deposit` and `sol` (claim-type `written-contract` if a written lease).
- Output to user (note: NO asserted state number):
  > **Deposit-return deadline: STATE-SPECIFIC — LOOKUP REQUIRED.** Typical range
  > is **14–60 days** after tenancy ends (many states ~21–30). The event that
  > starts the count is itself state-specific (end of lease vs. surrender of
  > possession vs. forwarding address). **VERIFY** the exact day-count, the trigger
  > event, the itemized-statement requirement, and any **penalty multiplier** at
  > your state's official code site, then cross-check your lease. Provisional
  > anchor: possession surrendered 2026-05-12.
  >
  > **Suit SOL (written lease): STATE-SPECIFIC — commonly 3–10 years; LOOKUP
  > REQUIRED.** Accrual likely begins when the deposit became wrongfully withheld
  > (after the statutory return deadline lapsed). **VERIFY** the period and accrual
  > rule for your state. This is the highest-liability date — if it is close or
  > possibly expired, treat it as an attorney-escalation trigger.

### Example D — Credit-report error (FCRA)

- Facts: An account that was never the user's appears on the report. Dispute mailed
  certified and **received by the bureau 2026-06-15**.
- Compute: `fcra`, event-date `2026-06-15`.
- `2026-06-15 + 30 days = 2026-07-15` (→ `2026-07-30` if the user adds info in the
  window).
- Output to user:
  > **FCRA reinvestigation window: the bureau must complete its reinvestigation by
  > 2026-07-15** (receipt 2026-06-15 + 30 calendar days, `15 U.S.C. § 1681i(a)`);
  > extended to **2026-07-30** only if you supply additional relevant info during
  > the 30 days. Dispute with **both** the bureau AND the furnisher
  > (`§ 1681s-2(b)`). If the item can't be verified it must be deleted or
  > corrected. **VERIFY** the bureau's receipt date (keep the certified-mail
  > receipt or online confirmation). Federal rule, uniform nationwide. If
  > reinvestigation fails, escalate to the CFPB (see `regulator-complaint-guides.md`).

---

## 9. Quick checklist before you tell the user any date

- [ ] Did the value come from `deadline_calc.py`, not memory?
- [ ] Is the **trigger date** confirmed with the user (and the right event)?
- [ ] Is it labeled **federal (computable)** or **state (lookup/range)** correctly?
- [ ] Does every state SOL / deposit date carry a **range + VERIFY**, never a single
      asserted number?
- [ ] Are the **assumptions** (calendar vs. business days; receipt vs. postmark)
      stated?
- [ ] Is the **statute citation** attached for federal items, and the **lookup
      procedure** for state items?
- [ ] Did you state **what happens if the deadline is missed**?
- [ ] Is the result written to `case.json.deadlines[]` so Phase 2's gate passes?
- [ ] If any SOL is close/expired or any edge case (tolling, re-aging, partial
      payment) is in play, did you flag **attorney escalation**?
