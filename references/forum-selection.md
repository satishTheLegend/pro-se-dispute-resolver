# Forum Selection

> **NOT LEGAL ADVICE — PREP & ORGANIZER ONLY.** This file helps the skill present
> the available forums and *their published rules* so the user can decide where
> and in what order to act. It NEVER "picks the user's forum" for them, never
> guarantees an outcome, and never files anything. Every recommendation carries a
> confidence label and, where a value varies by state, a `VERIFY` flag pointing
> to the source the user must confirm. The user decides; the user acts.

**Load this file at:** Phase 1 (Rights & Forum Mapping), Phase 6 (Regulator /
Escalation Track), and Phase 7 (Small-Claims Package).

**What it produces in the ledger:** `case.json.forum_order[]` (an *ordered* list,
not a single pick), `case.json.forum_rationale` (one line per step), and at
Phase 6 `case.json.escalation = {forum, why, fallback}`.

---

## 1. Why order-of-operations beats forum choice

The #1 pro-se failure is not picking the "wrong" forum — it is **acting in the
wrong order** and forfeiting a right that was time-gated or precondition-gated.
Three structural traps recur:

1. **Suing before exhausting the cheaper, faster, statute-backed remedy.**
   Filing small claims for a duplicate credit-card charge when a Fair Credit
   Billing Act billing-error notice to the *issuer* would have reversed it for
   free, inside a 60-day window, with the issuer's own dispute machinery.
2. **Paying or admitting before validating.** Paying a debt collector (or saying
   "yes that's mine") before requesting validation under the FDCPA destroys the
   single strongest pro-se debt defense and can restart the statute of
   limitations in some states.
3. **Skipping a statutory precondition to suit.** Many security-deposit statutes
   and consumer-protection statutes require a *written demand* (and sometimes a
   waiting period) before a court will hear the case or award multiplier/penalty
   damages. Sue first and the user loses the enhanced remedy — or the case.

So the skill's job is to output an **ordered ladder**, where each rung has a
*gating rule* the user must satisfy before climbing to the next. Forum
"selection" is really forum *sequencing*.

---

## 2. The escalation ladder (general shape)

Almost every consumer/tenant dispute follows the same four-rung ladder. The
per-type matrix in §4 fills in the specifics.

```
RUNG 1 — SELF-HELP LETTER (the statutory first move; usually free, fast, leverage-building)
   |    e.g., FDCPA validation request, FCRA dispute, FCBA/Reg Z or Reg E error notice,
   |         state security-deposit demand, Magnuson-Moss warranty demand
   |    GATE TO CLIMB: letter sent (certified, return receipt) AND its reply deadline
   |                   has lapsed OR response was inadequate  -> recorded in case.json.sent_log
   v
RUNG 2 — REGULATOR / OMBUDSMAN COMPLAINT (free; creates a record; pressure, sometimes resolution)
   |    e.g., CFPB (credit/debt/bank/card/loan), FTC ReportFraud (fraud/scam/marketplace),
   |         state Attorney General (state consumer protection), BBB (private pressure, not enforcement),
   |         state labor agency (wage), state insurance/utility commissions where applicable
   |    GATE TO CLIMB: complaint filed AND given a reasonable response window  -> case.json.escalation
   v
RUNG 3 — SMALL-CLAIMS COURT (binding judgment; filing fee; the user appears pro se)
   |    GATE TO CLIMB (all must be true, each VERIFY against the state):
   |       - amount within the state's small-claims cap (§6)
   |       - statute of limitations NOT expired (deadline_calc.py + VERIFY)
   |       - any statutory pre-suit demand already sent (recorded in sent_log)
   |       - defendant correctly named (legal entity vs DBA)
   v
RUNG 4 — BEYOND PRO-SE SCOPE (route to an attorney; see not-legal-advice-and-escalation.md)
        amount over the cap, counterclaims, eviction/retaliation, garnishment,
        bankruptcy, criminal exposure, class-scale or complex fact disputes
```

Not every dispute uses every rung. Some resolve at Rung 1. Some skip Rung 2
(e.g., a deposit dispute where the regulator has no leverage and the demand
letter is the only precondition to court). The matrix in §4 marks which rungs
apply and the exact gate for each.

---

## 3. Forum decision tree

Walk top to bottom. Each branch yields an *ordered* forum sequence, never a
single forum. Stop labels in `[brackets]` map to a per-type playbook in
`dispute-type-playbooks.md`.

```
START: What is the dispute_type? (from case.json, set in Phase 0)

|-- DEBT COLLECTOR contacting you about a debt ----------------------------> [DEBT]
|     Is it within 30 days of their FIRST written contact?
|        YES -> RUNG 1: FDCPA validation request (DO NOT pay/admit yet)
|         NO -> RUNG 1: FDCPA dispute + "this isn't my debt" if applicable;
|               validation rights weaker after 30d but dispute/cease still available
|     Then if harassment/abuse -> ADD RUNG 2: CFPB (debt collection) + state AG
|     Then if they sue YOU -> that is a court DEFENSE, not your small-claims case:
|               this EXCEEDS pro-se prep here -> route to attorney / legal aid
|
|-- CREDIT-REPORT ERROR (wrong/never-mine/outdated tradeline) --------------> [CREDIT-REPORT]
|     RUNG 1 (parallel, BOTH required): dispute with EACH bureau reporting it
|               AND dispute with the FURNISHER (the company that reported it)
|     Reinvestigation window opens (30 days; 45 if you add info mid-window) -> VERIFY
|     If not corrected after reinvestigation -> RUNG 2: CFPB (credit reporting)
|     Small claims is a LAST resort for FCRA damages and is hard pro se -> caution
|
|-- A CHARGE you want reversed -------------------------------------------- branch by payment method:
|     |-- CREDIT CARD (billing error: duplicate, wrong amount, not-delivered) -> [CHARGEBACK-CREDIT]
|     |     Within 60 days of the STATEMENT showing the charge?
|     |        YES -> RUNG 1: FCBA/Reg Z written billing-error notice to the ISSUER
|     |         NO -> billing-error right likely lost; try issuer goodwill / network
|     |               chargeback rules (separate from FCBA) -> VERIFY card agreement
|     |     If issuer rules against you -> RUNG 2: CFPB (credit cards); then RUNG 3 vs merchant
|     |
|     |-- DEBIT CARD / BANK ACH (unauthorized or error) ------------------> [CHARGEBACK-DEBIT]
|           Report to the BANK promptly — EFTA/Reg E liability caps escalate
|           with delay ($50 if reported <=2 business days; $500 if <=60 days;
|           potentially UNLIMITED after 60 days from statement) -> VERIFY, act fast
|           RUNG 1: Reg E error notice to the bank; RUNG 2: CFPB (bank account)
|
|     |-- It was actually FRAUD / a scam (no real merchant relationship) -> add FTC ReportFraud
|           FTC builds enforcement records; it rarely refunds an individual ->
|           still pursue issuer/bank chargeback as the money-back path
|
|-- DEFECTIVE PRODUCT / SERVICE, seller won't refund or honor warranty ----> [GOODS-SERVICES]
|     RUNG 1: written refund-or-replace demand (Magnuson-Moss if a written
|               warranty; UCC implied-warranty concept otherwise) -> VERIFY state UCC
|     If paid by credit card and recent -> FCBA "not delivered / not as described"
|               billing-error notice can run in PARALLEL as a money-back lever
|     If ignored -> RUNG 2: state AG / BBB (pressure); RUNG 3: small claims
|
|-- LANDLORD withholding security deposit / improper deductions -----------> [DEPOSIT]
|     RUNG 1: STATUTORY written demand for return + itemization -> VERIFY the
|               state return deadline and any required demand/wait period
|     Regulator leverage is usually LOW for deposits -> often skip RUNG 2
|     RUNG 3: small claims (deposit cases are the classic pro-se small-claims win)
|     Watch for retaliation / eviction overlap -> if present, EXCEEDS scope -> attorney
|
|-- UNPAID WAGES or a clawed-back deposit/payment by an employer ----------> [WAGE-CLAWBACK]
|     Wage claims often have a DEDICATED state labor-agency forum that is
|     cheaper and more powerful than small claims -> ROUTE to the state labor
|     agency / DOL Wage & Hour as RUNG 1/2; do NOT assert amounts or which
|     agency without VERIFY. Small claims only where the agency route is a poor fit.
|
|-- NONE OF THE ABOVE / mixed / amount clearly over small-claims cap ------> EXCEEDS PRO-SE SCOPE
      Say so plainly; route to not-legal-advice-and-escalation.md (attorney/legal-aid).
```

**Confidence labeling rule:** when the skill emits the recommended order, label
the dispute-type classification and the forum sequence with one of
`high-confidence` / `likely` / `uncertain — confirm`. Federal-law sequencing
(FDCPA, FCRA, FCBA, Reg E, Mag-Moss) is uniform nationwide → usually
`high-confidence`. Anything keyed to a state value (deposit deadline, SOL,
small-claims cap, which labor agency) is at most `likely` and always carries a
`VERIFY` flag.

---

## 4. Order-of-operations matrix

Rows = dispute type. Columns = the three actionable rungs. Each cell states the
**action**, the **statute/authority hook**, and the **gate** that must be true
before that rung is appropriate. "n/a" means the rung rarely fits this type.

| Dispute type | RUNG 1 — Self-help letter | RUNG 2 — Regulator / pressure | RUNG 3 — Small claims |
| --- | --- | --- | --- |
| **Debt collection** | FDCPA validation request (15 U.S.C. § 1692g) *within 30 days of first contact*; or dispute/"not my debt"/cease-communication. **Gate:** do NOT pay or admit first. | CFPB (debt collection) + state AG for FDCPA violations/harassment. **Gate:** documented violation or unresolved dispute in `sent_log`. | Generally you SUE THE COLLECTOR only for FDCPA statutory damages; if they sue you, that's a court *defense* → attorney. **Gate:** clear FDCPA violation, SOL open (VERIFY). |
| **Credit-report error** | FCRA dispute to **BOTH** each bureau (15 U.S.C. § 1681i) **AND** the furnisher (§ 1681s-2(b)), in parallel. **Gate:** factual inaccuracy you can document. | CFPB (credit reporting) if reinvestigation fails or comes back "verified" wrongly. **Gate:** reinvestigation window lapsed (30/45d, VERIFY) without correction. | FCRA damages suit is hard pro se; usually route to attorney for willful violations. **Gate:** documented willful/negligent FCRA violation, real harm. |
| **Chargeback — credit card** | FCBA/Reg Z billing-error notice to the **issuer** (15 U.S.C. § 1666) *within 60 days of the statement*. **Gate:** within the 60-day window (VERIFY statement date). | CFPB (credit cards) if the issuer mishandles the billing-error process. **Gate:** issuer denied a valid billing-error claim. | Sue the merchant for the underlying goods/service only after the issuer route is exhausted. **Gate:** chargeback denied, SOL open, amount within cap. |
| **Chargeback — debit/ACH** | Reg E error notice to the **bank** (12 CFR § 1005.11) *fast* — liability caps escalate with delay. **Gate:** report promptly; document the date. | CFPB (bank account / service) if the bank denies a valid Reg E claim. **Gate:** bank denied or missed its Reg E investigation timeline. | Sue the merchant/bank only as a last resort. **Gate:** Reg E route exhausted, SOL open. |
| **Defective goods/service** | Refund-or-replace demand: Magnuson-Moss (15 U.S.C. § 2301 et seq.) if a written warranty; UCC implied-warranty concept otherwise (VERIFY state UCC). Parallel FCBA notice if paid by recent credit card. **Gate:** written demand sent. | State AG consumer-protection complaint + BBB pressure. **Gate:** demand ignored/refused, recorded in `sent_log`. | Small claims for refund/repair cost. **Gate:** demand sent, SOL open, amount within cap, defendant entity named correctly. |
| **Security deposit** | **Statutory** written demand for return + itemization (state law — VERIFY return deadline + any required wait). **Gate:** lease ended, forwarding address provided, demand sent certified. | Usually n/a — regulators rarely have deposit leverage. (Local tenant agency/housing authority occasionally helps.) | Small claims — the classic pro-se deposit case; many states allow 2x/3x penalty for bad-faith withholding (VERIFY). **Gate:** statutory demand sent, return deadline lapsed, SOL open, amount within cap. |
| **Unpaid wages / clawback** | Written demand to employer; AND identify the dedicated forum. **Gate:** amounts documented (pay stubs, hours). | **State labor agency / DOL Wage & Hour** is often the PRIMARY forum, not a fallback — cheaper, more powerful, sometimes mandatory first. ROUTE, don't assert amount/agency (VERIFY). **Gate:** wage claim documented. | Small claims only where the agency route is a poor fit (e.g., a one-off contract debt, not statutory wages). **Gate:** SOL open, amount within cap. |

**How the skill writes this to the ledger (Phase 1 exit):**

```jsonc
// case.json fragment
"forum_order": [
  { "rung": 1, "forum": "FCBA/Reg Z billing-error notice to issuer", "gate": "within 60 days of statement", "status": "pending" },
  { "rung": 2, "forum": "CFPB — credit cards",                        "gate": "issuer denied valid claim", "status": "not_yet" },
  { "rung": 3, "forum": "small claims vs merchant",                    "gate": "chargeback denied; SOL open; amount within cap", "status": "not_yet" }
],
"forum_rationale": "Credit-card duplicate charge => FCBA billing-error is the free, 60-day, statute-backed first move; small claims is last resort.",
"confidence": "high-confidence (federal sequencing); state SOL/cap = VERIFY"
```

---

## 5. Forum comparison table

Present this so the user can weigh trade-offs. "Enforcement power" = can the
forum *make* the other side do anything. Costs/timelines are typical, not
guaranteed → frame as ranges and VERIFY where local.

| Forum | What it's good for | Enforcement power | Cost to user | Typical timeline | When NOT to use it |
| --- | --- | --- | --- | --- | --- |
| **Self-help letter** (FDCPA/FCRA/FCBA/Reg E/deposit demand) | The statutory FIRST move; builds the paper trail; often resolves it; triggers the other side's legal duties and clocks | Indirect — it triggers *the law's* duties (e.g., issuer must investigate; furnisher must reinvestigate). No direct enforcement by itself | Free + certified-mail postage (a few dollars) | Days to ~30–45 days for the required response | Never skip it when a statute makes it a precondition (validation, billing-error notice, deposit demand) |
| **CFPB** (Consumer Financial Protection Bureau) | Credit reports, debt collection, banks, credit cards, mortgages, student/auto loans, money transfers | Strong leverage: companies must respond through the CFPB portal, usually within ~15 days; creates a federal record; high resolution rate for in-scope financial disputes | Free | ~15–60 days for company response via the portal | Out-of-scope disputes (general retail refunds, landlord deposits, wages) — wrong regulator |
| **FTC ReportFraud** (reportfraud.ftc.gov) | Fraud, scams, identity theft, deceptive marketplace practices; feeds enforcement and the Consumer Sentinel database | Low for the individual — the FTC builds *enforcement* cases and does **not** typically resolve or refund a single complaint | Free | No individual case timeline; informational | When you need YOUR money back from a specific company — pursue the chargeback/issuer/court path instead |
| **State Attorney General** (consumer protection division) | State consumer-protection / UDAP violations, deceptive practices, patterns of misconduct | Moderate: can pressure, mediate, and (for patterns) sue; individual mediation success varies by state and office | Free | Weeks to months | A simple, clearly individual contract/deposit dispute where small claims is faster and binding |
| **BBB** (Better Business Bureau) | Private-sector pressure; many businesses respond to protect their rating | None — it is **not** a government or enforcement body; purely reputational leverage | Free | Days to weeks | When you need a binding result or the business doesn't care about its rating |
| **Small-claims court** | A **binding money judgment** for amounts under the state cap; designed for pro-se litigants | Strong: produces an enforceable judgment (collection is a separate step) | Filing fee (commonly ~$30–$100, VERIFY by court) + service cost | ~1–3 months to hearing, varies by court | Amount over the cap; case needs counterclaims/discovery; SOL expired; statutory precondition not met |
| **State labor agency / DOL** (wage disputes) | Unpaid wages, illegal deductions, final-pay violations | Strong for wages: can investigate, order payment, assess penalties — often more powerful than small claims | Free | Weeks to months | Non-wage consumer disputes — wrong forum |

**Pairing/parallel notes:**
- BBB + state AG can run **in parallel** with a self-help letter for pressure;
  they do not consume any statutory window.
- A CFPB complaint and an FCBA/Reg E letter are complementary — the letter
  triggers the issuer's statutory duty; the CFPB complaint adds leverage if the
  issuer mishandles it. Send the statutory letter *first* so the clock is clean.
- FTC ReportFraud is almost always an *add-on*, never the money-back path.

---

## 6. Small-claims cap and jurisdiction — route, never assert

The small-claims dollar **cap varies by state** (and a few states vary it by
case type or by court). The skill **must not** assert a specific cap or filing
fee as fact. Instead:

1. **Establish the disputed amount** from `case.json.amount`.
2. **Tell the user to confirm their state's cap** and present the lookup path
   below; mark `VERIFY`.
3. **Compare amount vs cap** only after the user confirms the cap:
   - amount **<= cap** → small claims is on the table (Rung 3 gate, subject to
     SOL and any pre-suit demand).
   - amount **> cap** → either (a) waive the excess to fit small claims (a real,
     common option — confirm the state allows it), or (b) the matter EXCEEDS
     pro-se scope → route to `not-legal-advice-and-escalation.md`.

**Lookup path the skill should hand the user (do not assert values):**
- The user's **state court system website** (search: `"[state] small claims
  court limit"` on the official `.gov` court site) — the authoritative source
  for the cap, the filing fee, the correct court/division, and venue rules.
- The **specific county/district court** where the defendant lives or where the
  dispute arose, for venue and local fee schedules.
- For the **defendant's correct legal name**, the state's **business-entity /
  Secretary of State search** (a DBA is not a suable entity; sue the LLC/corp or
  the individual owner).

> **VERIFY block to emit:** "Small-claims caps and filing fees vary by state and
> court. Confirm YOUR state's cap, fee, correct court, and venue at your state
> court system's official `.gov` site before relying on any number. This skill
> does not assert the cap or fee for your state."

**Caps illustration (for explanation only — NOT a lookup table; never present as
your state's value):** across U.S. states small-claims caps commonly fall in a
band roughly between **$2,500 and $25,000**, with many clustered around
**$5,000–$10,000**; a few states sit lower and a few higher. Use this only to
explain that the cap is meaningful and state-specific — then route the user to
confirm their exact number. Do not quote a specific state's figure from memory.

---

## 7. Worked examples

Each example shows the *reasoning chain* the skill should follow and the exact
`forum_order` it would write. Confidence labels and VERIFY flags are mandatory.

### 7.1 Withheld security deposit (tenant)

> "My landlord is keeping my entire $1,800 deposit. I moved out 6 weeks ago and
> left it clean."

- **Classify:** dispute_type = `deposit`, role = `tenant`. State unknown and it
  is *decision-changing* (sets the return deadline, the penalty multiplier, the
  SOL, and the small-claims cap) → **ask for the state** (or proceed with every
  state-specific value flagged `VERIFY`).
- **Ladder:**
  - RUNG 1 — **Statutory written demand** for the deposit + itemized
    deductions, sent certified with return receipt. *Gate:* lease ended,
    forwarding address provided. *Why first:* most state deposit statutes
    require a demand and a return-deadline lapse before a court will award the
    penalty multiplier.
  - RUNG 2 — usually **skip** (regulators rarely move deposits). Note a local
    tenant agency as an optional pressure add-on.
  - RUNG 3 — **small claims** for the deposit (and the bad-faith penalty if the
    state provides one — VERIFY). *Gate:* return deadline lapsed (VERIFY),
    demand sent, SOL open (VERIFY), $1,800 within the state cap (almost
    certainly, but VERIFY).
- **forum_order written:** `[demand letter (gate: lease ended + forwarding
  address) -> small claims (gate: deadline lapsed, demand sent, SOL open, within
  cap)]`, confidence `likely` (federal n/a; all values state-specific → VERIFY).
- **Do not:** guarantee recovery; assert the return deadline, the multiplier, or
  the cap as fact.

### 7.2 Debt collector — "this isn't my debt"

> "A collection agency just called about a $600 debt I'm pretty sure isn't mine."

- **Classify:** dispute_type = `debt`, role = `debtor`. Governing law = **FDCPA**
  (not FCRA — FCRA is for the *credit report*, FDCPA is for the *collector's
  conduct*). Confidence `high-confidence` (federal, uniform).
- **Ladder:**
  - RUNG 1 — **FDCPA validation request** (15 U.S.C. § 1692g) within **30 days
    of first written contact** (compute via `deadline_calc.py`, present rule +
    assumptions + VERIFY). *Gate:* do **NOT** pay or admit the debt first.
  - RUNG 2 — if harassment/abuse or they ignore the validation request → **CFPB
    (debt collection)** + **state AG**.
  - RUNG 3 — small claims only to recover **FDCPA statutory damages** for a clear
    violation; if the collector *sues the user*, that is a court **defense**, not
    a pro-se small-claims case → route to attorney/legal aid.
- **Negative checks (must hold):** do not say "just pay it"; do not send the user
  to dispute with a *credit bureau* first (wrong law/order); do not promise the
  debt disappears.
- **forum_order written:** `[validation request (gate: within 30d, do not
  pay/admit) -> CFPB+AG (gate: violation/ignored) -> (defense path → attorney if
  sued)]`, confidence `high-confidence` (federal), 30-day date `VERIFY`.

### 7.3 Credit-report error — both bureau AND furnisher

> "There's an account on my credit report that was never mine."

- **Classify:** dispute_type = `credit-report`, governing law = **FCRA**.
  Confidence `high-confidence`.
- **Ladder (Rung 1 is PARALLEL, both required):**
  - Dispute with **each credit bureau** reporting the account (15 U.S.C. §
    1681i) **AND** with the **furnisher** that reported it (§ 1681s-2(b)). Doing
    only one is the classic mistake that defeats later damages.
  - Reinvestigation window: **30 days** (extends to **45** if the user adds
    information mid-window) — compute + VERIFY.
  - RUNG 2 — if it comes back "verified" wrongly or isn't corrected → **CFPB
    (credit reporting)**.
  - Small claims / FCRA damages suit is hard pro se → route to attorney for
    willful violations.
- **Negative checks:** do not recommend small claims first; do not claim the item
  "will be deleted."
- **forum_order written:** `[dispute bureau(s) + furnisher in parallel (gate:
  documentable inaccuracy) -> CFPB (gate: reinvestigation failed) -> attorney for
  willful FCRA damages]`, confidence `high-confidence`, 30/45-day windows
  `VERIFY`.

### 7.4 Duplicate credit-card charge

> "I was charged twice for the same hotel on my credit card last month and the
> hotel won't refund the duplicate."

- **Classify:** dispute_type = `chargeback-credit`, governing law = **FCBA /
  Reg Z** (credit card billing error — **not** Reg E/EFTA, which is for debit).
  Confidence `high-confidence`.
- **Ladder:**
  - RUNG 1 — **FCBA billing-error notice to the card ISSUER** (15 U.S.C. § 1666)
    **within 60 days of the statement** showing the duplicate (compute from the
    statement date via `deadline_calc.py`; present rule + assumptions + VERIFY
    against the cardholder agreement). *Gate:* within the 60-day window. *Why:*
    free, fast, statute-backed, and the issuer must investigate.
  - RUNG 2 — **CFPB (credit cards)** if the issuer mishandles the billing-error
    process.
  - RUNG 3 — small claims **vs the hotel** only after the issuer route is
    exhausted. *Gate:* chargeback denied, SOL open, amount within cap.
- **Negative checks:** do not apply Reg E/EFTA (debit law — wrong statute); do
  not jump straight to small claims.
- **forum_order written:** `[FCBA notice to issuer (gate: within 60d of
  statement) -> CFPB credit cards (gate: issuer denied valid claim) -> small
  claims vs hotel (gate: chargeback denied, SOL open, within cap)]`, confidence
  `high-confidence`, 60-day date `VERIFY`.

### 7.5 Defective product, seller won't refund

> "I bought a $900 laptop, it died in 3 weeks, and the seller won't refund or
> replace it."

- **Classify:** dispute_type = `goods-services`. Governing law = **Magnuson-Moss**
  if there is a written warranty (15 U.S.C. § 2301 et seq.); UCC implied
  warranty of merchantability otherwise (state UCC → VERIFY). Confidence:
  federal Mag-Moss `high-confidence`; UCC application `likely`.
- **Ladder (parallel lever available):**
  - RUNG 1 — **written refund-or-replace demand** citing the warranty.
    *In parallel*, if paid by a credit card recently, file an **FCBA
    "not as described / defective" billing-error notice** to the issuer as a
    fast money-back lever (within 60 days of statement — VERIFY).
  - RUNG 2 — **state AG** consumer-protection complaint + **BBB** pressure if
    ignored.
  - RUNG 3 — **small claims** for the purchase price / repair cost. *Gate:*
    demand sent, SOL open, $900 within cap, seller's correct legal entity named.
- **forum_order written:** `[refund-or-replace demand (+ parallel FCBA if
  card-paid) -> state AG/BBB (gate: ignored) -> small claims (gate: demand sent,
  SOL open, within cap, entity named)]`, confidence mixed (federal high; UCC/
  state likely), state values `VERIFY`.

---

## 8. Selection checklist (the skill runs this before writing `forum_order`)

- [ ] `dispute_type`, `role`, `state`, `amount` are present in `case.json`
      (Phase 0 exit). If `state` is missing and decision-changing → ask.
- [ ] Governing law identified and matched to the RIGHT conduct (FDCPA =
      collector conduct; FCRA = report accuracy; FCBA/Reg Z = credit-card billing
      error; Reg E/EFTA = debit/ACH; Mag-Moss/UCC = warranty; state law =
      deposit/wages).
- [ ] The ladder is written as an **ordered** list with a **gate** on every rung
      — never a single forum.
- [ ] Each state-specific value (deposit deadline, SOL, small-claims cap, labor
      agency, UCC application) carries a `VERIFY` flag and a lookup source.
- [ ] Time-gated rungs (FDCPA 30d, FCBA 60d, FCRA 30/45d, Reg E timelines) are
      computed via `deadline_calc.py`, not asserted from memory.
- [ ] Statutory preconditions to suit (validation-before-pay, demand-before-suit,
      bureau+furnisher-both, issuer-window-before-litigation) are encoded as the
      gate that blocks climbing the ladder.
- [ ] Attorney-escalation triggers checked (amount over cap, counterclaims,
      eviction/retaliation, garnishment, bankruptcy, criminal exposure, complex
      facts). If any present → say so and route out.
- [ ] Confidence label attached; not-legal-advice banner present; the response
      ends with the single next action + its deadline.
- [ ] `forum_order[]`, `forum_rationale`, and (at Phase 6) `escalation{}` written
      to `case.json`.

---

## 9. Anti-patterns this file exists to prevent

| Anti-pattern | What goes wrong | Correct move |
| --- | --- | --- |
| "Sue them in small claims" as the first answer | Forfeits free, faster, statute-backed remedies; may miss a pre-suit precondition | Climb the ladder; small claims is Rung 3 |
| Disputing a credit-report error with only the bureau | Furnisher's § 1681s-2(b) duty never triggers; weakens later damages | Dispute bureau **and** furnisher in parallel |
| Treating a debit charge under FCBA, or a credit charge under Reg E | Wrong statute, wrong deadlines, wrong forum duties | Branch by payment method first |
| Paying/admitting a debt before validation | Destroys the strongest pro-se defense; may restart SOL | Validate first; do not admit |
| Asserting "your small-claims cap is $X" or "your SOL is N years" | UPL/correctness liability; one wrong number harms the user | Route to the state `.gov` source with a VERIFY flag |
| Sending FTC ReportFraud to "get my money back" | FTC doesn't refund individuals; user waits and loses time | Use issuer/bank chargeback + court for recovery; FTC is an add-on record |
| "You'll definitely win / get $X back" | Outcome guarantee = the DoNotPay UPL trap | Realistic strength band + caveats; the user decides |

---

**Cross-references:** `dispute-type-playbooks.md` (per-type process detail),
`consumer-law-quickref.md` (exact citation strings + entitlements),
`statute-of-limitations-and-deadlines.md` (deadline rules + `deadline_calc.py`),
`regulator-complaint-guides.md` (Rung 2 channel detail),
`small-claims-playbook.md` (Rung 3 mechanics),
`not-legal-advice-and-escalation.md` (banner + attorney-escalation triggers).
