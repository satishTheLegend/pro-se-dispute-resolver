# Small-Claims Playbook

> **NOT LEGAL ADVICE.** This is a self-help organizer, not a lawyer. It does not
> practice law, does not guarantee any outcome, and does not file anything for
> you. It PREPARES; you DECIDE and ACT. Court rules, dollar caps, filing fees,
> service methods, and statutes of limitations vary by state and county — every
> value marked **`VERIFY`** must be confirmed against your local court's website
> or clerk before you rely on it.

**Load this file at Phase 7 (Small-Claims Package).** It assumes Phases 0–6 are
done: the dispute is classified, the governing law and forum order are mapped,
deadlines are computed (with `VERIFY` flags), the chronology and exhibit index
exist, the strength/remedy assessment is recorded, the first letter was sent, and
escalation (regulator/BBB) is either complete or recorded as bypassed. If those
gates are not met, go back — small claims is the LAST rung of the ladder, not the
first.

---

## 0. When small claims is (and is not) the right move

Small claims exists for low-dollar money disputes between people and businesses,
without lawyers, with simplified rules and a fast hearing. It is the right tool
when ALL of these are true:

- You want **money** (or, in some states, return of specific property). Small
  claims generally cannot order a company to "fix your credit," issue an
  injunction, or punish a defendant — it awards a money judgment.
- The amount is **within your state's small-claims cap** (`VERIFY` — caps range
  roughly from $2,500 to $25,000 depending on the state; some states have a lower
  cap for entities/landlords than for individuals).
- The **statute of limitations is still open** (`VERIFY` against your state — see
  `statute-of-limitations-and-deadlines.md`; this is the single highest-liability
  number in the whole case).
- You already **sent a demand and gave a deadline** (Phase 5), and either it
  lapsed or was refused. Many courts expect — and some states require — a demand
  first.
- The defendant has **assets or income** so a judgment is collectible. A judgment
  against a defunct shell company is a worthless piece of paper.

Small claims is the WRONG tool — route to an attorney or another forum — when:

- The amount **exceeds the cap** and you do not want to waive the excess.
- The defendant has filed (or is likely to file) a **counterclaim** that exceeds
  the cap or raises complex issues.
- The dispute involves **eviction, retaliation, garnishment, bankruptcy,
  discrimination, personal injury, or possible criminal exposure** — see
  `not-legal-advice-and-escalation.md`.
- A **federal statutory remedy** (FCRA/FDCPA actual + statutory damages + attorney
  fees) is large enough that federal or state civil court with counsel beats small
  claims. Small-claims judges often will not award the fee-shifting these statutes
  authorize.
- You are the **defendant** being sued. This playbook is written for the plaintiff
  (the person bringing the claim); a defendant's strategy is different and should
  be reviewed with counsel or legal aid.

> **Waiving the excess:** If your loss is $7,200 and the cap is $5,000, you may
> sue for $5,000 and **waive** the remainder, OR sue in a higher court. You cannot
> split one claim into two cases to dodge the cap (impermissible "claim
> splitting"). Decide deliberately and record the choice in `case.json`.

---

## 1. Pre-filing checklist (the gate for Phase 7)

Do NOT file until every box is checked or consciously waived. Each maps to a
`case.json` field so the phase gate is auditable, not vibes.

| # | Check | How to confirm | Ledger field | If it fails |
|---|-------|----------------|--------------|-------------|
| 1 | SOL still open | `deadline_calc.py` output for `sol`, then `VERIFY` against state statute | `deadlines[].sol` | STOP. If close to expiry, prioritize filing immediately; if expired, route to attorney (revival/tolling is fact-specific). |
| 2 | Amount within cap | State small-claims cap (`VERIFY` court site) vs `case.json.amount` | `small_claims.cap`, `amount` | If over, decide: waive excess, or higher court + attorney. |
| 3 | Demand already sent | `sent_log[]` has the Phase-5 letter + its deadline | `sent_log` | Send the demand first (Phase 5). Many courts require/expect it. |
| 4 | Defendant correctly named | See §2 — legal entity, not nickname/DBA alone | `small_claims.defendant_legal_name` | Look up the entity (§2). A wrong name can void the judgment. |
| 5 | Correct venue/court | County of defendant's residence/business, where the contract was performed, or where the harm occurred (`VERIFY` local rule) | `small_claims.court` | Filing in the wrong county risks dismissal/transfer. |
| 6 | Defendant is collectible | Do they have a job, property, bank account, ongoing business? | `small_claims.collectibility_note` | A judgment you can't collect is worthless; reconsider. |
| 7 | Evidence assembled | Exhibit index complete; copies made (§4) | `evidence_gaps[]` empty of case-critical gaps | Close case-critical gaps first (Phase 3). |
| 8 | Fee + fee-waiver plan | Filing fee looked up; fee-waiver form if low-income (`VERIFY`) | `small_claims.filing_fee` | Look up fee on court site; request a waiver (in forma pauperis) if eligible. |

> **Exit gate for Phase 7:** the `small-claims/` folder contains the claim
> narrative, the service-of-process checklist, the evidence binder index, and the
> hearing script — and `case.json.small_claims` is populated. Then surface the
> single next action and its deadline (Rule 15).

---

## 2. Naming the defendant correctly (the silent case-killer)

A judgment against the wrong legal person is unenforceable. Get the name exactly
right BEFORE filing.

- **Individual:** full legal name. If they use a business name, sue them
  individually AND as "doing business as" (e.g., *Jane Q. Smith, dba Smith
  Handyman Services*).
- **Sole proprietor / DBA:** the human owner is liable; name the human and the
  DBA. A DBA is not a separate legal entity.
- **LLC or corporation:** sue the **exact registered entity name** (e.g., *Acme
  Property Management, LLC*), not the brand/sign name. Find it via your **Secretary
  of State business-entity search** (`VERIFY` — free in most states). Record the
  entity's **registered agent** address — that is usually who you serve.
- **Landlord:** the deposit obligation may run to the **property owner**, the
  **management company**, or both. Check the lease for the named landlord and the
  county property records for the owner. When in doubt, name both and let the court
  sort it out (or `VERIFY` the local rule on naming).
- **Large company:** use the registered agent on file with the Secretary of State,
  not the customer-service address.

> **Worked check:** Lease says "ABC Realty." Secretary of State shows the legal
> entity is *ABC Realty Group, LLC*, registered agent *CorpServ Inc., 100 Main St,
> Suite 200, [City], [State]*. Sue *ABC Realty Group, LLC*; serve the registered
> agent. Note the discrepancy in your chronology so the judge isn't confused.

---

## 3. Filing guidance (route to the court — do not assert fees or forms)

The skill does **not** assert your state's filing fee, form numbers, or cap. It
tells you how to find them and what to expect.

**How to find the right court and its rules:**

1. Search `"[your county] small claims court"` and use the **official `.gov`
   court site** (or your state judicial-branch site). Ignore ad/law-firm sites.
2. Identify the correct **venue** (which county): typically where the defendant
   lives or does business, where the contract was signed/performed, or where the
   damage occurred. `VERIFY` the local venue rule.
3. Find the **claim form** (often called "Statement of Claim," "Plaintiff's
   Claim," "SC-100," "DC-840," etc. — varies by state). Most courts have fillable
   PDFs and instructions.
4. Find the **filing fee** and the **fee-waiver** path. Fees commonly scale with
   the claim amount. If low-income, ask the clerk for the fee-waiver / *in forma
   pauperis* form (`VERIFY` eligibility).
5. Note the **cap** and confirm your amount fits (or that you are waiving the
   excess deliberately).
6. Ask the clerk (clerks answer procedure questions, not legal questions):
   *"What's the filing fee, how do I serve the defendant, and how soon is a
   hearing usually set?"*

**Filing options:** many courts now accept **e-filing**; others require in-person
or mail filing. Keep a **stamped/file-marked copy** of everything you file — that
copy is your proof you filed and your reference for the case number and hearing
date.

**Costs you can usually ask the court to add to your judgment** (`VERIFY` per
state): the filing fee and the service-of-process cost. Generally you **cannot**
recover your own time or attorney fees in small claims — unless a statute or the
contract shifts fees (note this in the claim if applicable).

---

## 4. Service of process (the #2 case-killer after naming)

Filing starts the case; **service** is how the defendant is legally notified.
If service is defective, the case is dismissed or the judgment is voided — even if
you would have won. Treat service as a hard requirement, not a formality.

**Common methods (availability varies — `VERIFY` local rule):**

| Method | What it is | Pros | Watch-outs |
|--------|-----------|------|------------|
| Sheriff / marshal | Court's officer serves the papers | Reliable, hard to challenge | Has a fee; can take time |
| Certified mail, return receipt | Court or clerk mails; signed receipt = proof | Cheap, simple | Defendant may refuse/ignore; some states require the clerk (not you) to mail |
| Private process server | Licensed individual serves | Fast, persistent | Costs more; get the affidavit |
| Personal service by a non-party adult | Any adult who is not a party hands it over | Cheap | Must be 18+, not you; must file proof |

**Rules that trip people up:**

- **You usually cannot serve the papers yourself.** A party to the case is
  typically barred from effecting service. Use a third party, the sheriff, or
  certified mail through the court.
- **Serve the right person/agent.** For an entity, serve the **registered agent**
  (§2). Handing papers to a cashier is often not valid service on the company.
- **Within the deadline.** Service must be completed and **proof filed** before the
  hearing, by the court's deadline (`VERIFY`). Late service = continued or
  dismissed case.
- **File the proof.** The server completes a **proof/affidavit of service** (or you
  file the signed certified-mail receipt). **No proof on file = the court treats
  the defendant as un-served**, and your hearing may not go forward.
- **If service fails** (defendant evades, address is wrong): you may need an
  alternate method (`VERIFY` — e.g., service by posting/publication with court
  permission). Update the defendant's address from the Secretary of State or
  property records and try again.

> **Checklist — service is "done" only when:** correct legal name served → correct
> agent/address → permitted method → before the deadline → **proof of service
> filed with the court**. Record the service date and method in
> `case.json.small_claims.service`.

---

## 5. Evidence rules and the binder structure

The hearing is short (often 5–15 minutes). The judge decides on **what you can
show**, not what you feel. Organize so the judge can find any exhibit in seconds.

### 5.1 What to bring — and how many copies

Bring **three copies** of every exhibit and your claim:

1. one for the **judge**,
2. one for the **defendant** (you must let them see what you submit),
3. one for **yourself** (annotated with your talking points).

Keep **originals** in a separate folder; hand up copies, show the original only if
the judge questions authenticity.

### 5.2 Exhibit labeling and the binder

- Label exhibits **Exhibit A, B, C…** (mirror the `exhibits/EXHIBIT-INDEX.md` from
  Phase 3). Use the SAME labels in your hearing script so "Exhibit C" always means
  the same document.
- Put a one-page **Exhibit Index** on top: label → description → date → what it
  proves. The judge will thank you.
- Order exhibits **chronologically** or **by element of your claim** — whichever
  tells the cleanest story. Tab or number the pages.

**Binder structure (the `small-claims/` evidence binder):**

```
small-claims/
├── 00-claim-narrative.md          # the facts→law→ask statement (§6)
├── 01-exhibit-index.md            # label → description → date → proves
├── 02-hearing-script.md           # opening, walk-through, ask (§7)
├── 03-anticipated-defenses.md     # defense → your response (§7.4)
├── exhibits/
│   ├── A-lease-agreement.pdf
│   ├── B-move-out-photos/
│   ├── C-certified-demand-letter+receipt.pdf
│   ├── D-bank-record-deposit-paid.pdf
│   └── ...
└── service/
    └── proof-of-service.pdf
```

### 5.3 Authentication and hearsay — in plain English

Small claims relaxes the formal rules of evidence, but two ideas still matter:

- **Authentication = "this is what I say it is."** Be ready to say where a document
  came from and how you know it's genuine. ("This is the lease I signed; that's my
  signature." "This is the bank statement I downloaded from my account.")
- **Hearsay = an out-of-court statement offered to prove the thing it asserts.**
  Plain version: *bring the person who knows, not a note about what they said.* A
  text/email **you exchanged with the defendant** is generally usable (it's the
  other party's own statement, or it shows notice). A letter from a friend saying
  "the apartment looked clean" is weak — bring the **friend** as a witness, or get
  a **photo with a date**. Small-claims judges are lenient, but **first-hand
  evidence beats second-hand every time.**

**Strongest evidence types, in order:**

1. **The contract / lease / terms** (the obligation).
2. **Proof you performed / paid** (bank records, receipts, cleared checks).
3. **Dated photos/video** (condition, damage, defect).
4. **Written communications with the defendant** (their admissions, refusals,
   promises) — email/text/letters.
5. **The certified demand letter + return receipt** (proves notice and their
   non-response).
6. **A neutral third-party witness** present at the hearing (or a signed,
   first-hand declaration if your court allows written statements — `VERIFY`).
7. **An itemized estimate/invoice** for repair/replacement cost (the number you're
   claiming).

> **Gap warning (carry over from Phase 3):** if you have no proof of payment, no
> dated notice, or no signed contract, flag it LOUDLY now — these are
> case-critical. A confident story with no documents loses to a weaker story with
> receipts.

---

## 6. Claim narrative template (facts → law → ask)

The claim narrative is the spine: it's what you put on the claim form's
"why are you suing" box (kept short there), what you expand in your binder, and
what your opening tracks. Structure every claim the same way: **what was owed →
what they did wrong → what you're entitled to → the exact number.**

```
NOT LEGAL ADVICE — self-prepared by the plaintiff.

CLAIM NARRATIVE

Plaintiff: {{YOUR FULL LEGAL NAME}}
Defendant: {{DEFENDANT EXACT LEGAL NAME, dba if any}}
Amount claimed: ${{PRINCIPAL}} plus ${{FILING_FEE}} filing fee and
                ${{SERVICE_COST}} service cost = ${{TOTAL}}  (VERIFY recoverable costs)

1. THE RELATIONSHIP / OBLIGATION
   On {{DATE}}, {{plaintiff and defendant entered into ___ / plaintiff paid ___}}.
   {{Cite the lease clause / the receipt / the terms — Exhibit A.}}

2. WHAT THE DEFENDANT WAS REQUIRED TO DO
   The defendant was required to {{return the $___ deposit / refund the duplicate
   charge / deliver a working product}} by {{DATE/within ___ days}}.
   {{If a statute sets the duty, name it plainly — e.g., the state security-deposit
   statute requires return within ___ days (VERIFY).}}

3. WHAT THE DEFENDANT DID WRONG
   The defendant {{kept $___ without an itemized statement / refused the refund /
   delivered a defective ___}}. See Exhibits {{B, C}}.

4. WHAT I DID (PRESERVING LEVERAGE)
   On {{DATE}} I sent a written demand by certified mail (Exhibit C, return
   receipt attached) giving the defendant until {{DATE}} to {{resolve}}. The
   defendant {{did not respond / refused}}.

5. THE HARM AND THE NUMBER
   I am owed ${{PRINCIPAL}}, calculated as {{show the math: deposit $1,800 minus
   $0 valid deductions = $1,800}}. {{If the statute provides a penalty/multiplier,
   note it as VERIFY — do NOT assert a multiplier you cannot ground for this
   state.}}

6. THE ASK
   I ask the court to enter judgment for ${{TOTAL}} against the defendant, plus
   recoverable costs.
```

**Rules for the narrative (leverage preservation):**

- **State facts, not feelings.** "The deposit was due within X days and was not
  returned" — not "the landlord was a nightmare."
- **Never concede a defense.** Don't volunteer that "maybe there was a little
  damage." If there's a real dispute, address it in your *anticipated defenses*,
  not your opening.
- **Show the math.** The judge needs a clean number tied to a document.
- **Do not assert state-specific penalties/multipliers as fact** — flag them
  `VERIFY` and let the user confirm the state statute. Asserting a fabricated
  multiplier is exactly the UPL/correctness trap this skill avoids.

---

## 7. Plain-English hearing script

The hearing is fast and conversational. The judge wants the **story, the
evidence, and the number** — calmly, in order. Read the room, not a speech.

### 7.1 Before you walk in

- Arrive early; check in with the clerk; confirm your courtroom.
- Bring the binder, the three copies, originals, and a **one-page outline** you
  can glance at.
- Dress neat; silence your phone; address the judge as **"Your Honor."**
- If the defendant offers a fair settlement in the hallway, you may take it — a
  collected dollar beats a contested judgment. Get any settlement **in writing**.

### 7.2 Opening (30–60 seconds)

```
"Your Honor, my name is {{NAME}}, I'm the plaintiff. This is a {{deposit /
billing / refund}} dispute for ${{AMOUNT}}. Briefly: on {{DATE}} I {{paid a
$1,800 deposit / was charged twice / bought a ___}}. The defendant was required
to {{return it / refund it / deliver a working ___}} and did not. I sent a
certified demand on {{DATE}}; they did not resolve it. I have documents for each
point and I'll keep it short."
```

### 7.3 Fact walk-through tied to exhibits (2–4 minutes)

Walk the timeline, handing up each exhibit AS you reach it:

```
"First, the obligation — Exhibit A is the {{lease/receipt}}; it shows {{the $1,800
deposit / the price}}.
Second, that I performed — Exhibit D is my bank record showing the deposit was
paid in full.
Third, the breach — Exhibit B is dated move-out photos showing the unit clean; the
defendant provided no itemized deduction statement.
Fourth, notice — Exhibit C is my certified demand letter and the signed return
receipt; the deadline passed with no response.
So the amount owed is ${{AMOUNT}}, calculated as {{the math}}."
```

Then stop. Don't over-talk. Answer the judge's questions directly; if you don't
know, say so.

### 7.4 The ask (one sentence)

```
"I'm asking the court to enter judgment for ${{TOTAL}} — the ${{PRINCIPAL}} owed
plus the filing and service costs. Thank you, Your Honor."
```

### 7.5 Anticipated counterarguments table

Prepare a calm, one-line response to each likely defense. Put these in
`03-anticipated-defenses.md` and glance at them — do NOT raise them in your
opening (don't argue against yourself).

| Dispute type | Defendant's likely defense | Your prepared response (tie to an exhibit) |
|--------------|---------------------------|--------------------------------------------|
| Security deposit | "We kept it for cleaning/damage." | "No itemized statement was provided as required (VERIFY state rule); Exhibit B is dated move-out photos showing the unit clean. The defendant has no receipts or photos of damage." |
| Security deposit | "We mailed the statement / it's late but coming." | "Nothing was received by the statutory deadline; Exhibit C shows my demand went unanswered. The duty runs from move-out, not from today." |
| Duplicate/erroneous charge | "You authorized both charges." | "Exhibit E shows two identical charges, same amount, same date, one transaction. I disputed the duplicate in writing within the billing-error window (Exhibit F)." |
| Defective product | "It worked when sold / you broke it." | "Exhibit G is dated photos/video of the defect on arrival; Exhibit H is the seller's refusal. Under the warranty (VERIFY), it had to {{work / be repaired or replaced}}." |
| Refund refused | "Our policy is no refunds." | "A posted no-refund policy doesn't override {{the express warranty / the agreed terms in Exhibit A}}. The product/service was not as promised (Exhibit G)." |
| Any | "I never got proper notice." | "Exhibit C is the certified demand with the signed return receipt dated {{DATE}}; service of this suit was completed per the proof on file." |
| Any | "The amount is wrong / too high." | "The number is documented: {{show the math}}, supported by Exhibit {{D/estimate}}. I'm not claiming anything I can't show." |
| Any | Counterclaim ("you owe ME") | "That's a separate matter; I dispute it. [If the counterclaim is large/complex, this may exceed pro-se scope — note attorney-escalation.]" |

> If a counterclaim is filed that exceeds the cap or raises complex issues, that's
> an **attorney-escalation trigger** — flag it (see
> `not-legal-advice-and-escalation.md`).

---

## 8. What judges want (and courtroom conduct)

Judges hear dozens of these a day. You win attention — and credibility — by being
the **organized, calm, documented** party.

**What judges want:**

- A **clean story in order**: obligation → performance → breach → notice → number.
- **Documents over adjectives.** Show, don't characterize.
- **A specific, supportable number.** "About a thousand-ish" loses; "$1,800, here's
  the receipt" wins.
- **Proof you tried to resolve it** (the certified demand) — it shows good faith
  and that suing was a last resort.
- **Brevity.** Answer what's asked; stop talking when you're done.
- **Respect and honesty.** If a fact cuts against you, acknowledge it briefly and
  explain — getting caught hiding it is fatal to credibility.

**Courtroom conduct basics:**

- Stand when the judge enters/addresses you; say "Your Honor."
- **Never interrupt** the judge or the defendant. Take notes; respond when it's
  your turn.
- Speak to the **judge**, not to the defendant; don't argue across the aisle.
- No new exhibits sprung at the last second without a copy for the other side.
- Keep emotion out — the calm party reads as the credible party.

---

## 9. After the hearing — judgment and collection

Winning a judgment is **not** the same as getting paid. Plan for collection
before you file.

- **If you win:** the court enters a money judgment. Ask the clerk how/when it's
  entered and whether the defendant has an appeal/payment window (`VERIFY`).
- **The defendant doesn't automatically pay.** If they don't, you become a
  **judgment creditor** and must collect — tools include **wage garnishment**,
  **bank levy**, **property liens**, or a **debtor's examination** (court-ordered
  questioning about assets) (`VERIFY` — these are state-specific and add steps).
- **Voluntary payment plan:** offering a payment plan often collects faster than
  forced collection. Get it in writing; reserve the right to enforce the full
  judgment if they default.
- **Interest:** judgments often accrue statutory interest (`VERIFY` rate).
- **If you lose:** check whether your state allows the **plaintiff** to appeal and
  the deadline (some states bar plaintiff appeals or require a new trial)
  (`VERIFY`). Weigh whether re-litigating is worth it.
- **Collection difficulty is an attorney-escalation/economic-reality flag.** If the
  defendant is judgment-proof (no assets, no income, no business), a judgment may
  be uncollectible — factor this in before spending the filing fee.

---

## 10. Worked example — withheld security deposit small-claims package

**Facts (from `case.json`):** Tenant in [State]; moved out 2026-04-15, left unit
clean; landlord *ABC Realty Group, LLC* kept the entire $1,800 deposit, provided
no itemized statement, and ignored a certified demand sent 2026-05-20 (deadline
2026-06-04, no response). State security-deposit return deadline and any
penalty/multiplier = **`VERIFY`** (state-specific). SOL = **`VERIFY`** (open;
well within range). Amount $1,800 is within the small-claims cap (`VERIFY`).

**Pre-filing checklist:** SOL open `VERIFY` ✔ · $1,800 ≤ cap `VERIFY` ✔ · demand
sent (in `sent_log`) ✔ · defendant named as *ABC Realty Group, LLC*, serve
registered agent (Secretary of State lookup) ✔ · venue = county of the rental
property `VERIFY` ✔ · evidence assembled ✔ · filing fee looked up + fee-waiver if
eligible `VERIFY` ✔.

**Exhibit index:**

| Label | Document | Date | Proves |
|-------|----------|------|--------|
| A | Signed lease (deposit clause) | 2025-04-01 | $1,800 deposit obligation |
| B | Move-out photos (timestamped) | 2026-04-15 | Unit returned clean |
| C | Certified demand letter + return receipt | 2026-05-20 | Notice; landlord non-response |
| D | Bank record / cleared deposit check | 2025-04-01 | Deposit was actually paid |
| E | Move-in condition checklist (signed) | 2025-04-01 | Baseline condition, no pre-existing damage |

**Claim narrative (short form for the claim box):**
> "Defendant ABC Realty Group, LLC withheld my $1,800 security deposit after I
> moved out on 2026-04-15 leaving the unit clean (Exhibit B), provided no itemized
> deduction statement, and did not respond to my certified demand of 2026-05-20
> (Exhibit C). I ask for judgment of $1,800 plus filing and service costs. (Any
> state-statute penalty/multiplier — VERIFY — to be argued if applicable.)"

**Hearing script (opening):**
> "Your Honor, I'm [name], the plaintiff. This is a security-deposit dispute for
> $1,800. I paid an $1,800 deposit on my lease — Exhibit A. I moved out April 15
> and left it clean — Exhibit B is dated photos. The landlord kept the full
> deposit, gave me no itemized statement, and ignored my certified demand —
> Exhibit C. I'm asking for judgment of $1,800 plus costs."

**Anticipated defense:** *"We kept it for cleaning."* →
> "No itemized deduction statement was ever provided as required (VERIFY state
> rule), and Exhibit B shows the unit was clean at move-out. The defendant has
> produced no receipts or photos of any damage."

**Next action (Rule 15):** *"File the Statement of Claim against ABC Realty Group,
LLC in [County] small-claims court, pay/seek waiver of the filing fee, and arrange
service on the registered agent — by [the date that keeps you safely inside the
SOL `VERIFY`]."*

---

## 11. Quick reference card

- **Order of the ladder:** demand letter → regulator/BBB (if it fits) → small
  claims. Small claims is last.
- **Three things that void a win:** wrong defendant name, defective service, blown
  SOL. Get all three right first.
- **Bring three copies** of everything (judge, defendant, you) + originals.
- **Show the math.** A documented number beats a confident story.
- **Don't argue against yourself** in the opening; handle defenses from your
  prepared table.
- **Winning ≠ collecting.** Confirm the defendant is collectible before you spend
  the filing fee.
- **Every state-specific value is `VERIFY`** — caps, fees, deadlines, penalties,
  service rules, appeal rights. The skill routes you to the court; it does not
  assert these as legal fact.
- **Carry the banner** on every artifact; surface the single next action and its
  deadline; flag any attorney-escalation trigger the moment it appears.
