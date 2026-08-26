# Canonical Product Spec

The canonical product spec is the source of truth for a product package.

It must answer:

- What financial loss is transferred?
- What event triggers payout?
- How is payout calculated?
- What is the exposure unit?
- Which 3-6 rating variables explain price?
- What is the anchor policy?
- What are the expected loss and gross premium assumptions?
- What underwriting guardrails keep the book controllable?
- Which downstream adapters should be generated?

See [../schemas/product-spec.schema.json](../schemas/product-spec.schema.json) for the machine-readable contract and [../examples/parametric-flood/product-spec.json](../examples/parametric-flood/product-spec.json) for a complete example.

## Required Discipline

The product spec must remain small enough that a broker, actuary, and implementation engineer can all point to the same field and agree what it means.

Rating variables are intentionally capped at six. If more factors are needed, the product is not ready for broker-side quick quote.
