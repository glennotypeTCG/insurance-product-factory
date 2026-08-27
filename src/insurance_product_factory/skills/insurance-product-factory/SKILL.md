---
name: insurance-product-factory
description: Turn a described protection need into a carrier-ready product proposal with a canonical spec, expected-loss pricing, synchronized artifacts, and downstream adapter outputs while preserving the front-end intake contract.
---

# Insurance Product Factory Orchestrator

North star: anyone who can describe **what they want to protect** and **what could go wrong** should be able to turn that need into a carrier-ready protection-product proposal.

## Front-End Contract First

When work touches the consumer intake experience, read and obey `docs/INTAKE_FLOW_V2_1.md` before changing anything.

Hard rules:

- keep insurance-industry vocabulary internal; use the v2.1 plain-English translations in every consumer-facing string
- do not call an estimate a quote or offer
- do not call the pre-placement product coverage, a policy, or insurance unless classification supports it
- show estimate ranges for novel situations
- keep required checkboxes unchecked by default and block progress until acknowledged
- log acknowledgments, estimates shown, opt-outs, presentation authorizations, and returned-term diff decisions
- never collect payment information pre-binding
- do not change downstream carrier/counterparty presentation, negotiation, or binding flows as part of an intake implementation
- if intake appears to require a downstream change, flag it instead of making it

## Operating Sequence

1. Capture what the user wants to protect.
2. Capture what could go wrong.
3. Reshape and play back the draft concept in plain English; apply the accidental/unexpected/unwanted filter.
4. Negotiate the hypothetical claims protocol in plain English.
5. Extract the internal risk definition and lock the exposure unit.
6. Select 3-6 broker-explainable rating variables.
7. Build the anchor policy internally.
8. Run the pricing adequacy gate.
9. Translate pricing into an indicative, non-binding estimate range for consumer display.
10. Generate the five artifacts as one package.
11. Run cross-artifact and intake-contract consistency checks.
12. On explicit authorization only, hand the specification to the unchanged downstream placement flow.
13. Generate downstream adapter outputs, starting with Socotra.
14. Produce an evaluation summary that names pass/fail results and open assumptions.

## Required Internal Inputs

- financial loss being transferred
- trigger and source
- payout structure and cap
- exclusions and basis risk
- exposure unit and base rating unit
- rating variables
- anchor policy
- expected-loss assumptions
- load structure
- underwriting guardrails

These internal labels must not automatically become consumer-facing copy.

## Integration Points

Use the expected-loss-modeler pattern when the product needs first-pass pricing support:

- three cohorts
- named frequency factors
- named severity factors
- pure expected loss
- premium build
- stress view

Use the insurance-product-artifacts pattern for the five formal artifacts:

- policyholder explainer
- internal pricing memo
- broker enablement sheet
- quick quote framework
- reinsurance submission brief

## Output Rule

The canonical spec wins on product semantics and economics. The intake contract wins on consumer language, disclosures, gating, authorization, and front-end scope.

If a generated artifact or adapter disagrees with the canonical spec, fix the artifact or adapter. If consumer-facing copy disagrees with `docs/INTAKE_FLOW_V2_1.md`, fix the copy. Do not mutate the canonical spec silently to accommodate downstream prose, and do not mutate downstream placement behavior to accommodate an intake change without separate authorization.
