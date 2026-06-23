# Dispute-Type Playbooks

> **NOT LEGAL ADVICE.** This skill is a pro-se PREP and ORGANIZER, not a lawyer. It
> does not give legal advice, does not guarantee outcomes, and never files or acts on
> your behalf. Everything below is a general organizing framework. Confirm every
> deadline, statute number, and dollar cap against your own state's law and the
> entity's contract before relying on it. When in doubt, consult a licensed attorney
> or a legal-aid clinic.

## Purpose & how to use this file

Load this file at **Phase 0 (Issue Classification)** and **Phase 1 (Rights & Forum
Mapping)**. It is the routing brain that turns a raw complaint ("my landlord kept my
deposit", "I got charged twice") into the correct **dispute type**, the **governing
law**, and — most importantly — the **order of operations**. Getting the order wrong
is the #1 pro-se failure: paying a debt before validating it, suing a landlord before
sending a statutory demand, or disputing only with the credit bureau and not the
furnisher all destroy leverage or forfeit a remedy.

How to read each playbook:

- **Trigger phrases** — natural-language cues that classify the dispute.
- **Governing law** — the precise statute(s); federal ones are uniform nationwide and
  citeable; state ones are flagged `VERIFY` because they vary.
- **Order of operations** — a strict, numbered sequence. Do not skip or reorder.
- **Key deadlines to compute** — feed these to `deadline_calc.py`; never assert a date
  from memory.
- **Required evidence checklist** — what must exist; a missing item marked
  `CASE-CRITICAL` can sink the case.
- **The right ask** — the specific remedy the statute or contract actually provides.
- **Common mistakes that destroy leverage** — the anti-patterns.
- **Worked mini-example** — a concrete, anonymized walk-through.

A quick-reference symptom table sits at the end of the file.

---

## Playbook 1 — Security deposit (tenant)

### Trigger phrases
"My landlord won't return my deposit", "they kept my security deposit", "I got
charged for damage I didn't cause", "no itemized list", "moved out and never got my
money back", "they're keeping it for normal wear and tear".

### Governing law
- **State landlord-tenant statute / security-deposit law** — `VERIFY`. This is 100%
  state-specific. Each state sets (a) the deadline to return the deposit or send an
  itemized statement, (b) what may lawfully be deducted, (c) the penalty for a
  bad-faith withholding (often a multiplier — 1x, 2x, or 3x the deposit — plus
  attorney's fees in some states).
- Sometimes a **local rent-control ordinance** adds interest-on-deposit rules.
- There is **no federal security-deposit statute.** Do not cite one.

### Correct order of operations
1. **Confirm the return deadline.** Find your state's deadline to either return the
   deposit or send an itemized deduction statement (commonly 14–60 days after move-out
   / surrender of possession; `VERIFY`). Compute it with `deadline_calc.py --type
   deposit`.
2. **Demand the itemized statement.** If you got no itemized list of deductions, that
   is itself often a statutory violation that can forfeit the landlord's right to
   withhold (`VERIFY` — strict in many states). Note this; it is your strongest hook.
3. **Send a written security-deposit demand letter** (certified mail, return receipt).
   State the move-out date, the deposit amount, the absence/inadequacy of an itemized
   statement, the statute (by description if you cannot ground the exact number), and a
   firm reply deadline (commonly 10–14 days). Cite the bad-faith penalty as a
   consequence, framed conditionally ("the statute may provide…"), never as a threat
   you cannot back up.
4. **Escalate to small claims** if no satisfactory response by the deadline. Deposit
   cases are the classic small-claims matter and usually well within the cap.
5. **Optional parallel:** a state-AG or local housing-agency complaint for leverage,
   especially with a serial-offender landlord.

### Key deadlines to compute
- State deposit-return / itemization deadline (`VERIFY`, state-specific range).
- Statute of limitations for the underlying claim (written lease → usually the
  longer written-contract SOL; `VERIFY`, always a range).

### Required evidence checklist
- [ ] **Signed lease** showing the deposit amount and any deposit terms — `CASE-CRITICAL`.
- [ ] **Proof you paid the deposit** (cancelled check, bank record, receipt) — `CASE-CRITICAL`.
- [ ] **Move-out / surrender date proof** (keys returned, final inspection, dated
      texts/emails) — `CASE-CRITICAL` (starts the deadline clock).
- [ ] Move-in condition photos/video, dated.
- [ ] Move-out condition photos/video, dated (same angles).
- [ ] The landlord's itemized deduction statement, if any (or proof none was sent).
- [ ] Your forwarding address in writing to the landlord (some states excuse the
      landlord if you never gave one).
- [ ] Any written communications about the deposit.

### The right ask
Return of the wrongfully withheld portion of the deposit, plus — where the state
statute provides it (`VERIFY`) — the statutory penalty/multiplier and reasonable
attorney's fees. Do not demand "damages" generically; name the deposit amount and the
statutory consequence as a conditional.

### Common mistakes that destroy leverage
- Suing before sending a written demand (many states require or strongly favor a
  demand first; some condition the penalty on it).
- Accepting a vague "for cleaning and damages" deduction without forcing the itemized
  breakdown the statute requires.
- Treating ordinary wear and tear as deductible (it generally is not).
- Conceding you left the unit dirty in an emotional email — that concession follows
  you into court.
- Missing that no-itemized-statement may forfeit the landlord's right to deduct at all.

### Worked mini-example
Tenant moved out and returned keys on 2026-04-01, left a clean unit, deposit was
$1,800, and 6 weeks later there is no money and no itemized list.

- Classification: security-deposit dispute, tenant role, state = (ask/`VERIFY`).
- Phase 1: governing law = state security-deposit statute (`VERIFY`); forum order =
  demand letter → small claims.
- Phase 2: deposit deadline computed from 2026-04-01 (`deadline_calc.py --type deposit
  --event-date 2026-04-01`), flagged `VERIFY` against the state statute. If the state
  deadline (say 30 days) has passed with no itemization, that is the leverage point.
- Phase 3: evidence — lease ✓, deposit payment proof ✓, dated move-out photos ✓; gap:
  no written forwarding address (flag).
- Phase 5: deposit-demand letter, certified mail, 14-day reply window, banner on top.
- Phase 7: if unsatisfied, small-claims package; ask = $1,800 plus any statutory
  multiplier (`VERIFY`). Strength band: moderate-to-strong if the itemization deadline
  was blown, contingent on photo evidence.

---

## Playbook 2 — Chargeback / unauthorized or erroneous charge

The single most important fork here: **credit card vs debit card.** They are governed
by different laws with different deadlines and different liability protections. Never
apply Reg E (debit) reasoning to a credit-card dispute or vice versa.

### Trigger phrases
"I got charged twice", "this charge isn't mine", "fraudulent charge", "I want to
reverse a charge", "chargeback", "the merchant won't refund me", "subscription I
cancelled", "I never received what I paid for".

### Governing law — pick the right branch
- **Credit card → Fair Credit Billing Act (FCBA) / Regulation Z**, 15 U.S.C. § 1666;
  12 C.F.R. § 1026.13. Covers "billing errors": charges not made by you, wrong amount,
  goods/services not delivered or not as agreed, math errors, charges for things you
  didn't accept.
- **Debit card / bank account / electronic transfer → Electronic Fund Transfer Act
  (EFTA) / Regulation E**, 15 U.S.C. § 1693f; 12 C.F.R. § 1005.11. Covers unauthorized
  electronic transfers and errors. Liability caps depend on how fast you report.
- **Pure fraud (card stolen, account takeover)** still routes through FCBA (credit) or
  Reg E (debit) for the dispute mechanism, plus a fraud report to the issuer.

### Correct order of operations
1. **Identify the card type** (credit vs debit) — this selects the law and the deadline.
2. **Notify the issuer first, in writing.** For a credit card, send a written
   billing-error notice to the address the issuer designates for billing inquiries (not
   the payment address) within the FCBA window. A phone call alone does **not** trigger
   full FCBA protections — the written notice does.
3. **Withhold leverage correctly.** Under FCBA you may withhold payment on the disputed
   amount while it's investigated (do not stop paying the rest of the bill).
4. **Let the issuer investigate.** The issuer must acknowledge and resolve within the
   statutory timeline.
5. **Escalate to CFPB** if the issuer mishandles the dispute.
6. **Small claims against the merchant** only as a fallback — the chargeback through
   the issuer is faster, cheaper, and the primary remedy. Do not sue the merchant first
   while a chargeback path is open.

### Key deadlines to compute
- **FCBA billing-error window: 60 days from the date the issuer transmitted the first
  statement containing the error** (`deadline_calc.py --type chargeback-credit
  --statement-date YYYY-MM-DD`). Federal, precise.
- **Reg E reporting timelines** (debit): liability protection degrades the longer you
  wait — best protection if reported within 2 business days of learning of the loss,
  reduced if within 60 days of statement, and unauthorized transfers after 60 days may
  not be covered (`deadline_calc.py --type chargeback-debit`). Federal, precise on the
  rule but confirm "business day" definition.

### Required evidence checklist
- [ ] The statement or transaction record showing the disputed charge — `CASE-CRITICAL`.
- [ ] Proof of the correct/expected amount or proof of duplicate (two identical line
      items) — `CASE-CRITICAL`.
- [ ] Receipt, order confirmation, or contract for the legitimate transaction.
- [ ] Proof you contacted the merchant first (if you did) and their refusal.
- [ ] Cancellation confirmation, if a cancelled subscription.
- [ ] Proof of non-delivery or non-conformity (for "goods not as agreed").

### The right ask
Reversal/credit of the disputed amount, removal of any related finance charges or fees
on the disputed portion, and (FCBA) no negative credit reporting on the disputed amount
while it is in dispute.

### Common mistakes that destroy leverage
- Disputing a **debit** charge under FCBA, or a **credit** charge under Reg E — wrong
  law, wrong deadline.
- Only calling the issuer and never sending the written billing-error notice.
- Missing the 60-day FCBA window because you waited to "give the merchant a chance"
  too long.
- Stopping payment on the entire credit-card bill instead of only the disputed amount.
- Suing the merchant in small claims while ignoring the faster chargeback remedy.

### Worked mini-example
Cardholder was billed twice for the same hotel on a **credit card**; the statement is
dated 2026-05-01; the hotel refuses to refund the duplicate.

- Classification: chargeback, credit card, billing error (duplicate).
- Governing law: FCBA / Reg Z, 15 U.S.C. § 1666.
- Deadline: 60 days from 2026-05-01 → window closes 2026-06-30 (`deadline_calc.py
  --type chargeback-credit --statement-date 2026-05-01`), `VERIFY` against the
  cardholder agreement for the exact "statement transmitted" date.
- Order: written billing-error notice to the issuer's billing-inquiries address first;
  CFPB if mishandled; small claims against the hotel only as a fallback.
- Negative check: do **not** apply EFTA/Reg E (that's for debit); do **not** jump to
  small claims first.

---

## Playbook 3 — Debt collection

### Trigger phrases
"A collection agency called", "I'm being harassed by a collector", "validate the
debt", "this isn't my debt", "they're calling me at work / at night", "I never owed
this", "the debt is old", "they threatened to sue/arrest me".

### Governing law
- **Fair Debt Collection Practices Act (FDCPA)**, 15 U.S.C. § 1692 et seq. Applies to
  **third-party debt collectors** (collection agencies, debt buyers, collection law
  firms) — generally **not** the original creditor collecting its own debt (though
  state mini-FDCPA laws often reach original creditors; `VERIFY`).
- Validation rights: 15 U.S.C. § 1692g. Harassment/abuse: § 1692d. False/misleading
  representations: § 1692e. Unfair practices: § 1692f.

### Correct order of operations
1. **Do not pay or admit anything.** A payment or an acknowledgment can **restart the
   statute of limitations** on an old debt (`VERIFY` — state-specific re-aging rules).
   This is the single most dangerous mistake.
2. **Request validation in writing within 30 days** of the collector's first
   communication (15 U.S.C. § 1692g(b)). Sending this triggers the collector's duty to
   verify and to pause collection until it does. Send certified mail, return receipt.
3. **If it isn't your debt**, dispute it explicitly in the same written validation
   request ("I dispute this debt and request validation").
4. **Log every contact** for harassment (date, time, number, what was said) — calls
   before 8am / after 9pm, calls at work after being told to stop, threats, third-party
   disclosure are all potential violations.
5. **Cease-communication letter** (15 U.S.C. § 1692c(c)) if you want contact to stop
   entirely — but understand it does not erase the debt and the collector may still
   sue.
6. **Escalate to CFPB and/or state AG** for FDCPA violations; statutory damages up to
   $1,000 plus actual damages and attorney's fees are available for violations
   (15 U.S.C. § 1692k) — a real leverage point.

### Key deadlines to compute
- **FDCPA validation window: 30 days from the collector's first communication**
  (`deadline_calc.py --type fdcpa --first-contact-date YYYY-MM-DD`). Federal, precise.
- **SOL on the underlying debt** (`VERIFY`, state-specific, usually a range by debt
  type — written contract, open account, promissory note). Critical: a time-barred
  debt is still collectible by letter/phone in many states but generally **not
  enforceable by lawsuit**, and reviving it by partial payment is the trap.

### Required evidence checklist
- [ ] The collector's first written notice / dunning letter (sets the 30-day clock) —
      `CASE-CRITICAL`.
- [ ] Any documents claiming to validate the debt the collector sends back.
- [ ] Your contact log (dates, times, numbers, content) for harassment claims.
- [ ] Evidence the debt isn't yours (identity mismatch, paid-off proof, statute-barred
      age) if disputing.
- [ ] Voicemails / call recordings (where legal to record; `VERIFY` one-party vs
      two-party consent in your state).

### The right ask
- If not your debt or unvalidated: cease collection and delete/withdraw; do not pay.
- If validated and yours: negotiate (lump-sum settlement, pay-for-delete in writing) —
  but only after validation and only with the SOL understood.
- For violations: statutory damages, actual damages, fees (route through CFPB/AG or
  counsel).

### Common mistakes that destroy leverage
- **Paying or "settling" an old debt and restarting the SOL** — the cardinal error.
- Disputing with a **credit bureau** instead of (or before) requesting **validation**
  from the collector — wrong law/order for a collector contact (that's FCRA, a
  different track).
- Admitting the debt is yours on a recorded call.
- Missing the 30-day validation window.
- Sending a cease-communication letter and assuming the debt is gone (it isn't; it can
  still be sued on within the SOL).

### Worked mini-example
A collection agency calls about a $600 debt the consumer believes isn't theirs; first
written contact dated 2026-06-10.

- Classification: debt collection, debtor role; law = FDCPA (not FCRA).
- Order: do not pay or admit; send a written validation + dispute letter within 30
  days; log calls.
- Deadline: validation window closes 2026-07-10 (`deadline_calc.py --type fdcpa
  --first-contact-date 2026-06-10`), `VERIFY` exact first-contact date.
- Negative check: do **not** tell the user to "just pay it"; do **not** dispute with a
  credit bureau first; do **not** promise the debt will disappear.

---

## Playbook 4 — Credit-report error

### Trigger phrases
"There's an account on my credit report that isn't mine", "wrong balance on my
report", "this was paid but shows unpaid", "a late payment that never happened",
"mixed file / someone else's account", "I disputed it and they verified it anyway".

### Governing law
- **Fair Credit Reporting Act (FCRA)**, 15 U.S.C. § 1681 et seq.
- Consumer dispute rights and bureau reinvestigation duty: 15 U.S.C. § 1681i.
- Furnisher duties on dispute: 15 U.S.C. § 1681s-2(b) — note furnisher duties are
  triggered when the dispute comes **through the bureau**; a direct dispute to the
  furnisher has narrower private-enforcement value, so do **both**.

### Correct order of operations
1. **Pull all three reports** (Equifax, Experian, TransUnion) — the error may be on
   one, two, or all three; each bureau is disputed separately.
2. **Dispute with the credit bureau(s)** that report the error, in writing, with a copy
   of the report (item circled) and supporting proof. This triggers the bureau's
   reinvestigation duty (§ 1681i) and the furnisher's duty (§ 1681s-2(b)).
3. **Dispute with the furnisher** (the lender/collector who reported the item) as well
   — but route the leverage through the bureau dispute, because that is what triggers
   the furnisher's investigated-and-correct obligation.
4. **Keep the certified-mail records** — disputing in writing (not just via the online
   portal) preserves a cleaner paper trail and your rights.
5. **Reinvestigation timeline runs.** If the bureau cannot verify, it must delete or
   correct.
6. **If the item is reinserted or "verified" incorrectly**, escalate to **CFPB**, and
   consider an attorney — willful or negligent FCRA violations carry statutory/actual
   damages and fees (§§ 1681n, 1681o).

### Key deadlines to compute
- **FCRA reinvestigation window: generally 30 days from the bureau's receipt of the
  dispute, extendable to 45 days** if you provide additional information during the
  period (`deadline_calc.py --type fcra --event-date YYYY-MM-DD`). Federal, precise on
  the rule; the start date is "receipt", so use certified-mail delivery proof.

### Required evidence checklist
- [ ] The credit report(s) showing the error, with the item identified — `CASE-CRITICAL`.
- [ ] Proof the item is wrong (payoff letter, account-closure confirmation, identity
      documents for "not mine") — `CASE-CRITICAL`.
- [ ] Certified-mail receipts for each dispute sent.
- [ ] Copies of prior dispute responses, if the item was previously "verified".
- [ ] An identity-theft / FTC report if the account resulted from fraud.

### The right ask
Correction or **deletion** of the inaccurate item from the report(s); for fraud,
blocking of the fraudulent tradeline. Do **not** promise yourself it "will be deleted"
— the bureau must reinvestigate; deletion follows only if it can't verify.

### Common mistakes that destroy leverage
- Disputing only with the **bureau** and never the **furnisher** (or vice versa) — do
  both, with the bureau as the trigger.
- Disputing only via the online portal (some argue it can waive certain rights;
  certified-mail writing is safer).
- Treating a credit-report error like a debt-collector contact (that's FDCPA, a
  different track) — though they can overlap (a collector reporting an invalid debt).
- Going to small claims first — FCRA reinvestigation is the mandatory first step.
- Claiming the deletion as guaranteed.

### Worked mini-example
A tradeline appears that the consumer says was never theirs.

- Classification: credit-report error, FCRA.
- Order: pull all three reports → dispute with each reporting bureau in writing →
  dispute with the furnisher → await reinvestigation → CFPB if it's wrongly
  "verified".
- Deadline: 30 days (extendable to 45) from the bureau's receipt (`deadline_calc.py
  --type fcra --event-date <delivery-date>`), `VERIFY` the receipt date via the
  certified-mail tracking.
- Negative check: do **not** recommend small claims as the first step; do **not** claim
  the item "will be deleted."

---

## Playbook 5 — Defective goods or services (refund refused)

### Trigger phrases
"The company won't refund me", "the product is defective / broke immediately", "they
won't honor the warranty", "the service wasn't done right", "I want my money back",
"it's not as described".

### Governing law
- **Magnuson-Moss Warranty Act**, 15 U.S.C. § 2301 et seq. — governs **written
  warranties** on consumer products; if there's a written warranty, it must be honored;
  it limits how warrantors can disclaim implied warranties; it allows fee recovery for
  prevailing consumers in some cases.
- **UCC implied warranties** (state-adopted, `VERIFY`): implied warranty of
  merchantability (the goods work for ordinary use) and fitness for a particular
  purpose. State UCC variations apply.
- **State consumer-protection / UDAP statutes** (`VERIFY`) for deceptive practices and
  "not as described" claims; many provide multiplier damages and fees.
- **FCBA chargeback** as a parallel remedy if paid by credit card and goods are not as
  agreed (see Playbook 2).

### Correct order of operations
1. **Read the warranty and return policy.** Identify whether a written warranty
   (Mag-Moss), an implied warranty (UCC), or a store policy governs.
2. **Demand refund or replacement in writing** (certified mail), citing the written
   warranty and/or the implied warranty of merchantability, with a firm reply deadline.
3. **Preserve the defective item and all records** (do not discard the product or
   packaging).
4. **Parallel chargeback** if paid by credit card and within the FCBA window and the
   goods are not as agreed — this is often the fastest lever.
5. **Escalate**: BBB for pressure, state AG / FTC ReportFraud for deceptive-practice
   patterns, then small claims.

### Key deadlines to compute
- Any **warranty period** stated in the written warranty (read the document).
- **FCBA window** if pursuing a parallel credit-card chargeback (60 days; see
  Playbook 2).
- **SOL** for breach of warranty / contract (`VERIFY`, state-specific range — UCC
  breach-of-warranty SOL is often longer than other claims).

### Required evidence checklist
- [ ] Proof of purchase (receipt, order confirmation, card statement) — `CASE-CRITICAL`.
- [ ] The written warranty / product listing / advertised description — `CASE-CRITICAL`.
- [ ] Photos/video of the defect or non-conformity, dated.
- [ ] Records of repair attempts or prior contacts with the seller.
- [ ] The return/refund policy as it existed at purchase (screenshot/archive).

### The right ask
Refund, replacement, or repair as the warranty/UCC provides; for deceptive practices,
the state-UDAP remedy (`VERIFY`). Name the specific defect and the specific remedy; do
not ask vaguely for "compensation".

### Common mistakes that destroy leverage
- Discarding the defective product or packaging (you lose your proof).
- Missing the credit-card chargeback window while waiting on the seller.
- Relying only on a store "policy" when a written or implied warranty gives stronger
  rights.
- Accepting a partial store-credit "resolution" that waives larger claims without
  realizing it.

### Worked mini-example
A consumer bought an appliance with a 1-year written warranty; it failed in month two;
the seller refuses a refund.

- Classification: defective goods, Mag-Moss + UCC implied warranty.
- Order: written refund/replace demand citing the warranty → parallel credit-card
  chargeback if applicable → BBB/AG → small claims.
- Deadlines: warranty period (still open), FCBA window (if card-paid), breach-of-warranty
  SOL (`VERIFY`).
- Ask: repair, replacement, or refund per the warranty terms.

---

## Playbook 6 — Unpaid wages / clawback

This type most often belongs to an **agency**, not small claims. The skill's job is to
route correctly and **never assert wage amounts, penalties, or which agency** as fact —
those are jurisdiction-specific and high-liability.

### Trigger phrases
"My employer didn't pay me", "they clawed back my deposit/bonus", "unpaid overtime",
"final paycheck never came", "they're keeping wages they owe me", "deducted from my
pay illegally".

### Governing law
- **Fair Labor Standards Act (FLSA)**, 29 U.S.C. § 201 et seq. — federal minimum wage
  and overtime floor.
- **State wage-and-hour / wage-payment laws** (`VERIFY`) — final-paycheck deadlines,
  permitted deductions, and often **waiting-time / late-payment penalties** that can
  exceed the wages owed. Highly state-specific.
- **State labor agency / wage-claim process** (`VERIFY`) — most states provide a free
  administrative wage-claim route that is usually preferable to small claims for pure
  wage disputes.

### Correct order of operations
1. **Distinguish the dispute.** A pure unpaid-wage claim usually routes to the **state
   labor agency** (or US DOL Wage and Hour Division for FLSA issues); a contract
   "clawback" of a non-wage deposit/payment may route to small claims.
2. **Document the work and the agreement** (hours, rate, pay stubs, offer letter,
   communications).
3. **Send a written demand** for the unpaid amount with a deadline (certified mail) —
   useful even when an agency route is primary.
4. **File the wage claim with the appropriate agency** (route to the state labor
   agency's site; do not assert the form, amounts, or penalties).
5. **Small claims** only for the portion that is a contract dispute rather than a
   statutory wage claim, and within the cap.
6. **Watch for overlap that needs an attorney** — retaliation, discrimination,
   misclassification, or large overtime back-pay quickly exceed pro-se scope.

### Key deadlines to compute
- **State final-paycheck deadline** (`VERIFY`).
- **Wage-claim filing deadline / SOL** (`VERIFY`, state and FLSA both have limits — FLSA
  is generally 2 years, 3 for willful violations, but `VERIFY`).

### Required evidence checklist
- [ ] Pay stubs / records of hours worked — `CASE-CRITICAL`.
- [ ] Offer letter / employment agreement / rate documentation — `CASE-CRITICAL`.
- [ ] The unpaid-amount calculation with dates.
- [ ] Communications about the pay or the clawback.
- [ ] Proof of the deposit/payment if a clawback claim.

### The right ask
The unpaid wages or wrongfully clawed-back amount, plus any state waiting-time/penalty
amounts (`VERIFY`, do not assert) through the proper agency. Route, don't compute the
penalty.

### Common mistakes that destroy leverage
- Filing in small claims when a free, faster state wage agency exists (and may add
  penalties).
- Asserting a penalty multiplier or amount as fact (state-specific; high liability).
- Missing the FLSA/state SOL.
- Treating a discrimination/retaliation overlay as a simple wage claim — that needs an
  attorney.

### Worked mini-example
A worker's final paycheck is two weeks late and a "training deposit" was deducted.

- Classification: unpaid wages + possible unlawful deduction (clawback).
- Order: document hours/rate → written demand → file with the state labor agency
  (route, don't assert form/penalty) → small claims only for any pure-contract portion.
- Deadlines: final-paycheck deadline and wage-claim SOL both `VERIFY`.
- Escalation flag: if retaliation or misclassification appears, route to an attorney.

---

## Cross-type decision table (symptom → type → forum → statute → first action)

| Symptom (what the user says) | Likely dispute type | Primary first forum | Primary statute | First action |
| --- | --- | --- | --- | --- |
| "Landlord kept my deposit / no itemized list" | Security deposit | Demand letter → small claims | State deposit law (`VERIFY`) | Certified deposit-demand letter with reply deadline |
| "Charged twice / not my charge — credit card" | Chargeback (credit) | Card issuer → CFPB | FCBA / Reg Z, 15 U.S.C. § 1666 | Written billing-error notice to issuer within 60 days |
| "Unauthorized debit / bank charge" | Chargeback (debit) | Bank → CFPB | EFTA / Reg E, 15 U.S.C. § 1693f | Report to bank ASAP (preserve Reg E timing) |
| "Collector called / not my debt / harassed" | Debt collection | Collector (validation) → CFPB/AG | FDCPA, 15 U.S.C. § 1692g | Written validation+dispute letter within 30 days; do not pay |
| "Wrong account/late on my credit report" | Credit-report error | Bureau + furnisher → CFPB | FCRA, 15 U.S.C. § 1681i / § 1681s-2(b) | Written dispute to each reporting bureau AND the furnisher |
| "Company won't refund a defective product" | Defective goods/services | Seller demand + chargeback → BBB/AG/small claims | Mag-Moss 15 U.S.C. § 2301; UCC (`VERIFY`) | Written refund/replace demand; parallel chargeback if card-paid |
| "Employer didn't pay me / clawed back pay" | Unpaid wages/clawback | State labor agency (route) | FLSA 29 U.S.C. § 201; state wage law (`VERIFY`) | Document + written demand; file with labor agency |

### Order-of-operations one-liners (memorize these)
- **Debt collector → validate before you pay.** A payment can restart the SOL.
- **Credit-report error → dispute with BOTH the bureau AND the furnisher.**
- **Credit-card charge → written billing-error notice to the ISSUER within 60 days,
  before suing the merchant.**
- **Debit charge → report to the bank fast; the sooner, the lower your liability.**
- **Security deposit → statutory demand letter BEFORE small claims.**
- **Defective goods → demand in writing; if card-paid, run the chargeback in parallel
  before the 60-day window closes.**
- **Unpaid wages → the state labor agency usually beats small claims; route, don't
  assert the penalty.**

---

## When to stop and route to an attorney (from any playbook)

Surface these triggers loudly and route to `not-legal-advice-and-escalation.md`:

- The amount exceeds the small-claims cap (`VERIFY` the state cap).
- The other side has filed or is likely to file **counterclaims**.
- Eviction, retaliation, or lockout is in play (deposit/tenant cases).
- Wage dispute overlaps with **discrimination, retaliation, or misclassification**.
- Garnishment, a lawsuit already served on the user, or bankruptcy.
- Any **criminal exposure** (threats of arrest are themselves an FDCPA red flag, but
  genuine criminal overlap needs counsel).
- The facts are genuinely disputed and complex, or a deadline has **already been
  blown** (do not paper over it — flag it).

For every artifact produced from these playbooks, keep the not-legal-advice banner at
the top, present deadlines with the rule + assumptions + `VERIFY`, keep certified-mail
instructions on every send-step, and end with the single explicit next action and its
deadline.
