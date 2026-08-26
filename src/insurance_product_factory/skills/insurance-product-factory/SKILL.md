---
name: insurance-product-factory
description: Turn a described risk into a carrier-ready insurance product proposal with a canonical spec, expected-loss pricing, synchronized artifacts, and downstream adapter outputs.
---

# Insurance Product Factory Orchestrator

North star: anyone who can describe a risk should be able to turn it into a carrier-ready insurance product proposal.

## Operating Sequence

1. Extract the risk definition.
2. Lock the exposure unit.
3. Select 3-6 broker-explainable rating variables.
4. Build the anchor policy.
5. Run the pricing adequacy gate.
6. Generate the five artifacts as one package.
7. Run cross-artifact consistency checks.
8. Generate downstream adapter outputs, starting with Socotra.
9. Produce an evaluation summary that names pass/fail results and open assumptions.

## Required Inputs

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

The canonical spec wins. If a generated artifact or adapter disagrees with the canonical spec, fix the artifact or adapter. Do not mutate the spec silently to accommodate downstream prose.
