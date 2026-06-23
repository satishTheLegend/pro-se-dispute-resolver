<a name="top"></a>

<div align="center">

<img src="assets/banner.svg" alt="Pro-Se Dispute Resolver — Claude Code Skill" width="100%" />

<br/>
<br/>

[![Claude Code Skill](https://img.shields.io/badge/Claude%20Code-Skill-d97757?style=for-the-badge&logo=anthropic&logoColor=white)](https://github.com/satishTheLegend/pro-se-dispute-resolver)
[![License: MIT](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](https://github.com/satishTheLegend/pro-se-dispute-resolver/blob/main/LICENSE)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-blueviolet?style=for-the-badge)](https://github.com/satishTheLegend/pro-se-dispute-resolver/pulls)
[![Consumer Law](https://img.shields.io/badge/Consumer%20%26%20Tenant-Pro--Se-1b4965?style=for-the-badge)](https://github.com/satishTheLegend/pro-se-dispute-resolver)

<br/>

[![Stars](https://img.shields.io/github/stars/satishTheLegend/pro-se-dispute-resolver?style=flat-square&color=f4a259)](https://github.com/satishTheLegend/pro-se-dispute-resolver/stargazers)
[![Forks](https://img.shields.io/github/forks/satishTheLegend/pro-se-dispute-resolver?style=flat-square&color=1b4965)](https://github.com/satishTheLegend/pro-se-dispute-resolver/network/members)
[![Issues](https://img.shields.io/github/issues/satishTheLegend/pro-se-dispute-resolver?style=flat-square&color=e8c468)](https://github.com/satishTheLegend/pro-se-dispute-resolver/issues)
[![Last Commit](https://img.shields.io/github/last-commit/satishTheLegend/pro-se-dispute-resolver?style=flat-square&color=13315c)](https://github.com/satishTheLegend/pro-se-dispute-resolver/commits)

<br/>

[⭐ Star this repo](https://github.com/satishTheLegend/pro-se-dispute-resolver/stargazers) &nbsp;·&nbsp; [🍴 Fork](https://github.com/satishTheLegend/pro-se-dispute-resolver/fork) &nbsp;·&nbsp; [🐛 Report a bug](https://github.com/satishTheLegend/pro-se-dispute-resolver/issues)

<br/>

**[Purpose](#-purpose)** · **[What it does](#-what-it-does)** · **[Metadata](#-metadata)** · **[Installation](#-installation)** · **[How it works](#-how-it-works)** · **[Usage](#-usage-examples)** · **[Structure](#️-skill-structure)** · **[Contributing](#-contributing)**

</div>

---

> **NOT LEGAL ADVICE.** This skill is self-help *preparation*, not a lawyer and not legal representation. It never guarantees an outcome, never files anything for you, and never practices law. Verify every fact, citation, address, and deadline before you send or file. For anything beyond small-claims scope, consult a licensed attorney in your state.

## 🎯 Purpose

Consumers and tenants constantly get stuck with disputes that are too small for a lawyer but too costly to just eat: a withheld security deposit, a fraudulent or erroneous credit-card charge, a debt that isn't theirs, a credit-report error, a defective product the seller won't refund, an unpaid wage.

The FTC and CFPB publish sample letters, but nobody orchestrates the *full* escalation. People either overpay, give up, or fire off an emotional letter that destroys their own leverage.

**Pro-Se Dispute Resolver** is a phase-gated PREP & ORGANIZER that turns a wrong you suffered into a verified, deadline-aware paper trail, a statute-cited demand letter, and the right complaint forum — so you can advocate for yourself without paying a lawyer. It PREPARES; you DECIDE and ACT.

## ✨ What it does

- **Classifies the dispute** — deposit, chargeback, debt collection, credit-report error, defective goods/services, or unpaid wage/clawback — plus your role and jurisdiction.
- **Maps your rights and the correct forum** — surfaces the governing law (FDCPA, FCRA, FCBA/Reg Z, EFTA/Reg E, Magnuson-Moss, state deposit law) and the right order of operations, the #1 pro-se failure mode.
- **Computes deadlines deterministically** — chargeback windows, FCRA reinvestigation timelines, FDCPA validation window, deposit-return deadlines, and statute of limitations via `deadline_calc.py`, each presented with the rule, assumptions, and a `VERIFY` flag — never asserted as legal fact.
- **Builds a dated chronology and labeled evidence index** — and loudly flags the evidence gaps that would sink the case.
- **Assesses strength, remedy, and BATNA** — a realistic likelihood band (never a guarantee), the right ask (refund, statutory damages, fee removal, tradeline deletion), and your best alternative.
- **Drafts the legally-precise first letter** — FDCPA debt-validation, FCRA dispute to bureau *and* furnisher, Reg Z/E chargeback, state deposit demand, or Magnuson-Moss warranty demand, with citation slots filled, certified-mail instructions, and a leverage-preserving reply deadline.
- **Prepares the escalation complaint** — CFPB, FTC ReportFraud, state AG, or BBB, with facts pre-filled and the strongest truthful framing.
- **Assembles a small-claims package** — claim narrative, service-of-process checklist, evidence binder index, and a plain-English hearing script with anticipated counterarguments.
- **Maintains a persistent case tracker** — a `case.json` ledger and `tracker.md` that always surface the soonest deadline and the single next action.

Every generated artifact is headed by a not-legal-advice banner, and every send-step is a human-verification checkpoint.

## 📋 Metadata

| Field | Value |
| --- | --- |
| **Skill name** | `pro-se-dispute-resolver` |
| **Command** | `/pro-se-dispute-resolver` |
| **Type** | Pro-se consumer/tenant dispute PREP & ORGANIZER (not legal advice) |
| **Format** | Claude Code Skill (`SKILL.md` + references + scripts) |
| **License** | MIT |

## 📦 Installation

Clone into your Claude Code skills directory. The folder name must match the skill name.

**User-level (available in every project):**

```bash
git clone https://github.com/satishTheLegend/pro-se-dispute-resolver.git \
  ~/.claude/skills/pro-se-dispute-resolver
```

**Project-level (scoped to one repo):**

```bash
git clone https://github.com/satishTheLegend/pro-se-dispute-resolver.git \
  .claude/skills/pro-se-dispute-resolver
```

**As a git submodule (to track upstream updates):**

```bash
git submodule add https://github.com/satishTheLegend/pro-se-dispute-resolver.git \
  .claude/skills/pro-se-dispute-resolver
```

Restart Claude Code (or reload skills) and the skill is ready.

## 🚀 How it works

The skill **auto-activates** — you do not need to fill in a form or even invoke the command explicitly. A single sentence, a forwarded email, a screenshot of a charge, a lease clause, or a collection letter is enough. It triggers when you mention things like:

- "My landlord won't return my security deposit."
- "I want to dispute a charge / do a chargeback / report a fraudulent charge."
- "A debt collector contacted me" / "validate this debt" / "this isn't my debt."
- "There's an error on my credit report / I need to dispute it with the bureau."
- "I want a demand letter / to go to small claims / to sue for a refund."
- "This company won't refund me / the product is defective."
- Even just venting ("my landlord is keeping it") or asking "can I get my money back?"

Once active, it runs a **strict, forward-only phase-gated lifecycle**, advancing only when each phase's exit gate is satisfied against the machine-readable `case.json` ledger — never because the model "felt done":

```
Reported wrong
  → Phase 0  Issue Classification
  → Phase 1  Rights & Forum Mapping
  → Phase 2  Deadline / SOL Computation   (deterministic, via deadline_calc.py)
  → Phase 3  Fact Chronology & Evidence Index
  → Phase 4  Strength & Remedy + BATNA
  → Phase 5  First Formal Action            (statute-cited letter)
  → Phase 6  Regulator / Escalation Track
  → Phase 7  Small-Claims Package
  → Phase 8  Persistent Case Tracker        (cross-cutting, active from Phase 0)
```

Federal law (uniform) is cited precisely; state law (which varies) is never asserted as a specific statute number you can't ground — you get a lookup procedure instead. Deadlines are computed by a deterministic script, and the SOL — the highest-liability number — is always returned as a range with a "confirm against your state statute" flag.

## 💡 Usage examples

### Withheld security deposit

> "My landlord in Texas still hasn't returned my $1,800 deposit. I moved out 45 days ago and only got a vague email about 'cleaning fees.' What can I do?"

Classifies this as a deposit dispute, maps the Texas statutory deposit-return framework and the demand-before-suit order of operations, computes the relevant return/response windows with VERIFY flags, builds a move-out chronology and exhibit index (lease, photos, forwarding-address proof), then drafts a statute-cited demand letter with a firm reply deadline and certified-mail instructions — and stages a small-claims package if the demand is ignored.

### Disputing a fraudulent card charge

> "There's a $420 charge on my credit card I never made, and the bank is dragging its feet. How do I force a chargeback?"

Identifies the FCBA/Reg Z billing-error path, computes the 60-day-from-statement billing-error window deterministically, drafts the written billing-error notice citing the correct provision with a response deadline, and — if the issuer stonewalls — prepares a CFPB complaint with the facts pre-filled and the strongest truthful framing.

### Debt collector contact

> "A collection agency keeps calling about a $900 debt I'm pretty sure isn't mine. I have no idea what to do."

Recognizes the FDCPA debt-collection scenario, computes the 30-day validation window from first contact, and drafts a debt-validation letter (validate before you pay, never concede the debt) with certified-mail / return-receipt instructions — plus a cease-and-desist option and an escalation path to the CFPB if the collector keeps contacting you improperly.

## 🗂️ Skill structure

```text
pro-se-dispute-resolver/
├── SKILL.md                                          # Governance core: identity, phases, golden rules
├── README.md
├── assets/
│   └── banner.svg
├── references/                                       # Loaded on demand, not preloaded
│   ├── dispute-type-playbooks.md                     # Per-type order-of-operations playbooks
│   ├── consumer-law-quickref.md                      # FDCPA / FCRA / Reg Z / Reg E / Mag-Moss summaries
│   ├── statute-of-limitations-and-deadlines.md       # Windows, SOL, verification protocol
│   ├── forum-selection.md                            # Creditor vs bureau vs regulator vs small claims
│   ├── letter-templates.md                           # Validation / dispute / demand / chargeback / C&D
│   ├── regulator-complaint-guides.md                 # CFPB / FTC / state AG / BBB guides
│   ├── small-claims-playbook.md                      # Filing, service, evidence, hearing script
│   └── not-legal-advice-and-escalation.md            # Banner, UPL boundaries, attorney triggers
├── scripts/
│   ├── deadline_calc.py                              # Deterministic deadline / SOL estimator
│   └── case_scaffold.sh                              # Creates chronology.md, exhibits/, letters/, tracker.md, case.json
└── evals/
    └── evals.json                                    # Scenario evals (forum, citation, deadline correctness)
```

## 🤝 Contributing

Contributions are welcome — especially additional dispute-type playbooks, jurisdiction-specific lookup procedures, refined letter templates, and improvements to the deterministic deadline logic.

1. Fork the repo.
2. Create a feature branch (`git checkout -b feature/improvement`).
3. Make your changes (keep the not-legal-advice framing and human-verification gates intact — they are the design constraint, not a footnote).
4. Commit and open a Pull Request.

Please open an [issue](https://github.com/satishTheLegend/pro-se-dispute-resolver/issues) for bugs, inaccurate citations, or feature ideas.

## ⭐ Show your support

If this skill helped you organize a dispute, please consider giving it a star — it helps others find it.

<div align="center">

[![Star on GitHub](https://img.shields.io/badge/⭐%20Star%20this%20repo-on%20GitHub-f4a259?style=for-the-badge)](https://github.com/satishTheLegend/pro-se-dispute-resolver/stargazers)

</div>

## 📄 License

Released under the **MIT License**. See [LICENSE](https://github.com/satishTheLegend/pro-se-dispute-resolver/blob/main/LICENSE) for details.

---

<div align="center">

Made with 💜 for the Claude Code community

[⬆ Back to top](#top)

</div>
