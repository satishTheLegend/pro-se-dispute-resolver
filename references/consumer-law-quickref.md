# Consumer Law Quick Reference (Federal)

> NOT LEGAL ADVICE. This is an organizing aid for a person helping themselves. It
> summarizes federal consumer-protection statutes in plain English so you can
> understand your rights and cite the correct law in a letter. It is not a
> substitute for a licensed attorney, it does not guarantee any outcome, and
> statute text/interpretation can change. Confirm anything load-bearing against
> the official U.S. Code (uscode.house.gov), the regulation (ecfr.gov), the
> CFPB/FTC, and — for state law — your own state's code. When in doubt, see
> `not-legal-advice-and-escalation.md`.

**Load this file at:** Phase 1 (Rights & Forum Mapping — to name the governing
law), Phase 4 (Strength & Remedy — to identify statutory damages and the right
ask), and Phase 5 (First Formal Action — to drop the exact citation string into a
letter).

**How to use it.** Each section answers six questions in the same order:
*What it covers · What it entitles you to · Key deadlines/triggers · Exact
citation string for a letter · What it does NOT cover · Leverage notes.* Find the
law that matches your dispute (use the index table), copy the citation string
verbatim, and pair it with the matching letter in `letter-templates.md`.

---

## Index — which federal law for which problem

| Your problem | Governing federal law | Section | Primary citation |
| --- | --- | --- | --- |
| A debt collector contacted you / "this isn't my debt" / harassment | FDCPA | §1 | 15 U.S.C. § 1692 et seq. |
| An error on your credit report / disputing with a bureau or furnisher | FCRA | §2 | 15 U.S.C. § 1681 et seq. |
| A wrong/duplicate/unauthorized charge on a **credit card** | FCBA (Reg Z) | §3 | 15 U.S.C. § 1666; 12 C.F.R. § 1026.13 |
| An unauthorized/erroneous **debit card / bank (ACH)** transfer | EFTA (Reg E) | §4 | 15 U.S.C. § 1693f; 12 C.F.R. § 1005.11 |
| A defective product / broken written or implied warranty | Magnuson-Moss + UCC | §5 | 15 U.S.C. § 2301 et seq.; UCC §§ 2-314/2-315 |
| Deceptive/unfair practice with no specific statute hook | FTC Act / state UDAP | §6 | 15 U.S.C. § 45(a); state UDAP (VERIFY) |
| Security deposit, eviction, rent, **most landlord-tenant** | **State law only** | §7 | LOOKUP REQUIRED — no federal statute |
| Statute of limitations, deposit-return deadline | Mostly state | §7 + see `statute-of-limitations-and-deadlines.md` | LOOKUP REQUIRED |

> **Federal vs. state in one line:** Federal law in §1–§6 is **uniform
> nationwide** — cite it precisely. State law (§7) **varies** — never present a
> state statute number you cannot ground; use the lookup procedure in §7.

---

## §1 — FDCPA: Fair Debt Collection Practices Act

**What it covers.** Third-party **debt collectors** (collection agencies,
debt-buyers, and lawyers who regularly collect) pursuing a **consumer** (personal,
family, household) debt. It generally does **not** cover the *original creditor*
collecting its own debt in its own name (e.g., your own bank collecting its own
loan), though many states have a parallel state law that does — see §7.

**What it entitles you to (plain English).**
- A **validation notice** within 5 days of the collector's first contact, stating
  the amount, the creditor, and your right to dispute (§ 1692g(a)).
- The right to **dispute the debt and demand validation in writing within 30
  days** of receiving that notice. If you do, the collector must **stop
  collection until it mails you verification** (the name/amount/account)
  (§ 1692g(b)).
- The right to **make the collector stop contacting you** with a written
  cease-communication request (§ 1692c(c)). After that, they may only tell you
  they're stopping or that a specific legal remedy will be used.
- Freedom from **harassment, false statements, and unfair practices**: no threats,
  no calls before 8am / after 9pm, no calls to your workplace if told it's
  prohibited, no third-party disclosure of the debt, no false amount, no
  misrepresenting themselves as an attorney or government (§§ 1692c, 1692d, 1692e,
  1692f).
- **Statutory damages up to $1,000 per lawsuit** for a violation, **plus actual
  damages, plus attorney's fees and costs** if you prevail (§ 1692k). You do not
  have to prove you lost money to recover the statutory amount.

**Key deadlines/triggers.**
- **30 days** from receipt of the validation notice to dispute in writing and
  freeze collection — the single most important window. (See
  `statute-of-limitations-and-deadlines.md`; compute with `deadline_calc.py
  --type fdcpa --first-contact-date YYYY-MM-DD`.)
- **1 year** to sue under the FDCPA from the date of the violation (§ 1692k(d)).
- Separately, the **statute of limitations on the underlying debt** is **state
  law** (often 3–6 years; VERIFY in §7) — making a payment can *restart* it.

**Exact citation strings for a letter.**
- Validation demand: `15 U.S.C. § 1692g`
- Cease communication: `15 U.S.C. § 1692c(c)`
- Harassment / false or misleading representations: `15 U.S.C. §§ 1692d, 1692e`
- Statutory damages / your remedy: `15 U.S.C. § 1692k`

**What it does NOT cover.** Original creditors collecting their own debts (use
state law / direct negotiation); business/commercial debts; deciding *whether* you
owe the money (that's the underlying contract); making a legitimate debt
disappear; medical-debt credit-reporting rules (that's FCRA, §2).

**Leverage notes.**
- **Validate before you pay or admit anything.** A single phone admission ("yeah,
  that's mine") can be used against you and may restart the state SOL. Put
  everything in writing.
- Demanding validation **freezes collection by law** — this buys time and forces
  the collector to prove the debt, which debt-buyers often cannot do.
- Statutory damages + fee-shifting make even small violations worth a consumer
  attorney's attention — a real FDCPA violation (illegal calls, false threats) is
  an **attorney-escalation trigger**, not a small-claims DIY (see
  `not-legal-advice-and-escalation.md`).
- **Do NOT** threaten to sue under the FDCPA unless you actually intend to;
  **do NOT** concede the debt is yours; **do NOT** agree to a payment plan in the
  first letter — that's negotiating against yourself before validation.

---

## §2 — FCRA: Fair Credit Reporting Act

**What it covers.** The accuracy, privacy, and disputing of information in your
files at the **consumer reporting agencies (CRAs / "bureaus")** — Equifax,
Experian, TransUnion, plus specialty bureaus — and the duties of the
**furnishers** who report data to them (lenders, collectors, banks).

**What it entitles you to (plain English).**
- A **free credit report** from each nationwide bureau (via
  annualcreditreport.com — the only federally authorized free source), and an
  extra free report after an adverse action or fraud alert (§ 1681j).
- The right to **dispute inaccurate or incomplete information** and have it
  **reinvestigated** (§ 1681i for the bureau; § 1681s-2(b) for the furnisher).
- A bureau that gets your dispute must **reinvestigate, forward your dispute to
  the furnisher, and delete or correct** anything unverifiable or inaccurate.
- A furnisher that receives the bureau's notice must **investigate, report back,
  and correct or delete** — and **may not continue reporting** information it
  knows is inaccurate (§ 1681s-2).
- Limits on **who can pull your report** (permissible purpose), and the right to a
  **security freeze** (free) and **fraud alert** (§§ 1681b, 1681c-1).
- **Statutory damages of $100–$1,000 for willful violations, actual damages,
  punitive damages, and attorney's fees** (§§ 1681n willful, 1681o negligent).

**Key deadlines/triggers.**
- The bureau must complete its **reinvestigation within 30 days** of receiving
  your dispute — **extended to 45 days** if you submit additional information
  during the 30-day window (§ 1681i(a)(1)). Compute with `deadline_calc.py --type
  fcra --event-date YYYY-MM-DD`.
- The bureau must **notify you of results within 5 business days** of completing
  the reinvestigation.
- **2 years** from discovery of the violation (or **5 years** from the violation,
  whichever is earlier) to sue under the FCRA (§ 1681p).

**Exact citation strings for a letter.**
- Dispute to the **bureau** (reinvestigation duty): `15 U.S.C. § 1681i`
- Dispute to the **furnisher** (investigation duty): `15 U.S.C. § 1681s-2(b)`
- Accuracy requirement: `15 U.S.C. § 1681e(b)`
- Your remedies: `15 U.S.C. §§ 1681n, 1681o`

**What it does NOT cover.** Whether the underlying debt is actually owed (that's
the contract / FDCPA); your *score* directly (it governs the *data*, not the
number); reporting that is accurate but unflattering; business credit.

**Leverage notes — THE #1 PRO-SE ORDER-OF-OPERATIONS RULE:**
- **Dispute with BOTH the bureau AND the furnisher.** Disputing only with the
  bureau triggers the bureau's reinvestigation but a *direct* dispute to the
  furnisher is what fully invokes § 1681s-2(b) duties and best preserves your
  ability to sue the furnisher later. See `dispute-type-playbooks.md`.
- **Dispute in writing, by certified mail, with copies of your evidence.** Online
  dispute portals can waive valuable rights and create a poor paper trail — keep
  the certified-mail receipt as Exhibit material.
- A reinvestigation that ignores documented evidence, or a furnisher that
  re-reports a deleted item, is a **willful-violation** posture — an
  attorney-escalation trigger given the fee-shifting.
- If reinvestigation fails, escalate to the **CFPB** (see
  `regulator-complaint-guides.md`), not small claims first.
- **Do NOT** claim an accurate item is inaccurate (that's not a valid dispute and
  wastes the window); **do NOT** promise yourself the item "will be deleted" — the
  law requires a *reasonable reinvestigation*, not a guaranteed deletion.

---

## §3 — FCBA / Reg Z: Fair Credit Billing Act (credit-card billing errors)

**What it covers.** **Billing errors on open-end credit (credit cards)** — wrong
amounts, **duplicate charges**, charges for goods/services **not delivered or not
as agreed**, unauthorized charges, charges you want clarified, and failure to post
payments/credits. Implemented by **Regulation Z**.

**What it entitles you to (plain English).**
- The right to send a written **"billing error notice"** to the card *issuer*
  (not the merchant) and have the issuer **investigate** (§ 1666; Reg Z
  § 1026.13).
- While the dispute is pending, the issuer **may not try to collect the disputed
  amount, charge interest on it, or report it as delinquent** (§ 1666a; Reg Z
  § 1026.13(d)).
- For disputes about **defective or undelivered goods/services**, the **"merchant
  dispute" right** under § 1666i lets you assert claims/defenses against the
  *card issuer* if you made a good-faith attempt to resolve it with the merchant
  (subject to the $50 / same-state-or-100-mile limits, which most major cards
  waive in practice).
- **Forgiveness of up to $50 plus correction** if the issuer fails to follow the
  procedure, and **damages plus attorney's fees** for violations (§ 1640).

**Key deadlines/triggers.**
- You must send the written billing-error notice so the issuer **receives it
  within 60 days after the first statement** containing the error
  (Reg Z § 1026.13(b)(1)). **This is the single most missed deadline.** Compute
  with `deadline_calc.py --type chargeback-credit --statement-date YYYY-MM-DD`.
- The issuer must **acknowledge within 30 days** and **resolve within two billing
  cycles (max 90 days)** (Reg Z § 1026.13(c)).

**Exact citation strings for a letter.**
- Billing-error notice (statute): `15 U.S.C. § 1666`
- Billing-error procedure (regulation): `12 C.F.R. § 1026.13`
- Claims/defenses for defective goods: `15 U.S.C. § 1666i`
- Your remedies: `15 U.S.C. § 1640`

**What it does NOT cover.** **Debit cards / bank transfers** — those are EFTA /
Reg E (§4); cite the wrong one and the issuer can reject the dispute. It does not
decide your underlying contract claim against the merchant; it does not extend the
60-day window for routine buyer's remorse.

**Leverage notes.**
- **Send a written billing-error notice to the issuer's designated billing-inquiry
  address** (on the statement) — a phone call does **not** trigger the legal
  protections. Calling first to open a "chargeback" is fine, but the *written*
  notice is what gives you the statute.
- **Dispute with the issuer BEFORE suing the merchant.** The chargeback is your
  fast, free, leverage-preserving first move; litigation is the fallback.
- **Do NOT** confuse this with Reg E (debit). If your "card" pulls from a checking
  account, you are in §4, not here.

---

## §4 — EFTA / Reg E: Electronic Fund Transfer Act (debit / bank / ACH)

**What it covers.** **Electronic fund transfers** from a consumer asset account:
**debit-card** transactions, ATM withdrawals, ACH debits, online bill-pay, and
P2P transfers through a bank. **Unauthorized** transfers and **errors**.
Implemented by **Regulation E**.

**What it entitles you to (plain English).**
- The right to report an **error or unauthorized transfer** and have the bank
  **investigate** (§ 1693f; Reg E § 1005.11).
- **Liability caps for unauthorized transfers** based on how fast you report
  (Reg E § 1005.6):
  - Report **within 2 business days** of learning of the loss/theft → liability
    capped at **$50**.
  - Report **after 2 but within 60 days** of the statement → liability capped at
    **$500**.
  - **Fail to report within 60 days** of the statement → **potentially unlimited**
    liability for transfers after that point. **Speed is everything here.**
- The bank must generally **provisionally re-credit** your account during a longer
  investigation.

**Key deadlines/triggers.**
- **Notify the bank within 60 days of the statement** showing the error to
  preserve full error-resolution rights (Reg E § 1005.11(b)).
- The bank must **investigate within 10 business days** (extendable to **45 days**
  if it provisionally re-credits; **90 days** for new accounts / POS / foreign
  transactions) (Reg E § 1005.11(c)). Compute with `deadline_calc.py --type
  chargeback-debit --statement-date YYYY-MM-DD`.

**Exact citation strings for a letter.**
- Error resolution (statute): `15 U.S.C. § 1693f`
- Error-resolution procedure (regulation): `12 C.F.R. § 1005.11`
- Unauthorized-transfer liability limits: `12 C.F.R. § 1005.6`

**What it does NOT cover.** **Credit-card** disputes (that's FCBA/Reg Z, §3); a
transaction you actually authorized but now regret; check fraud handled under
state UCC Article 3/4; most business accounts.

**Leverage notes.**
- **Report immediately and in writing** — the liability tiers are a clock. Verbal
  notice can start the clock but **always follow up in writing within 10 business
  days** to lock in your rights and create a paper trail.
- For an *authorized-but-defective* purchase paid by debit, Reg E gives you less
  than Reg Z gives credit-card users — this is a real reason to know which card
  you used.
- **Do NOT** wait for the next statement to "see if it sorts itself out"; the
  $50→$500→unlimited ladder punishes delay.

---

## §5 — Magnuson-Moss Warranty Act + UCC implied warranties (defective goods)

**What it covers.** **Magnuson-Moss (federal)** governs **written warranties on
consumer products** — it makes warranties enforceable, requires they be
available before sale, regulates "full" vs "limited" labeling, and provides
**attorney's fees** to a prevailing consumer. The **UCC (state-adopted)** supplies
the **implied warranties** that exist even without a written warranty:
**merchantability** (the goods work for their ordinary purpose, UCC § 2-314) and
**fitness for a particular purpose** (UCC § 2-315).

**What it entitles you to (plain English).**
- Enforcement of the **written warranty's terms** (repair, replace, or refund as
  promised) and a remedy if the warrantor fails after a reasonable number of
  attempts (§ 2310).
- The benefit of **implied warranties** that a seller generally **cannot
  fully disclaim on a written-warranted consumer product** during the warranty
  period under Mag-Moss (§ 2308).
- **Attorney's fees and costs** to a prevailing consumer under Magnuson-Moss
  (§ 2310(d)) — important leverage on a small claim.

**Key deadlines/triggers.**
- No single federal deadline; the operative clocks are the **warranty period**,
  the seller's stated **return/refund window**, and the **state UCC statute of
  limitations** (commonly **4 years** from tender of delivery for a sale of goods,
  but VERIFY in §7 — some states differ).
- Many warranties require you to give the warrantor a **reasonable opportunity to
  cure** before you escalate — document each repair attempt.

**Exact citation strings for a letter.**
- Magnuson-Moss (written warranty / remedies): `15 U.S.C. § 2310`
- Anti-disclaimer of implied warranties: `15 U.S.C. § 2308`
- Implied warranty of merchantability: `UCC § 2-314` (cite your **state's**
  enacted section number — e.g., it is renumbered in many state codes; VERIFY)
- Implied warranty of fitness: `UCC § 2-315`

**What it does NOT cover.** Services (Mag-Moss is about *products*; service
disputes lean on contract/UDAP, §6); "as-is" sales where implied warranties were
validly disclaimed (allowed in some states absent a written warranty); used-goods
sold without warranty; cosmetic dissatisfaction.

**Leverage notes.**
- The **fee-shifting** under Mag-Moss is the consumer's biggest lever — say so in
  the demand without threatening litigation you won't pursue.
- **Chargeback (Reg Z, §3) is often the faster fallback** for a defective product
  bought on a credit card within the 60-day window — run both tracks.
- **Cite the state's enacted UCC section number, not the generic "§ 2-314."** Many
  states renumber Article 2 — this is a VERIFY item (see §7).

---

## §6 — FTC Act / state UDAP (deceptive or unfair practices)

**What it covers.** **Section 5 of the FTC Act** bars "unfair or deceptive acts or
practices." It is the backbone of FTC enforcement (and the framework behind the
DoNotPay action), **but it gives the individual consumer no private right to sue.**
Every state, however, has a **UDAP / "little FTC Act" / Consumer Protection Act**
that **does** give consumers a private remedy — often with **double/treble damages
and attorney's fees**.

**What it entitles you to (plain English).**
- **Federally:** the ability to **report** deceptive conduct to the FTC
  (reportfraud.ftc.gov) to inform enforcement — not to resolve your individual
  case. See `regulator-complaint-guides.md`.
- **By state (varies):** a private claim for unfair/deceptive practices, frequently
  with **enhanced damages and fees** — this is often the strongest *state* hook
  when no specific statute (FDCPA/FCRA/etc.) fits.

**Key deadlines/triggers.** State UDAP statutes of limitations vary (commonly
2–4 years; VERIFY in §7). Some require a **pre-suit demand letter** as a
prerequisite to enhanced damages — a reason the first letter matters.

**Exact citation strings for a letter.**
- FTC Act (for a **complaint to the FTC**, not a private suit): `15 U.S.C. § 45(a)`
- **State UDAP statute:** LOOKUP REQUIRED — cite your state's Consumer Protection
  Act section (VERIFY via §7). Do **not** fabricate a number.

**What it does NOT cover.** An individual lawsuit under the *federal* FTC Act
(there is no private right of action — citing § 45(a) as your *basis to sue* is a
common and harmful error). Mere breach of contract without deception.

**Leverage notes.**
- Use the **state** UDAP for private leverage; use the **federal** FTC Act only to
  *report* to the regulator.
- The possibility of **enhanced damages + fees** under many state UDAP statutes is
  real leverage in a demand letter — but it is a VERIFY item, never asserted as a
  certainty.

---

## §7 — State-law handling (UPL guard: DO NOT memorize a number)

Many of the most common pro-se disputes are governed **entirely by state law**:
**security deposits, eviction, rent, repair-and-deduct, the statute of limitations
on a contract/debt, the small-claims dollar cap, deposit-return deadlines and
penalties, UDAP, and your state's enacted UCC section numbers.** These **vary by
state and change over time.**

> **Hard rule (UPL safety):** This skill will **NOT** present a state statute
> number, a deposit-return deadline, a damages multiplier, or a statute of
> limitations as a confirmed legal fact. Doing so across 50 states is exactly the
> overclaiming that earned DoNotPay a $193k FTC penalty, and one wrong limitations
> date can destroy your claim. Instead, use the lookup procedure below and treat
> every state value as **VERIFY**.

### Lookup procedure — find and confirm YOUR state's value

1. **Read your own contract first.** Your lease, cardholder agreement, or purchase
   terms often state the controlling deadline, the deposit-return window, and the
   governing state. The contract frequently beats any general rule.
2. **Go to the official state code**, not a blog or a content farm:
   - Search `site:.gov <your state> statutes "security deposit"` (or "statute of
     limitations contract", "small claims limit").
   - Each state's legislature publishes its code at an official `.gov` /
     `.us`/`.state` domain (e.g., "[State] Revised Statutes / General Laws / Code").
   - Cross-check on a reputable secondary source (a **state bar**, a
     **state AG consumer page**, or **Nolo/legal-aid**) — but the official code
     controls.
3. **For the deposit-return deadline and penalty**, look for the statute titled
   "return of security deposit," "itemized statement," and "bad-faith
   retention" — note the *number of days* and any *multiplier* (1x/2x/3x).
   Record the exact section number.
4. **For the statute of limitations**, identify the *claim type* (written
   contract vs. oral contract vs. tort/fraud vs. UCC sale of goods) — each can
   have a *different* limitations period in the same state. See
   `statute-of-limitations-and-deadlines.md`.
5. **For the small-claims dollar cap and filing fee**, use the **state court
   system's own website** (search `site:.gov <your state> small claims limit`).
   See `forum-selection.md` and `small-claims-playbook.md`.
6. **Record what you found in the case ledger** with its source URL and an access
   date, and keep the `VERIFY` flag until a human confirms it against the official
   source. Run `deadline_calc.py` for the *federal* windows; for *state* windows
   it returns "LOOKUP REQUIRED" with the source string by design.

### Authoritative source pointers (categories, not endorsements)
- **Federal statutes:** uscode.house.gov · **regulations:** ecfr.gov
- **Agencies:** consumerfinance.gov (CFPB) · ftc.gov / reportfraud.ftc.gov · your
  **state Attorney General** consumer-protection page
- **State code:** your state legislature's official site · **courts/small
  claims:** your state judicial branch site
- **Plain-language explainers (secondary, verify against the code):** legal-aid
  organizations, state bar consumer pamphlets, Nolo

---

## §8 — Citation hygiene rules (read before pasting any citation)

These rules are **non-negotiable** — a fabricated or mis-applied citation harms
the user and undermines every other true statement in the letter.

1. **Cite only what is grounded.** Use the exact citation strings in §1–§5 of this
   file for federal law. For state law, cite **only** the section number you
   personally confirmed via the §7 lookup, with `(VERIFY: confirmed at <source>,
   <date>)` retained in your working notes.
2. **Never invent case law.** Do not cite court opinions, docket numbers, or
   holdings. This skill does not have a verified case-law database; a hallucinated
   case is a catastrophic and detectable error. If a precedent matters, that is an
   **attorney-escalation trigger**.
3. **Match the statute to the action.** Credit card → FCBA/Reg Z (§3); debit/bank
   → EFTA/Reg E (§4); debt collector → FDCPA (§1); credit report → FCRA (§2). The
   #1 pro-se citation error is using Reg E for a credit card or § 45(a) as a basis
   to sue.
4. **Cite the specific subsection for the specific demand**, not just the chapter:
   e.g., `15 U.S.C. § 1692g` for validation, `15 U.S.C. § 1681s-2(b)` for the
   furnisher's duty — not a bare `15 U.S.C. § 1692` / `§ 1681`.
5. **Distinguish statute from regulation.** Pair the U.S.C. cite with the C.F.R.
   implementing rule where it strengthens the demand (e.g.,
   `15 U.S.C. § 1666; 12 C.F.R. § 1026.13`).
6. **Federal is uniform; state is not.** Present federal citations with confidence;
   present every state citation with a `VERIFY` flag and its source.
7. **Never assert a deadline computed from memory.** Route all dates through
   `deadline_calc.py` and present them with the rule applied, the assumptions, and
   a `VERIFY` flag (see `statute-of-limitations-and-deadlines.md`).
8. **If you are unsure of a citation, do not paste it — ask or flag.** A letter
   with one shaky citation is weaker than a plain-English letter with none.

---

## §9 — Worked example: matching law to facts

**Facts.** "I was charged twice for the same $240 hotel stay on my Visa **credit**
card. The statement is dated 2026-05-10. The hotel won't refund the duplicate."

**Walk-through.**
1. **Instrument = credit card** → governing law is **FCBA / Reg Z (§3)**, *not*
   EFTA/Reg E (that would be the error if it were a debit card).
2. **Problem = duplicate charge** → a classic "billing error" under
   `12 C.F.R. § 1026.13(a)`.
3. **Deadline:** written billing-error notice must reach the issuer **within 60
   days of the first statement** (2026-05-10). `deadline_calc.py --type
   chargeback-credit --statement-date 2026-05-10` → window closes **2026-07-09
   (VERIFY against your cardholder agreement)**.
4. **First action:** send the **issuer** (not the hotel) a written billing-error
   notice citing `15 U.S.C. § 1666; 12 C.F.R. § 1026.13` — use the FCBA template
   in `letter-templates.md`. While pending, the issuer may not charge interest on
   or report the disputed $240 (`§ 1666a`).
5. **Leverage / fallback:** chargeback first; if the issuer wrongly denies, the
   merchant-claims provision `15 U.S.C. § 1666i` and a state UDAP/small-claims
   action are the fallback — not the first move.
6. **What we did NOT do:** we did not cite Reg E, did not tell the user to "just
   sue the hotel," did not promise the charge "will be reversed," and did not
   assert the 60-day date as fact without the VERIFY flag.

---

### See also
- `dispute-type-playbooks.md` — per-type order of operations and required evidence.
- `statute-of-limitations-and-deadlines.md` — deadline rules and the `deadline_calc.py` contract.
- `letter-templates.md` — letters that drop in these exact citation strings.
- `forum-selection.md` — creditor vs. bureau vs. regulator vs. small claims.
- `not-legal-advice-and-escalation.md` — banner text and attorney-escalation triggers.
