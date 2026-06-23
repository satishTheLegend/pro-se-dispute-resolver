# Regulator & Escalation Complaint Guides

> **NOT LEGAL ADVICE.** This skill is a self-help PREP and ORGANIZER. It is not a
> lawyer, does not give legal advice, does not guarantee outcomes, and never files
> a complaint or acts on your behalf. It prepares the complaint and tells you what
> each forum is for and what its rules are. **You review, you decide, you submit.**
> Every fact, date, and dollar amount must be verified by you before submission.

**Load this file at Phase 6 (Regulator / Escalation Track).** Use it after the
first formal letter (Phase 5) has been sent and either ignored, refused, or its
reply deadline has lapsed without resolution — recorded in `case.json.sent_log[]`.
A regulator complaint filed *before* the company has had a documented chance to
fix the problem is weaker, looks impatient, and wastes your strongest leverage.

---

## 0. How to use this file

1. Confirm Phase 5 is closed: the first letter is in `case.json.sent_log[]` with
   either a `response` recorded or `reply_deadline` in the past.
2. Pick the channel using the **§1 channel-selection table** (keyed to
   `case.json.dispute_type`). You may file with more than one channel; the table
   tells you the right *primary* and *secondary*.
3. Read that channel's section (§2–§5) for what it can and can't do, the exact
   fields it will ask for, how those fields map from `case.json`, framing rules,
   attachments, and the realistic outcome.
4. Draft the complaint into `complaints/` headed by the banner above. Record the
   chosen forum and rationale in `case.json.escalation`.
5. Re-read **§6 (framing rules)** and **§7 (mistakes that backfire)** before you
   submit. A regulator complaint is a permanent record; the company will read it.

**Golden rule for this whole file:** a complaint is a factual narrative, not a
rant. Regulators forward your complaint verbatim (or near-verbatim) to the
company. Every sentence should be something you would be comfortable reading
aloud to a judge.

---

## 1. Channel-selection table (keyed to dispute type)

| `dispute_type` | Primary channel | Secondary channel | Why | When NOT to use the primary |
| --- | --- | --- | --- | --- |
| `credit-report-error` | **CFPB** | State AG | CFPB supervises the nationwide CRAs (Equifax, Experian, TransUnion) and routes to them with a tracked response clock. | If the furnisher is a small local entity not under CFPB jurisdiction, add state AG. |
| `debt-collection` | **CFPB** | State AG / FTC ReportFraud | CFPB handles debt collectors and gets a company response; FDCPA conduct violations also interest the FTC and many state AGs. | If the "collector" is an outright scammer (phantom debt, threats of arrest), lead with **FTC ReportFraud** + your **state AG**, not CFPB. |
| `chargeback` / bank or card billing error | **CFPB** | State AG | CFPB covers banks, credit unions over $10B, card issuers, and payment apps. | If the dispute is purely merchant-vs-you (no bank involved yet) — escalate to the issuer first, then BBB/AG, not CFPB. |
| `defective-goods-or-services` / refused refund | **State AG** (consumer protection) | **BBB**, FTC ReportFraud | Product/refund disputes are classic state UDAP (unfair-and-deceptive-acts-and-practices) territory; CFPB does not cover general retail. | Don't lead with CFPB — it lacks jurisdiction over most retail/service sellers. |
| `security-deposit` (tenant) | **State AG / state housing or tenant agency** | Small claims (Phase 7) | Landlord-tenant deposit law is state law; most states' AG or a housing agency takes tenant complaints. CFPB has **no** jurisdiction. | Never file with CFPB; it is the wrong forum and signals you don't understand the process. |
| `unpaid-wage-or-clawback` | **State labor/wage agency** (or US DOL Wage & Hour for FLSA) | State AG | Wage claims are handled by a dedicated agency, not the general consumer channels. | Don't route a true wage claim through CFPB/FTC; route to the labor agency (see `dispute-type-playbooks.md`). |
| `auto / mortgage / student loan / payday loan` | **CFPB** | State AG | These are core CFPB markets with the strongest response mechanism. | — |
| Outright fraud / scam (any type) | **FTC ReportFraud** | State AG, FBI IC3 (online) | FTC ReportFraud feeds the law-enforcement database; for online fraud add IC3. | FTC rarely recovers *your* money — pair it with the channel that can. |

**Reading the table:** "Primary" is the channel most likely to produce a tracked
company response on *your* case. "Secondary" adds enforcement weight or fills a
jurisdiction gap. BBB is never a primary enforcement channel — it is a leverage
tool (see §5).

---

## 2. CFPB — Consumer Financial Protection Bureau

**Official portal:** consumerfinance.gov/complaint (the "Submit a complaint" flow).
Phone intake is also available; the online portal produces the cleanest record.

### What it's for
Financial products and services: credit reports and credit bureaus, debt
collection, credit cards, checking/savings accounts and bank fees, mortgages,
auto loans, student loans, payday/title loans, prepaid cards, money-transfer and
payment apps, credit repair, and similar. **This is the single most effective
free escalation channel for financial disputes** because of its tracked-response
mechanism.

### What it can do
- Forward your complaint to the company through a secure portal and give the
  company a deadline to respond (companies generally respond, often within ~15
  days, with a final response typically targeted around 60 days).
- Show you the company's response and let you give feedback on it.
- Publish a (de-identified) version in the public CFPB Consumer Complaint
  Database — companies know this and often resolve to avoid a public black mark.
- Feed patterns into CFPB supervision and enforcement.

### What it cannot do
- It is **not** a court and does **not** order the company to pay you or act as
  your advocate. It does not give legal advice or represent you.
- It does not resolve disputes outside its jurisdiction (retail refunds with no
  bank, landlord deposits, employment) — those get rejected or routed away.
- A response is not a guarantee of the outcome you want; the company may respond
  "we reviewed and decline." That response, however, is documented evidence you
  can use in small claims.

### Required info / fields (typical online flow)
1. **What product or service** the complaint is about (choose category, then
   sub-product, e.g., Credit reporting → Incorrect information on report).
2. **What type of problem** (the portal offers a structured issue list — pick the
   one that matches; e.g., "Information belongs to someone else").
3. **What happened** — a free-text narrative (your facts, dated, neutral).
4. **What would be a fair resolution** — state it concretely (e.g., "Delete the
   account that is not mine and send me a corrected report").
5. **The company's name** (the exact legal entity — see §6 on naming).
6. **Your account/reference numbers** and the company's prior response, if any.
7. **Your contact and identity info** (CFPB needs to route it; not all is shared
   publicly).
8. **Supporting documents** (upload — see attachments below).

### How facts map from `case.json`
| Portal field | `case.json` source |
| --- | --- |
| Product/sub-product | `dispute_type` → CFPB category (see §1 table) |
| Issue type | `assessment.statutory_basis[]` + the specific wrong |
| "What happened" narrative | `chronology.md` collapsed to a tight factual paragraph + key entries in `key_dates[]` |
| "Fair resolution" | `assessment.ask[]` |
| Company name | `counterparty` (verify exact legal entity) |
| Account/reference numbers | from `exhibits/EXHIBIT-INDEX.md` |
| Prior contact | `sent_log[]` (date sent, method, certified-mail tracking #) |
| Attachments | exhibits from `exhibits/` |

### Framing tips (truthful, strongest)
- Lead with the statute where one applies: "Under the Fair Credit Reporting Act,
  15 U.S.C. § 1681i, I disputed this directly and the reinvestigation did not
  correct it." Cite only what you can ground (see `consumer-law-quickref.md`).
- State that you already sent the first letter, with the date and certified-mail
  tracking number — this shows you followed the process.
- Quantify the harm precisely (the exact dollar amount, the specific tradeline,
  the exact fee).
- Put the *ask* in one clean sentence at the end.

### What to attach
- The first letter you sent and proof of mailing (certified-mail receipt /
  return-receipt / tracking printout).
- The company's response, if any.
- The core evidence: the disputed report excerpt, the billing statement showing
  the duplicate charge, the collection letter, the contract clause.
- Keep attachments to the *probative* documents; do not dump everything.

### Realistic outcome
You will usually get a documented company response within weeks. Best case: the
company fixes it to make the complaint go away. Common case: a substantive
response that either resolves it or gives you a clear, dated paper record of
their refusal — which is excellent ammunition for small claims or a state AG
referral. CFPB itself will not litigate your individual case.

---

## 3. FTC ReportFraud (reportfraud.ftc.gov)

### What it's for
Fraud, scams, deceptive marketing, identity theft, and bad marketplace actors.
This is the right channel when the other side is not a legitimate company you have
a contract dispute with, but a **bad actor**: phantom-debt collectors, fake
prize/refund scams, imposter sellers, deceptive subscriptions, and the like.
(Identity theft has its own dedicated FTC site, IdentityTheft.gov, which produces
an FTC Identity Theft Report and a recovery plan — route there for ID theft.)

### What it can do
- Capture your report into the FTC's Consumer Sentinel database, which is shared
  with thousands of law-enforcement agencies and informs investigations and
  enforcement actions.
- Sometimes provide tailored next-step guidance after you file.
- Build the statistical case that triggers FTC enforcement against a company.

### What it cannot do
- **It does not resolve your individual dispute and almost never gets your money
  back directly.** The FTC takes law-enforcement action against patterns of
  conduct; it is not a small-claims substitute and does not mediate your case.
- It does not contact the company on your behalf with a response clock the way
  CFPB does.

### Required info / fields
1. **What happened** — a clear factual narrative.
2. **Who** — the business or scammer's name, and any contact info (phone, email,
   website, address) you have.
3. **When** it happened and **how** they contacted you (phone, email, online,
   in person, mail, social media).
4. **How much money** was involved and how you paid (card, bank transfer, gift
   card, wire, crypto, cash).
5. **Your contact info.**

### How facts map from `case.json`
- Narrative ← `chronology.md`.
- Bad actor ← `counterparty` plus any phone/email/URL in the exhibit index.
- Amount and payment method ← `amount` + the payment exhibit.
- Dates ← `key_dates[]`.

### Framing tips
- Be specific about the *deception*: what they claimed vs. what was true.
- Include every identifier you have for the bad actor — phone numbers and URLs
  are what link reports together into an enforcement case.
- Set realistic expectations in your own head: this is about pattern enforcement.

### What to attach / preserve
The portal is form-based; preserve your evidence (screenshots, the scam message,
payment proof) in `exhibits/` so you can reference it and use it in the channel
that can actually recover money.

### Realistic outcome
You contribute to enforcement and may get tailored guidance. **Pair FTC
ReportFraud with the channel that can recover your money** (your card issuer's
chargeback, your state AG, or small claims). Filing with the FTC *alone* and
expecting a refund is the most common misuse of this channel.

---

## 4. State Attorney General — Consumer Protection Division

### What it's for
General consumer disputes that are not in CFPB's financial lane: defective or
misrepresented goods and services, refused refunds, deceptive business practices,
auto-dealer and home-repair problems, and (in many states) landlord-tenant and
debt-collection conduct. Every state AG has a consumer-protection division and an
online or mail complaint form. Some states route certain matters to a separate
agency (e.g., a Department of Consumer Affairs, a Division of Banking, or a
housing/tenant agency) — **look up YOUR state's intake page; do not assume.**

> **VERIFY (state-specific):** The exact agency, form, jurisdiction, and whether
> the AG mediates individual disputes or only logs patterns varies by state. The
> skill does **not** assert your state's specifics. Find the official page by
> searching "[your state] attorney general consumer complaint" and confirm before
> filing.

### What it can do
- Many state AG offices run an **informal mediation**: they forward your
  complaint to the business and ask for a response, which resolves a meaningful
  share of disputes because businesses don't want an AG file open.
- Log the complaint to detect patterns and, where warranted, bring a
  UDAP/consumer-protection enforcement action.
- Some offices have specialized units (auto, healthcare, housing, charities).

### What it cannot do
- It generally will **not** act as your personal lawyer or sue on your individual
  behalf to recover your specific money — its enforcement actions protect the
  public, and any restitution is at the office's discretion.
- It is not a court; it does not enter a binding judgment for you. If mediation
  fails, small claims remains your route to a judgment.

### Required info / fields (typical)
1. **Your information** and the **business's** exact name and address.
2. **A description of the transaction and the problem** (dated narrative).
3. **The amount in dispute** and what resolution you want.
4. **What you've already done** to resolve it (your first letter, their response).
5. **Copies** of contracts, receipts, correspondence, and your prior letter
   (most AG forms ask you to attach copies, never originals).
6. A statement of whether the matter is **already in court** (many offices will
   not mediate a matter in active litigation).

### How facts map from `case.json`
Same mapping as CFPB (§2): narrative ← `chronology.md`; business ← `counterparty`;
amount ← `amount`; ask ← `assessment.ask[]`; prior steps ← `sent_log[]`;
attachments ← `exhibits/`.

### Framing tips
- Emphasize the **deceptive or unfair practice**, since UDAP statutes are the
  AG's hook (e.g., "advertised as new, delivered refurbished"; "charged after I
  cancelled").
- Note if the conduct looks like a **pattern** ("their reviews show dozens of
  identical complaints") — pattern evidence is what moves an AG.
- State that you tried to resolve it directly first (date + method).

### What to attach
Copies (not originals) of the contract/receipt, your first letter and proof of
mailing, their response, and the core evidence.

### Realistic outcome
A real chance of informal mediation that pressures the business to refund or fix
it, plus a logged record that strengthens any later small-claims case. No
guarantee of individual recovery; treat success as a bonus on top of the paper
trail.

---

## 5. BBB — Better Business Bureau (leverage, not enforcement)

### What it's for
**Pressure, not power.** The BBB is a private nonprofit, not a government
regulator. It has **no legal authority** — it cannot fine, order a refund, or
enforce anything. Its value is reputational: many businesses respond to BBB
complaints to protect their BBB rating and public profile.

### What it can do
- Forward your complaint to the business and request a response, usually within a
  short window.
- Publish the complaint and the business's response (or non-response) on the
  business's public BBB profile, which affects the business's rating.
- Offer voluntary mediation/arbitration if both sides agree.

### What it cannot do
- It cannot compel anything. A business can ignore the BBB entirely (some do).
- It is not a regulator and not a court; do not rely on it for matters that need
  a deadline-driven legal response.

### When to use it
- When the business **cares about its reputation** (consumer-facing brands,
  service businesses with online reviews).
- As a **fast, low-effort parallel** to a real channel (CFPB or AG), purely for
  leverage — never as your only escalation.

### When NOT to use it
- For credit reports, debt collectors, banks → CFPB is far stronger.
- For an outright scammer who doesn't care about reputation → wasted effort.
- As a substitute for preserving your legal deadlines (it does not toll any
  statute of limitations).

### Required info / fields
Business name and location, your contact info, a description of the dispute, the
desired resolution, and any prior contact. Lighter-weight than the regulator
forms.

### Realistic outcome
A meaningful share of BBB complaints get a business response and some get
resolved — but only with businesses that value their rating. Treat any resolution
as upside; keep your real escalation (CFPB/AG/small claims) on track regardless.

---

## 6. Universal framing rules (apply to every channel)

These rules make the complaint credible and protect you. Apply them to every
draft in `complaints/`.

1. **Banner first.** Every drafted complaint in `complaints/` starts with the
   not-legal-advice banner. You are reviewing a draft, not auto-filing.
2. **Name the exact legal entity.** "ABC Collections, LLC," not "those debt
   people." Pull it from the collection letter, the statement, or the contract.
   Naming the wrong entity weakens or derails the complaint and later the suit.
3. **Dates, not adjectives.** "On 2026-05-03 I disputed in writing; on 2026-06-04
   they had not responded," beats "they ignored me forever." Anchor to
   `key_dates[]`.
4. **Cite the statute where one applies, precisely.** Use the exact citation from
   `consumer-law-quickref.md` (e.g., FDCPA 15 U.S.C. § 1692g; FCRA 15 U.S.C.
   § 1681i; FCBA 15 U.S.C. § 1666; EFTA 15 U.S.C. § 1693f). **Never invent a
   citation, case name, or a state statute number you cannot ground.**
5. **State the harm in dollars.** The specific amount, fee, or tradeline.
6. **State one concrete ask.** Mirror `assessment.ask[]`: refund of $X, deletion
   of the tradeline, removal of the fee, correction of the report.
7. **Show you tried first.** Reference your Phase 5 letter with its date and
   certified-mail tracking number. Regulators and businesses respond better to a
   consumer who followed the process.
8. **Neutral tone.** No threats, no insults, no all-caps. The company reads this;
   a judge might too. Anger reads as unreliability.
9. **No exaggeration, no omission.** Overstate nothing; if a fact cuts against
   you, the company will say so and you'll lose credibility. State it accurately.
10. **Attach proof, not volume.** The probative documents only. A focused
    complaint with three strong exhibits beats a sprawling one with thirty.
11. **Keep a copy.** Save the submitted complaint and any confirmation/reference
    number into `complaints/` and log it in `case.json.escalation`. The
    confirmation number is itself evidence.
12. **Don't waive rights.** A regulator complaint is not a settlement. Don't
    write anything ("I'll accept half," "I won't sue if...") that concedes your
    position unless you have decided to settle.

---

## 7. Mistakes that backfire (do NOT do these)

| Mistake | Why it backfires | Do instead |
| --- | --- | --- |
| Filing with the wrong regulator (CFPB for a landlord deposit; FTC expecting a refund) | Rejected or routed away; wastes time and signals you don't understand the process. | Use the §1 channel-selection table. |
| Filing before the first letter / before the company can respond | Looks impatient; you skipped the step that builds your record. | Close Phase 5 first; reference the letter in the complaint. |
| Venting / threatening language | The company reads it; undermines credibility and can read as harassment. | Neutral, dated, factual narrative. |
| Inventing or guessing a statute, case, or state SOL number | Destroys credibility and risks UPL-style overclaiming; one wrong number harms you. | Cite only grounded federal citations from `consumer-law-quickref.md`; flag state items VERIFY. |
| Treating a regulator complaint as a lawsuit / believing it tolls the SOL | A complaint does **not** stop the statute-of-limitations clock; you can miss your suit window while waiting. | Track the SOL via `deadline_calc.py` (Phase 2); escalate AND watch the clock. |
| Naming the wrong entity (DBA vs. legal name) | Complaint may not reach the right company; weakens a later suit. | Confirm the exact legal entity before filing. |
| Dumping every document | Buries the probative facts; reviewers skim. | Attach only the documents that prove the wrong. |
| Conceding facts or fault in the narrative | Hands the company a defense. | State only what helps or is unavoidably true; never admit fault. |
| Relying on BBB alone | No enforcement power; some businesses ignore it. | Use BBB as parallel leverage only, with a real channel running. |
| Forgetting to save the confirmation number | You lose proof you filed and the date you filed. | Log it in `case.json.escalation` immediately. |

---

## 8. Worked example — credit-report error → CFPB complaint (facts pre-filled)

**Scenario (from `case.json`):**
- `dispute_type`: `credit-report-error`
- `role`: consumer
- `counterparty`: "Experian Information Solutions, Inc." (CRA) **and** the
  furnisher "Midtown Auto Finance, LLC"
- `amount`: tradeline showing a $12,400 auto loan that is not the consumer's
- `key_dates[]`: first dispute letter mailed 2026-04-10 (USPS certified, tracking
  on file); reinvestigation result received 2026-05-18 stating "verified as
  accurate" with no correction
- `assessment.statutory_basis[]`: FCRA reinvestigation duty, 15 U.S.C. § 1681i;
  furnisher duty, 15 U.S.C. § 1681s-2(b)
- `assessment.ask[]`: delete the account that is not the consumer's and send a
  corrected report
- `sent_log[]`: bureau dispute + furnisher dispute, both mailed 2026-04-10,
  certified, both with the result/non-result recorded

**CFPB portal answers:**
- **Product / sub-product:** Credit reporting → Incorrect information on your
  report.
- **Issue:** Information belongs to someone else.
- **Company:** Experian Information Solutions, Inc. (file a parallel complaint
  naming Midtown Auto Finance, LLC as the furnisher).

**"What happened" narrative (drafted into `complaints/cfpb-experian.md`):**

> [BANNER]
>
> On 2026-04-10, I sent Experian a written dispute by certified mail (tracking
> #XXXX) regarding an auto-loan tradeline reported in my name by Midtown Auto
> Finance, LLC, in the amount of $12,400. This account is not mine; I never
> opened it and never made any payment on it.
>
> Under the Fair Credit Reporting Act, 15 U.S.C. § 1681i, Experian was required
> to conduct a reasonable reinvestigation. On 2026-05-18, I received a result
> stating the item was "verified as accurate." The tradeline remains on my
> report and was not corrected. The furnisher's duty to investigate disputed
> information under 15 U.S.C. § 1681s-2(b) was likewise not satisfied, because the
> account is not mine and could not have been substantiated.
>
> **Fair resolution:** Delete the Midtown Auto Finance auto-loan account
> ($12,400) from my credit file because it does not belong to me, and send me a
> corrected report reflecting the deletion.

**Attachments:** the 2026-04-10 dispute letter; the certified-mail receipt and
tracking printout; the 2026-05-18 reinvestigation result; the credit-report
excerpt showing the disputed tradeline.

**After filing:** save the CFPB confirmation number into
`case.json.escalation = {channel:"CFPB", filed_date:"2026-06-23",
confirmation:"<number>", company:"Experian Information Solutions, Inc.",
rationale:"Reinvestigation failed; FCRA § 1681i; CFPB has CRA jurisdiction and a
tracked-response mechanism"}`.

**Next action surfaced by the tracker:** "Await CFPB-routed company response;
if not corrected, the documented refusal supports a small-claims/Phase 7
evaluation — and the SOL (VERIFY, Phase 2) keeps running, so monitor it."

**Why this works:** it names the exact entities, cites only grounded federal
statutes, anchors every claim to a date and a tracking number, states one clean
ask, attaches only probative proof, and feeds directly into the next phase
without conceding anything or guaranteeing a result.

---

## 9. Phase-6 exit checklist (must be true before advancing)

- [ ] Phase 5 letter is closed in `sent_log[]` (response recorded OR deadline
      lapsed).
- [ ] Channel chosen via the §1 table and justified.
- [ ] Complaint drafted into `complaints/`, headed by the banner.
- [ ] Only grounded citations used; every state-specific item flagged VERIFY.
- [ ] Exact legal entity named; one concrete ask stated.
- [ ] Probative exhibits attached; nothing conceded; tone neutral.
- [ ] After filing: confirmation number and rationale written to
      `case.json.escalation`.
- [ ] SOL clock (Phase 2) re-checked — the complaint does **not** toll it.
- [ ] Tracker updated with the next action and its deadline.

> Reminder: this skill prepares the complaint and explains the forums and their
> rules. **You** confirm the facts, **you** pick the forum, **you** file. If the
> matter shows any attorney-escalation trigger (amount over the small-claims cap,
> likely counterclaims, retaliation, garnishment, criminal exposure, or facts in
> genuine dispute), see `not-legal-advice-and-escalation.md` and consider counsel.
