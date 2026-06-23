# Letter Templates

**Load this file at Phase 5 (First Formal Action).** It supplies the legally-precise FIRST
letter for each dispute type, with fact slots, citation slots, a leverage-preservation
checklist, and a do-not-say list. Every template is grounded in *federal* law (uniform
nationwide). Where a value is *state-specific* (security-deposit deadline, penalty
multiplier, statute of limitations), the template carries a `{{VERIFY:...}}` slot — never a
hard-coded state number.

> NOT LEGAL ADVICE. This skill is a prep-and-organizer for a person helping themselves. It
> does not practice law, does not guarantee outcomes, and never sends or files anything for
> you. You review every fact and citation, you confirm the address, you mail it, you decide.

---

## 0. How to use this file

1. **Confirm the dispute type and governing law** in `case.json` (`dispute_type`,
   `governing_law[]`) before drafting. Pick the template whose statute matches the *action*
   (see the picker in §1). Drafting a debt-validation letter when the user needs an FCRA
   bureau dispute is the classic order-of-operations error this skill exists to prevent.
2. **Fill every `{{SLOT}}`.** A slot left in the letter is a defect. If a fact is unknown,
   stop and ask the user — do not invent dates, amounts, account numbers, or citations.
3. **Resolve every `{{VERIFY:...}}` slot.** These mark state-specific values. The skill does
   NOT assert a state statute number it cannot ground. Tell the user the lookup procedure
   (see `consumer-law-quickref.md` §State-law handling) and leave the value for them to
   confirm, OR insert the value the user supplies and label it `(confirm against your state
   statute)`.
4. **Keep the banner.** Every generated artifact carries the not-legal-advice banner as its
   first lines (the "FOR THE USER" banner in §2, not the recipient-facing letter body — the
   banner is internal context for the user, stripped before mailing; see §2 note).
5. **Run the leverage-preservation checklist** at the end of each template before declaring
   the letter done. Then run the **send-step human-verification checkpoint** (§13).
6. **Log it.** Write a pending entry to `case.json.sent_log[]`:
   `{letter, date_to_send, method, address, reply_deadline, status:"pending"}`.

---

## 1. Template picker (action → template → statute)

| User's situation | Template (§) | Statute cited | Send to | Reply deadline to set |
| --- | --- | --- | --- | --- |
| Debt collector contacted me; I want proof | §3 Debt-Validation Request | FDCPA 15 U.S.C. § 1692g | The collector | 30 days (their duty), you set a 30-day reply ask |
| "This isn't my debt" / stop contacting me | §4 Dispute + Cease-Communication | FDCPA §§ 1692c(c), 1692g(b) | The collector | 30 days |
| Wrong/false item on my credit report | §5a FCRA Bureau Dispute **and** §5b FCRA Furnisher Dispute (send BOTH) | FCRA 15 U.S.C. §§ 1681i, 1681s-2(b) | The bureau(s) **and** the furnisher | 30 days (45 if you add info) |
| Duplicate/wrong/unauthorized charge on a **credit** card | §6 FCBA Billing-Error Notice | FCBA 15 U.S.C. § 1666; Reg Z 12 C.F.R. § 1026.13 | The **card issuer**, billing-inquiries address | 30 days ack / 2 cycles to resolve |
| Unauthorized/erroneous **debit** card or bank transfer | §7 EFTA/Reg E Error Notice | EFTA 15 U.S.C. § 1693f; Reg E 12 C.F.R. § 1005.11 | Your **bank** | 10 business days (or 45 with provisional credit) |
| Landlord won't return my security deposit | §8 Security-Deposit Demand | State landlord-tenant statute `{{VERIFY}}` | The landlord / property manager | 7–14 days you set, before suit |
| Defective product/service, seller won't refund | §9 Magnuson-Moss / Warranty Demand | Mag-Moss 15 U.S.C. § 2301 et seq.; UCC implied warranty | The seller/manufacturer | 14 days |
| General "pay me or I sue" before small claims | §10 Pre-Suit Demand | (the underlying claim) | The defendant | 10–14 days |

> **Order-of-operations reminders (do NOT skip):** FCRA = dispute with BOTH the bureau and
> the furnisher. Debt = validate BEFORE you pay or admit anything. Chargeback = notify the
> issuer/bank WITHIN the window before any lawsuit. Deposit = statutory demand BEFORE small
> claims. Sending the wrong letter first can waive rights or blow a window.

---

## 2. Universal letter scaffolding

### 2.1 The internal banner (for the user, NOT mailed)

Every artifact this skill produces opens with this block so the user is never confused about
what they're holding. **Strip this banner before mailing** — it is your context, not the
recipient's.

```
================ FOR YOU — NOT PART OF THE LETTER — DO NOT MAIL ================
NOT LEGAL ADVICE. This is a draft you prepared with a self-help organizer. It is
not a lawyer's work product and not a guarantee. Before you send it: (1) verify
every fact, date, dollar amount, and account number; (2) verify the recipient's
correct mailing address; (3) confirm any value marked VERIFY against your state's
statute or your contract; (4) keep a copy and send by certified mail (see §12).
Reply deadline you are setting: {{DEADLINE_DATE}}. You send it. You decide.
===============================================================================
```

### 2.2 The mailed letter header (this DOES go in the envelope)

```
{{YOUR_FULL_NAME}}
{{YOUR_STREET_ADDRESS}}
{{YOUR_CITY}}, {{YOUR_STATE}} {{YOUR_ZIP}}
{{YOUR_EMAIL}}            {{YOUR_PHONE}}

{{DATE_TO_SEND}}

VIA CERTIFIED MAIL, RETURN RECEIPT REQUESTED
Certified Mail No.: {{CERTIFIED_TRACKING_NUMBER}}     (write the number here after you buy it)

{{RECIPIENT_NAME_OR_COMPANY}}
{{RECIPIENT_DEPARTMENT_IF_ANY}}        e.g., "Billing Inquiries Dept." / "Registered Agent"
{{RECIPIENT_STREET_ADDRESS}}
{{RECIPIENT_CITY}}, {{RECIPIENT_STATE}} {{RECIPIENT_ZIP}}

Re: {{SUBJECT_LINE}}
{{ACCOUNT_OR_REFERENCE_LINE}}        e.g., "Account No. ****1234" / "Tenancy at 12 Oak St."
```

**Subject-line convention:** `Re: [Legal hook] — [Account/identifier] — [Your demand in 5 words]`
Examples:
- `Re: Debt Validation Request under 15 U.S.C. § 1692g — Acct ****8842`
- `Re: FCRA Dispute of Inaccurate Information — File/Report No. {{REPORT_NUMBER}}`
- `Re: Billing Error Notice under 15 U.S.C. § 1666 — Card ****1234 — Reverse duplicate charge`
- `Re: Statutory Demand for Return of Security Deposit — Tenancy at {{ADDRESS}}`

### 2.3 The mailed letter footer (reused by all)

```
I am keeping a copy of this letter and proof of mailing. Please direct all
communication about this matter to me in writing at the address above.

Sincerely,

{{YOUR_FULL_NAME}}        (sign above your typed name)

Enclosures: {{LIST_EXHIBITS}}     e.g., "Exhibit A — lease; Exhibit B — move-out photos"
```

> **Tone rule (applies to every template):** firm, factual, unemotional, dated. State what
> the law requires, what you want, and by when. Never insult, never threaten anything you
> cannot lawfully do, never admit fault, never concede a disputed fact.

---

## 3. FDCPA Debt-Validation Request

**Use when:** a debt collector contacted you and you want them to prove the debt before you
do anything. **Best within 30 days of their first communication** — that window triggers the
collector's duty to cease collection until they validate (15 U.S.C. § 1692g(b)). It still
works after 30 days, but you lose the automatic must-pause leverage.

**Send to:** the collector (use the address on their letter; if phone-only, demand a mailing
address first).

```
Re: Debt Validation Request under the Fair Debt Collection Practices Act
Account/Reference No.: {{COLLECTOR_REFERENCE_NUMBER}}
Alleged Creditor: {{ALLEGED_ORIGINAL_CREDITOR}}
Alleged Amount: ${{ALLEGED_AMOUNT}}

To Whom It May Concern:

I am writing in response to your {{communication_type: letter/phone call}} dated
{{DATE_OF_FIRST_CONTACT}} regarding the above-referenced account. This is a request
for validation made pursuant to the Fair Debt Collection Practices Act,
15 U.S.C. § 1692g.

I dispute this debt and request that you validate it. Please provide:
  1. The amount of the alleged debt and an itemized breakdown of the principal,
     interest, and any fees.
  2. The name and address of the original creditor.
  3. A copy of the original signed agreement or other document establishing that I
     am obligated on this debt.
  4. Evidence that you are authorized to collect this debt (the chain of
     assignment from the original creditor to you, if the debt was sold).
  5. Verification that the debt is within the applicable statute of limitations.

Under 15 U.S.C. § 1692g(b), you must cease collection of this debt until you mail
me the requested validation. Please do not report this account to any consumer
reporting agency as undisputed; if it is already reported, report it as disputed.

I request that all further communication regarding this account be in writing,
sent to the address above. Please respond within 30 days of the date of this
letter.

This letter is not an acknowledgment that I owe this debt, and nothing in it
should be construed as a waiver of any right or defense.
```

**Leverage-preservation checklist:**
- [ ] You did NOT say "I owe", "I'll pay", "settle", or name a payment amount.
- [ ] You requested the assignment chain (kills many junk-debt-buyer claims).
- [ ] You asked them to mark/report it disputed.
- [ ] You set "in writing only" if you want to stop calls (or use §4 to fully cease).
- [ ] You kept it within 30 days of first contact if at all possible.

**Do-not-say list:** "I'm sorry", "I know I owe this", any partial payment offer, your full
SSN, your date of birth, or a promise to pay "when I can." A single admission can restart the
statute of limitations on an old debt — never confirm or pay an out-of-statute debt without
counsel.

---

## 4. FDCPA Dispute + Cease-Communication ("not my debt" / stop contacting me)

**Use when:** you believe the debt isn't yours (or is wrong) AND you want the calls to stop.
A cease-communication demand under 15 U.S.C. § 1692c(c) legally requires the collector to
stop contacting you except to say they're stopping or that they're taking a specific action.

> **Caution before sending §4:** cease-communication stops the dialogue but does NOT make the
> debt go away and can prompt the collector to sue (which is one of the permitted "specific
> actions"). If you might still negotiate, prefer §3 with "in writing only." Flag this
> trade-off to the user.

```
Re: Dispute and Demand to Cease Communication — FDCPA
Account/Reference No.: {{COLLECTOR_REFERENCE_NUMBER}}

To Whom It May Concern:

I dispute the debt you are attempting to collect under account
{{COLLECTOR_REFERENCE_NUMBER}}. {{state the basis briefly and factually, e.g.:
"This is not my account. I have never had an account with the alleged original
creditor named in your notice."}}

Pursuant to 15 U.S.C. § 1692g, I request validation of this debt as described
above and dispute it in full.

Pursuant to 15 U.S.C. § 1692c(c), I demand that you cease all communication with
me regarding this alleged debt, except to confirm that you are ceasing
communication or to notify me of a specific action you intend to take. Do not
contact me by telephone, at my workplace, or through any third party.

If you report this account to any consumer reporting agency, you must report it as
disputed. I reserve all rights and defenses under the FDCPA and applicable state
law, including the right to recover statutory damages of up to $1,000 under
15 U.S.C. § 1692k for violations.
```

**Leverage-preservation checklist:**
- [ ] Stated the dispute basis factually, in one or two sentences (no over-explaining).
- [ ] Cited § 1692c(c) for cease and § 1692g for validation.
- [ ] Preserved the statutory-damages reference (§ 1692k) without threatening a specific suit.
- [ ] Reminded them to mark it disputed.

**Do-not-say:** Do not narrate your finances, do not say "I can't afford it" (that concedes
the debt), do not threaten a lawsuit you have not decided to file.

---

## 5. FCRA Credit-Report Dispute — SEND BOTH (a) bureau and (b) furnisher

The #1 credit-report mistake is disputing with only one. Under the FCRA you dispute with the
**consumer reporting agency / bureau** (15 U.S.C. § 1681i) AND the **furnisher** — the
company that reported the data (15 U.S.C. § 1681s-2(b)). Disputing with the furnisher
directly is what triggers the furnisher's federal reinvestigation duty.

**Bureaus (mail to the dispute address on your report; common ones):** Equifax, Experian,
TransUnion. Use certified mail; do NOT dispute only online if you want a clean paper trail
and to preserve § 1681i private-action rights.

### 5a. FCRA Bureau Dispute

```
Re: Dispute of Inaccurate Information under the Fair Credit Reporting Act
Consumer Report / File No.: {{REPORT_OR_FILE_NUMBER}}
SSN (last 4): {{SSN_LAST4}}      Date of Birth: {{DOB}}

To Whom It May Concern:

I am disputing the following item on my consumer report under 15 U.S.C. § 1681i.
The information is inaccurate and must be reinvestigated:

  Creditor/Furnisher: {{FURNISHER_NAME}}
  Account No.:        {{ACCOUNT_NUMBER_AS_REPORTED}}
  What is wrong:      {{describe precisely, e.g., "This account is not mine; I
                       never opened it" OR "The account is reported as past due;
                       it was paid in full on {{DATE}} — see Exhibit A."}}

This information is inaccurate. Please conduct a reasonable reinvestigation as
required by 15 U.S.C. § 1681i(a), forward all relevant information I have enclosed
to the furnisher, and delete or correct the item.

If you cannot verify the disputed information, you must delete it under
15 U.S.C. § 1681i(a)(5). Please send me the written results of your
reinvestigation and a free updated copy of my report reflecting any changes.

Enclosed: {{Exhibit A — proof, e.g., payment confirmation / police report for
identity theft / billing statement}}, and a copy of my photo ID and a utility bill
showing my current address.
```

### 5b. FCRA Furnisher Dispute (the data provider)

```
Re: Direct Dispute of Inaccurate Reporting under 15 U.S.C. § 1681s-2(b)
Account No.: {{ACCOUNT_NUMBER}}

To Whom It May Concern:

You are reporting the following information about me to one or more consumer
reporting agencies, and it is inaccurate:

  Account No.:   {{ACCOUNT_NUMBER}}
  What is wrong: {{same precise description as the bureau letter}}

I dispute this directly with you. Under 15 U.S.C. § 1681s-2(b), upon receiving
notice of a dispute you must conduct an investigation, review all relevant
information, and report the results to the consumer reporting agencies. If the
information cannot be verified as accurate, you must correct or delete it and
notify each agency to which you reported it.

I have enclosed documentation supporting my dispute: {{Exhibit list}}. Please
correct your records, notify all consumer reporting agencies to which you reported
this account, and send me written confirmation of the correction.
```

**Leverage-preservation checklist (both letters):**
- [ ] Identified the item with enough precision to be acted on (furnisher + account + the
      specific error).
- [ ] Enclosed proof (the dispute is far stronger with an exhibit).
- [ ] Cited § 1681i (bureau) and § 1681s-2(b) (furnisher) — the right hook for each.
- [ ] If identity theft: enclosed an FTC IdentityTheft.gov report and/or a police report,
      and consider an extended fraud alert (do NOT assert the block timeline as fact —
      VERIFY).
- [ ] Sent by certified mail; did not rely solely on an online portal.

**Do-not-say:** Do not include speculation or accusations you can't support; do not say "fix
my credit score" (you dispute *accuracy*, not scores); do not threaten a specific lawsuit in
the first letter.

---

## 6. FCBA / Reg Z Billing-Error Notice (CREDIT card)

**Use when:** a charge on a **credit** card is wrong — duplicate, never authorized, goods not
delivered, wrong amount. The Fair Credit Billing Act gives you a **60-day window from the
date the first statement containing the error was sent** to mail a written billing-error
notice (15 U.S.C. § 1666; Reg Z, 12 C.F.R. § 1026.13). Compute the date with
`deadline_calc.py --type chargeback-credit --statement-date YYYY-MM-DD` and present it as
"rule + assumptions + VERIFY against your cardholder agreement."

**Critical: send to the issuer's "billing inquiries" address (on the back of the
statement) — NOT the payment address.** A notice sent to the wrong address may not count.

```
Re: Billing Error Notice under the Fair Credit Billing Act, 15 U.S.C. § 1666
Account No.: {{CARD_LAST4_MASKED}}     Statement Date: {{STATEMENT_DATE}}

To Whom It May Concern:

I am writing to notify you of a billing error on the above account, pursuant to
the Fair Credit Billing Act, 15 U.S.C. § 1666, and Regulation Z,
12 C.F.R. § 1026.13. I dispute the following charge:

  Transaction date:   {{TRANSACTION_DATE}}
  Merchant:           {{MERCHANT_NAME}}
  Amount in dispute:  ${{DISPUTED_AMOUNT}}
  Nature of error:    {{e.g., "I was charged twice for the same hotel stay. The
                       charge of $X on {{date}} is a duplicate of the charge of
                       $X on {{date}} for the same reservation, confirmation
                       {{NUMBER}}. I authorized only one charge."}}

I have contacted the merchant and {{describe attempt and result, e.g., "the
merchant has refused to reverse the duplicate charge"}}. Please correct this
billing error, remove the disputed amount and any related finance charges or
fees, and send me a written explanation or documentation if you conclude no error
occurred.

Under 15 U.S.C. § 1666(a), you must acknowledge this notice within 30 days and
resolve the dispute within two complete billing cycles (not more than 90 days).
Under § 1666a, you may not report the disputed amount as delinquent while the
dispute is pending. I am withholding payment of the disputed amount only; I will
continue to pay the undisputed balance.

Enclosed: {{Exhibit A — statement showing both charges; Exhibit B —
reservation/confirmation}}.
```

**Leverage-preservation checklist:**
- [ ] Confirmed it is a **credit** card (if debit, use §7 — wrong law otherwise).
- [ ] Within 60 days of the statement date (VERIFY with `deadline_calc.py`).
- [ ] Addressed to **billing inquiries**, not payments.
- [ ] Stated you'll pay the undisputed balance (protects your account standing).
- [ ] Did NOT waive the chargeback by promising to pay the disputed amount.

**Do-not-say:** Do not call to dispute and rely on the call — the FCBA protections attach to
the *written* notice. Do not pay the disputed charge "to be safe" (that can moot your dispute).

---

## 7. EFTA / Reg E Error Notice (DEBIT card / bank transfer)

**Use when:** the bad transaction was on a **debit** card, ATM, or electronic bank transfer.
This is governed by the Electronic Fund Transfer Act (15 U.S.C. § 1693f) and Reg E
(12 C.F.R. § 1005.11) — different law, different timelines, different liability rules than
credit. **Report fast:** unauthorized-transfer liability caps depend on how quickly you
report (report within 2 business days of learning of loss/theft to cap liability at $50;
delay raises the cap). Notify the bank within 60 days of the statement showing the error to
preserve error-resolution rights.

```
Re: Notice of Error / Unauthorized Electronic Fund Transfer under the EFTA,
    15 U.S.C. § 1693f, and Regulation E
Account No.: {{ACCT_LAST4_MASKED}}     Statement Date: {{STATEMENT_DATE}}

To Whom It May Concern:

I am notifying you of an error involving an electronic fund transfer on the above
account, pursuant to the Electronic Fund Transfer Act, 15 U.S.C. § 1693f, and
Regulation E, 12 C.F.R. § 1005.11.

  Transaction date:   {{TRANSACTION_DATE}}
  Merchant/Payee:     {{MERCHANT_NAME}}
  Amount:             ${{DISPUTED_AMOUNT}}
  Nature of error:    {{e.g., "I did not authorize this transfer" / "I was
                       charged twice for the same transaction" / "the amount is
                       incorrect"}}.

I learned of this error on {{DATE_DISCOVERED}}. {{If a card was lost/stolen, say
so and the date you reported it.}} Please investigate this error as required by
Regulation E, and re-credit my account for the disputed amount and any associated
fees or interest.

Under 12 C.F.R. § 1005.11, you must investigate and report your results within 10
business days, or provisionally credit my account within 10 business days and
complete the investigation within 45 days. Please send me written notice of the
results of your investigation.

Enclosed: {{Exhibit A — statement; Exhibit B — any proof the transfer was
unauthorized}}.
```

**Leverage-preservation checklist:**
- [ ] Confirmed it is a **debit/bank** transfer (if credit card, use §6).
- [ ] Reported as fast as possible; stated the date you discovered/reported (liability cap).
- [ ] Requested provisional credit and written results.
- [ ] Verified the timelines with `deadline_calc.py --type chargeback-debit`.

**Do-not-say:** Do not admit you shared your PIN or card details carelessly without thinking
through liability; do not delay — the liability cap rises with delay.

---

## 8. Security-Deposit Demand (tenant)

**Use when:** the landlord withheld all or part of your deposit. **State law controls** here:
the return deadline, the itemization requirement, and any penalty/multiplier (some states
award 2x or 3x a wrongfully withheld deposit) are *state-specific*. This template does NOT
assert those numbers — it carries `{{VERIFY}}` slots for the user to confirm against their
state statute (lookup procedure in `consumer-law-quickref.md`).

> Send a **statutory demand BEFORE small claims.** Many states require (or strongly favor) a
> written demand first; it also sets up your damages and shows the court you acted in good
> faith.

```
Re: Statutory Demand for Return of Security Deposit
Tenancy: {{RENTAL_ADDRESS}}        Lease term: {{LEASE_START}} to {{MOVE_OUT_DATE}}

Dear {{LANDLORD_OR_MANAGER_NAME}}:

I was your tenant at {{RENTAL_ADDRESS}} and vacated the unit on {{MOVE_OUT_DATE}}.
I paid a security deposit of ${{DEPOSIT_AMOUNT}} at the start of the tenancy. I
provided my forwarding address on {{DATE_FORWARDING_ADDRESS_GIVEN}}:
{{FORWARDING_ADDRESS}}.

Under {{VERIFY: cite your state's security-deposit statute, e.g., "[State] Civil
Code § ____"}}, you were required to return my deposit, or provide a written
itemized statement of any lawful deductions, within {{VERIFY: state deadline,
e.g., "21 days"}} of the end of my tenancy. To date you have {{returned nothing /
returned only $___ / failed to provide an itemized statement}}.

I left the unit clean and undamaged beyond normal wear and tear. {{Reference
evidence: "Move-out photographs taken on {{DATE}} are enclosed as Exhibit A. The
move-in inspection report is Exhibit B."}}

I demand the return of my full security deposit of ${{DEPOSIT_AMOUNT}} {{less any
deductions you can document with receipts}} within {{REPLY_DAYS, e.g., 14}} days
of the date of this letter, sent to my forwarding address above.

If you do not return the deposit or provide a lawful, itemized accounting by
{{REPLY_DEADLINE_DATE}}, I intend to pursue all remedies available to me,
{{VERIFY: which in some states include statutory penalties of up to ___ times the
wrongfully withheld amount plus costs — confirm against your state statute}},
including a claim in small claims court.
```

**Leverage-preservation checklist:**
- [ ] Stated you gave a forwarding address (often triggers the return clock).
- [ ] Marked EVERY state-specific value `{{VERIFY}}` — deadline, statute number, penalty.
- [ ] Cited the evidence (photos, move-in report) by exhibit.
- [ ] Set a firm reply deadline and named small claims as the consequence (no empty threats).
- [ ] Demanded an itemized accounting — undocumented deductions are weak for the landlord.

**Do-not-say:** Do not concede any damage you didn't cause; do not accept "normal wear and
tear" deductions as legitimate; do not threaten anything beyond lawful small-claims action;
do not assert a penalty multiplier you haven't verified for the state.

---

## 9. Magnuson-Moss / Defective-Goods Refund-or-Replace Demand

**Use when:** a product or service is defective and the seller/manufacturer won't refund or
fix it. Federal Magnuson-Moss Warranty Act (15 U.S.C. § 2301 et seq.) governs written
warranties on consumer products; your state's UCC implied warranty of merchantability (UCC
§ 2-314) backs goods sold by a merchant. Keep a chargeback (§6/§7) as a fallback if you paid
by card and are within the window.

```
Re: Demand for Refund or Replacement of Defective {{PRODUCT_OR_SERVICE}}
Order/Invoice No.: {{ORDER_NUMBER}}     Purchase date: {{PURCHASE_DATE}}

Dear {{SELLER_NAME}}:

On {{PURCHASE_DATE}} I purchased {{PRODUCT_DESCRIPTION}} from you for
${{PURCHASE_PRICE}} (Order No. {{ORDER_NUMBER}}). The product is defective:
{{describe the defect factually, e.g., "the unit fails to power on and will not
hold a charge"}}. I first reported this to you on {{FIRST_REPORT_DATE}}; to date
you have {{refused to refund or replace / failed to respond}}.

This product fails to conform to the written warranty you provided and to the
implied warranty of merchantability under {{VERIFY: your state's UCC, e.g.,
"[State] Commercial Code § 2-314"}}. Under the Magnuson-Moss Warranty Act,
15 U.S.C. § 2301 et seq., and applicable state law, I am entitled to a remedy.

I demand that within {{REPLY_DAYS, e.g., 14}} days of this letter you {{refund the
full purchase price of $___ / replace the product with a working unit / repair the
defect at no charge}}. If you do not, I will pursue all available remedies,
including a billing dispute with my card issuer and a claim in small claims court,
and I will recover any costs the law allows.

Enclosed: {{Exhibit A — receipt; Exhibit B — warranty terms; Exhibit C — photos of
the defect; Exhibit D — record of my prior repair/refund requests}}.
```

**Leverage-preservation checklist:**
- [ ] Named the specific defect and the date(s) you reported it.
- [ ] Cited Mag-Moss for the written warranty AND `{{VERIFY}}` UCC § 2-314 for the implied one.
- [ ] Preserved the card-chargeback fallback and small-claims path.
- [ ] Asked for the remedy YOU want (refund vs replace vs repair) — be specific.

**Do-not-say:** Do not admit misuse; do not say the defect is "probably my fault"; do not
accept a store-credit-only resolution if you want cash and the law supports it.

---

## 10. General Pre-Suit Demand Letter

**Use when:** no specific consumer statute fully covers it, or you've exhausted the specific
letter and want the final "pay me or I file" before small claims. This is the standard
demand that small-claims courts expect to have preceded a filing.

```
Re: Demand for Payment — Final Notice Before Legal Action
Matter: {{ONE_LINE_DESCRIPTION}}        Amount demanded: ${{AMOUNT}}

Dear {{DEFENDANT_NAME}}:

This letter is a formal demand arising from the following: {{concise factual
narrative — who, what, when, how much, with dates. 3–6 sentences. Reference
exhibits.}}.

As a result, you owe me ${{AMOUNT}}, calculated as follows: {{itemize: principal
$___, plus $___ for ___}}.

I demand payment of ${{AMOUNT}} in full within {{REPLY_DAYS, e.g., 14}} days of
the date of this letter, by {{payment method/address}}. If I do not receive
payment by {{REPLY_DEADLINE_DATE}}, I will file a claim in small claims court
without further notice and will seek to recover my filing costs and any other
relief the court allows.

I would prefer to resolve this without litigation and am open to discussing a
prompt resolution. Please contact me in writing at the address above.

Enclosed: {{Exhibit list}}.
```

**Leverage-preservation checklist:**
- [ ] Stated the amount and showed the math.
- [ ] Set a firm, dated deadline.
- [ ] Left the door open to settle (judges like a good-faith demand).
- [ ] Did NOT threaten criminal charges, defamation, or anything you can't lawfully do
      (threatening criminal action to collect a civil debt can itself be unlawful).

**Do-not-say:** "I'll ruin your business," "I'll report you to the police," "I'll sue you for
a million dollars," or any inflated/fabricated number. Demand what you can actually prove.

---

## 11. Cross-template fill-and-check rules

| Slot kind | Rule |
| --- | --- |
| `{{FACT}}` (names, dates, amounts, account numbers) | Pull from `case.json`/chronology. If absent, ASK — never invent. |
| `{{CITATION}}` | Only the federal statutes listed in `consumer-law-quickref.md`. Never cite case law or a statute you can't ground. |
| `{{VERIFY:...}}` | State-specific. Leave for the user to confirm via the lookup procedure, or insert their supplied value labeled "(confirm against your state statute)". |
| `{{REPLY_DEADLINE_DATE}}` | Compute from the send date + reply days. Mark assumptions; this is YOUR deadline to them, not a statutory one. |
| `{{CERTIFIED_TRACKING_NUMBER}}` | Filled by the user after purchase; leave blank with the note. |
| Dollar amounts | Must match the chronology and exhibits exactly. A mismatch is a credibility loss in court. |

**Drafting order inside any letter:** (1) identify the matter and account; (2) state the
legal hook (statute) for the action; (3) state the facts plainly with exhibit references;
(4) make the specific demand; (5) set the dated deadline and the consequence; (6) reserve
rights. Never lead with emotion or backstory.

---

## 12. Certified-mail / proof-of-mailing instruction block (reused by all)

Give this to the user with every letter. The paper trail IS the product.

```
HOW TO SEND THIS LETTER (do not skip — proof of mailing is your evidence):

1. Print and sign the letter (strip the "FOR YOU" banner first). Make TWO copies:
   one to mail, one to keep with proof of mailing.
2. Go to USPS and send by CERTIFIED MAIL, RETURN RECEIPT REQUESTED (the green
   card), OR use USPS Certified Mail with Electronic Return Receipt. This proves
   they received it and on what date.
3. Write the Certified Mail tracking number on YOUR copy of the letter.
4. Keep: (a) your copy of the signed letter, (b) the certified-mail receipt with
   the tracking number, (c) the returned green card or the electronic delivery
   confirmation. Store all three together.
5. Calendar the reply deadline you set ({{REPLY_DEADLINE_DATE}}) and the statutory
   deadline, if any (from deadline_calc.py — VERIFY).
6. For FCRA/credit and EFTA: certified mail in addition to (not instead of) any
   required online portal preserves the cleanest record.

WHY: if you ever go to small claims, "I sent a demand and they received it on
[date]" — proven by the green card — is one of the strongest, simplest facts you
can put in front of a judge.
```

---

## 13. Send-step human-verification checkpoint (run before declaring any letter done)

This is the Phase 5 exit gate. Present it to the user; do not auto-advance.

- [ ] **Banner present internally, stripped before mailing.** (§2.1)
- [ ] **Every `{{SLOT}}` filled.** No placeholder remains in the mailed text.
- [ ] **Every `{{VERIFY:...}}` resolved or explicitly flagged** to the user as
      "confirm this against your state statute / your contract before sending."
- [ ] **Right statute for the action** (matches the §1 picker and `case.json.governing_law`).
- [ ] **Right recipient + address** (e.g., issuer "billing inquiries," registered agent,
      bureau dispute address).
- [ ] **Amounts and dates match the chronology and exhibits.**
- [ ] **Within any operative window** (FCBA 60d, FCRA, EFTA, deposit) — VERIFY via
      `deadline_calc.py`.
- [ ] **No outcome guarantee, no admission, no unlawful threat** anywhere in the body.
- [ ] **Certified-mail instructions attached** (§12).
- [ ] **Logged** to `case.json.sent_log[]` with `date_to_send`, `method`, `reply_deadline`.
- [ ] **Next action stated** to the user with its deadline (Rule 15).

> Final reminder to surface to the user: "I prepared this draft; I did not send it. Review
> every fact and citation, confirm the address, mail it certified, and keep your proof. If
> any value is marked VERIFY, confirm it against your state's statute or your contract first.
> You decide whether and when to send."

---

## 14. Worked example A — Filled security-deposit demand

*Scenario: tenant in (state unspecified — VERIFY), moved out, landlord kept the full $1,800.*

```
Jordan Reyes
418 Maple Street, Apt 3
Riverton, [STATE] 00000
jordan.reyes@example.com    (555) 010-2244

2026-06-23

VIA CERTIFIED MAIL, RETURN RECEIPT REQUESTED
Certified Mail No.: __________  (write after purchase)

Cedar Property Management, LLC
Attn: Registered Agent
900 Commerce Blvd, Suite 210
Riverton, [STATE] 00000

Re: Statutory Demand for Return of Security Deposit
Tenancy: 12 Oak Street, Unit B    Lease term: 2024-07-01 to 2026-05-10

Dear Cedar Property Management:

I was your tenant at 12 Oak Street, Unit B, and vacated the unit on 2026-05-10. I
paid a security deposit of $1,800 at the start of the tenancy. I provided my
forwarding address on 2026-05-10: 418 Maple Street, Apt 3, Riverton, [STATE].

Under [VERIFY: cite your state's security-deposit statute], you were required to
return my deposit, or provide a written itemized statement of any lawful
deductions, within [VERIFY: state deadline, e.g., 21 days] of the end of my
tenancy. To date you have returned nothing and have not provided an itemized
statement.

I left the unit clean and undamaged beyond normal wear and tear. Move-out
photographs taken on 2026-05-10 are enclosed as Exhibit A; the move-in inspection
report is Exhibit B.

I demand the return of my full security deposit of $1,800 within 14 days of the
date of this letter, sent to my forwarding address above.

If you do not return the deposit or provide a lawful, itemized accounting by
2026-07-07, I intend to pursue all remedies available to me [VERIFY: which in some
states include statutory penalties of up to ___ times the wrongfully withheld
amount plus costs — confirm against your state statute], including a claim in
small claims court.

I am keeping a copy of this letter and proof of mailing. Please direct all
communication about this matter to me in writing at the address above.

Sincerely,

Jordan Reyes

Enclosures: Exhibit A — move-out photographs; Exhibit B — move-in inspection report
```

Note how the three state-specific values (statute number, return deadline, penalty
multiplier) are left as VERIFY slots — the skill does not assert them.

---

## 15. Worked example B — Filled FCRA bureau dispute

*Scenario: an account the user never opened appears on their report; they have an
IdentityTheft.gov report. (Header/footer follow §2; the FCRA-specific body is shown below.)*

```
Re: Dispute of Inaccurate Information under the Fair Credit Reporting Act
Consumer Report / File No.: 1234567890
SSN (last 4): 6789    Date of Birth: 1990-03-14

To Whom It May Concern:

I am disputing the following item on my consumer report under 15 U.S.C. § 1681i.
The information is inaccurate and must be reinvestigated:

  Creditor/Furnisher: Apex Retail Card Services
  Account No.:        ****4521
  What is wrong:      This account is not mine. I never opened it. It appears to be
                      the result of identity theft.

This information is inaccurate. Please conduct a reasonable reinvestigation as
required by 15 U.S.C. § 1681i(a), forward all relevant information I have enclosed
to the furnisher, and delete or correct the item.

If you cannot verify the disputed information, you must delete it under
15 U.S.C. § 1681i(a)(5). Please send me the written results of your reinvestigation
and a free updated copy of my report reflecting any changes.

Enclosed: Exhibit A — IdentityTheft.gov report (No. 9988776655); Exhibit B — copy
of my driver's license; Exhibit C — utility bill showing my current address.
```

Mail this (with the §2 sender/recipient header to Equifax's dispute address from the report,
and the §2.3 footer) certified. Then send the **§5b furnisher dispute** to Apex Retail Card
Services on the same day. Log
both in `case.json.sent_log[]`, calendar the ~30-day reinvestigation deadline (VERIFY via
`deadline_calc.py --type fcra`), and set the next action: "If not corrected by [date],
escalate to CFPB (see `regulator-complaint-guides.md`)."

---

## 16. Quick reference — what each letter must always contain

| # | Letter | Must-cite | Must-set deadline | Send to | Fallback if ignored |
| --- | --- | --- | --- | --- | --- |
| 3 | Debt validation | § 1692g | 30 days | Collector | Cease-comm (§4) → CFPB |
| 4 | Dispute + cease | §§ 1692c(c), 1692g | 30 days | Collector | CFPB / FTC; consult atty if sued |
| 5a | FCRA bureau | § 1681i | 30 days | Bureau | CFPB |
| 5b | FCRA furnisher | § 1681s-2(b) | 30 days | Furnisher | CFPB |
| 6 | FCBA billing error | § 1666; Reg Z | 60-day window | Card issuer (billing inquiries) | Small claims vs merchant |
| 7 | EFTA/Reg E | § 1693f; Reg E | report fast / 60d | Bank | CFPB / small claims |
| 8 | Deposit demand | state `{{VERIFY}}` | 7–14 days | Landlord | Small claims |
| 9 | Mag-Moss/warranty | § 2301; UCC `{{VERIFY}}` | 14 days | Seller | Chargeback → small claims |
| 10 | Pre-suit demand | the underlying claim | 10–14 days | Defendant | File small claims |

Every row above also requires: the not-legal-advice banner (stripped before mailing),
certified-mail instructions, a `sent_log` entry, and a stated next action with its deadline.
