# Intake Flow v2.1 — Front-End Contract

**Audience:** an AI agent implementing or modifying the front end at `insproductfactory.lovable.app`.

**Scope:** front-end intake flow only. Downstream flows — carrier interactions, placement handoffs, counterparty presentation, negotiation, and binding — are assumed unchanged by this contract. Do not modify them unless separately instructed.

## 1. Product Context

Insurance Product Factory (IPF) is a **risk specification and design service — not an insurer, not a broker.** A user tells us what they want to protect and what they are worried might happen to it; the system reshapes that into a structured protection concept, negotiates a hypothetical claims protocol, models expected loss, shows an **indicative, non-binding cost range**, and — only on explicit user authorization — routes the specification to licensed intermediaries and potential risk-taking counterparties.

Core mental model: **Priceline for protection.** The user submits a conditional request into an uncertain market. Nothing is purchased on this site. There may be no counterparty at any price. The product may not even be insurance; it may become a service contract or another structure. Every screen must be honest about this.

## 2. Language Rules

### Layer 1 — Plain English replaces industry vocabulary in ALL user-facing copy

| Internal term | Consumer-facing language |
|---|---|
| risk | *what you want to protect* + *what could go wrong* — always two pieces, never one word |
| exposure | *what you're protecting* / *what's at stake* |
| peril / event / trigger | *what could go wrong* / *the thing you hope never happens* |
| loss | *the damage or cost if it happens* |
| limit | *the most you'd receive* |
| deductible / retention | *the part you'd cover yourself* |
| fortuitous | *accidental, unexpected, and unwanted* |
| claim | *asking for the money when it happens* |
| underwriting / placement | *finding someone willing to back this* |

These substitutions apply to every rendered string, including error messages, confirmations, emails, help text, and empty states. Internal/API naming may retain insurance terminology.

### Layer 2 — Compliance vocabulary

- never **"quote"** → **"indicative, non-binding estimate"**
- never **"coverage" / "policy"** pre-placement → **"protection concept" / "draft specification"**
- never **"premium"** → **"estimated cost range"**
- never **"you're eligible"** → **"may be suitable for presentation"**
- never **"Buy" / "Apply" / "Get covered" / "Get a quote"** on buttons → **"Request presentation to risk-takers"**
- never call the product **"insurance"** pre-classification → **"protection product, which may take the form of insurance, a service contract, or another structure"**

## 3. Why the Flow Is Built This Way

The legal exposure of this product lives in the front end. If any screen implies protection exists, quotes a price as purchasable, or lets a user proceed without acknowledging uncertainty, IPF risks being treated as an unlicensed insurance seller or as deceptive under consumer-protection law.

Therefore:

- disclosure is placed at the moment each misunderstanding could arise, not buried in footer links
- the estimate screen carries its own disclaimer at equal visual weight to the number
- the presentation button carries its own authorization and uncertainty acknowledgment
- every acknowledgment is logged with timestamp, session/user ID, and disclosure-version hash
- every estimate shown is logged with model version and disclaimer text
- every placement authorization is logged with spec version and recipients
- every diff decision is logged
- opt-outs are logged with the estimate shown
- plain English is itself a compliance feature

## 4. Intake Sequence

### Stage 0 — Landing

Hero:

> **What do you want to protect?**
> **What could go wrong?**

Sub-hero disclosure must state that IPF is an exploratory design studio, not an insurance company, not an application, and protection may never become available.

Persistent footer on every page: **Disclosures / Terms / Privacy**.

### Stage 1 — Gate

Required unchecked checkbox before intake begins. User acknowledges:

- IPF is not an insurance company
- nothing here creates protection
- the process is exploratory
- protection may be unavailable at any price
- **Do not cancel or reduce any protection you already have based on this process.**

Progress is blocked until checked. Log the acknowledgment.

### Stage 2 — Two-Question Intake → Reshape

Q1 captures **what you're protecting**.

Q2 captures **what could go wrong**.

System playback:

> So if **[what could go wrong]** happened to **[what you're protecting]**, you'd want money to show up. Is that what you meant?

Fortuity filter appears here, not in the hero:

> One thing to know: we design around events that are **accidental, unexpected, and unwanted**. If it's something you could cause or control, this isn't the right tool.

Banner: **Draft concept — not an offer.**

If the concept may be non-insurance, say so here.

### Stage 3 — Claims Conversation

Hypothetical protocol negotiation, phrased plainly:

> If **[what could go wrong]** actually happened, would you be able and willing to **[show/do Y]**?

Intro copy must state:

- these questions are hypothetical
- they create no obligations because no contract exists
- answers shape what risk-takers see
- answer accurately

Internal routing may distinguish objective/verifiable proof from subjective proof. Never surface **parametric** or **indemnity** to the user. Instead describe:

- **money paid automatically when the event is confirmed**
- **money paid after showing the damage or cost**

### Stage 4 — Model → Indicative Estimate

For novel situations, show a **range, never a point estimate**.

Above the range:

> **Indicative estimate — not a quote, not an offer.**

Below the range, at equal or greater visual prominence than the estimate itself:

- terms are set solely by whoever backs this, after their own review
- final terms may differ materially
- the request may be declined outright
- the user cannot purchase at this figure

Two plain-English levers:

- **The most you'd receive**
- **The part you'd cover yourself**

Note: adjusting them changes the estimate only.

### Stage 5 — Opt-Out or Proceed

If the user exits, confirm:

- nothing was created
- nothing is owed
- de-identified information about situations explored here may inform products designed in the future, subject to the Privacy Policy

Log the opt-out with the estimate shown.

### Stage 6 — Request Presentation

Button text:

> **Request presentation to risk-takers**

Required unchecked authorization checkbox. User authorizes transmission of the specification to licensed intermediaries/counterparties and acknowledges:

- no assurance anyone will accept
- final terms may differ materially
- nothing is owed if no one accepts
- the user remains **unprotected unless and until a backer issues binding written confirmation and the user accepts it**

This is where the front end hands off to the unchanged placement flow.

### Stage 7 — Terms Returned

If backer terms differ from the estimate, show an explicit diff across:

- price
- the most you'd receive
- the part you'd cover yourself
- what's not included
- legal form

Display:

> **You are under no obligation to accept.**

Binding occurs per the backer's confirmation, never by clicking a button on this site.

### Stage 8 — Decline Outcome

If no one accepts:

- state plainly that this is a common outcome for unusual situations
- nothing is owed
- the user remains unprotected
- suggest a licensed insurance professional for existing products
- optionally offer an opt-in to be notified if appetite for this situation changes

## 5. Non-Negotiable Build Requirements

1. All checkboxes default unchecked and block progress.
2. Log every acknowledgment, every estimate shown with model version and disclaimer text, every presentation authorization with spec version and recipients, every opt-out with estimate, and every returned-term diff decision.
3. Estimate disclaimers render at equal or greater visual prominence than the estimate itself; never gray fine print under a big number.
4. Legal pages — Exploratory Process Disclosure, Terms of Use, Privacy Policy — exist as standing routes and are linked from every relevant stage.
5. No screen may collect payment information. No money is touched pre-binding.
6. Layer 1 vocabulary applies to all user-facing strings, including errors, emails, and confirmations.

## 6. What Must Not Change

The downstream machinery — how specifications are packaged, presented to carriers/counterparties, negotiated, and bound — is out of scope and presumed working as designed.

If implementing this intake contract appears to require a downstream change, **flag it rather than making it**.
