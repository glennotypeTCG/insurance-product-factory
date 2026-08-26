# Evaluation Scaffolding

The factory should be evaluated on coherence, not volume.

## Product Spec Checks

- JSON Schema validates.
- Rating variables count is 3-6.
- Anchor policy rating inputs exactly match rating variables.
- Artifact anchor policy id matches the spec anchor policy id.
- Pricing can produce expected loss, gross premium, rate on line, and expected loss ratio.

## Artifact Checks

- Trigger is identical or simplification is explicitly justified.
- Payout cap is unchanged.
- Anchor premium matches the pricing memo.
- Quick quote output is within 10% of anchor premium.
- Reinsurance submission does not introduce new coverage logic.

## Pricing Checks

- Expected loss equals frequency times severity.
- Gross premium applies target loss ratio, expense load, and profit margin.
- Frequency 2x stress is visible.
- Severity +30% stress is visible.
- Break frequency at 80% loss ratio is visible.

## Adapter Checks

- Product code equals canonical product id.
- Coverage limit equals anchor coverage limit.
- Trigger text maps from canonical trigger.
- Rating input names match canonical rating variables.
- Underwriting guardrails are preserved.
