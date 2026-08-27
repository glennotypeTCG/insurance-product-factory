# Evaluation Scaffolding

The factory should be evaluated on coherence, consumer honesty, and preservation of the boundary between intake and downstream placement.

## Product Spec Checks

- JSON Schema validates.
- Rating variables count is 3-6.
- Anchor policy rating inputs exactly match rating variables.
- Artifact anchor policy id matches the spec anchor policy id.
- Pricing can produce expected loss, gross premium, rate on line, and expected loss ratio internally.

## Intake / UI Compliance Checks

- Landing asks **"What do you want to protect?"** and **"What could go wrong?"**; it does not ask users to "describe the risk."
- All consumer-facing strings obey the Layer 1 plain-English translation rules in `docs/INTAKE_FLOW_V2_1.md`.
- Pre-placement UI does not render prohibited terms such as quote, premium, coverage, policy, eligible, Buy, Apply, Get covered, or Get a quote in the prohibited meanings defined by the intake contract.
- Initial gate checkbox defaults unchecked and blocks progress.
- Presentation-authorization checkbox defaults unchecked and blocks handoff.
- The fortuity message appears during concept reshape, not as landing-page jargon.
- Novel situations display an estimate range rather than a point estimate.
- The estimate is labeled **"Indicative estimate — not a quote, not an offer."**
- Estimate disclaimers have equal or greater visual prominence than the estimate itself.
- Consumer levers are labeled **"The most you'd receive"** and **"The part you'd cover yourself."**
- No payment information is collected before binding.
- Legal routes for Exploratory Process Disclosure, Terms of Use, and Privacy Policy are present and linked from the relevant flow stages.
- Returned backer terms show an explicit diff when they differ from the indicative estimate.
- No IPF front-end click is represented as creating binding protection.

## Logging Checks

Events conform to `schemas/intake-audit-event.schema.json` and include, as applicable:

- initial acknowledgment with timestamp, session/user ID, disclosure text, and disclosure-version hash
- every estimate shown with estimate range, model version, and disclaimer text
- opt-out with the estimate shown
- presentation authorization with spec version, recipients, and disclosure-version hash
- returned-terms diff decision

## Scope-Preservation Checks

- Intake changes do not alter carrier/counterparty packaging, placement, negotiation, or binding behavior unless separately authorized.
- If a front-end requirement appears to require a downstream change, implementation flags the dependency rather than silently changing downstream machinery.

## Artifact Checks

- Trigger is identical or simplification is explicitly justified internally.
- Payout cap is unchanged.
- Anchor premium matches the pricing memo internally.
- Quick quote output is within 10% of anchor premium internally.
- Reinsurance submission does not introduce new coverage logic.
- Consumer-facing derivatives translate technical terms without changing the economics.

## Pricing Checks

- Expected loss equals frequency times severity.
- Gross premium applies target loss ratio, expense load, and profit margin.
- Frequency 2x stress is visible internally.
- Severity +30% stress is visible internally.
- Break frequency at 80% loss ratio is visible internally.

## Adapter Checks

- Product code equals canonical product id.
- Coverage limit equals anchor coverage limit.
- Trigger text maps from canonical trigger.
- Rating input names match canonical rating variables.
- Underwriting guardrails are preserved.
