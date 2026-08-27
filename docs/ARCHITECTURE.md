# Architecture

Insurance Product Factory uses a hub-and-spoke architecture.

The hub is the canonical product spec. Everything else is either an intake/translation layer, a validation layer, an artifact generated from the spec, or an adapter that translates the spec into a downstream system.

## End-to-End Flow

```text
consumer intake
  -> plain-English protection need
  -> intake gate + acknowledgments
  -> concept reshape + fortuity screen
  -> hypothetical claims conversation
  -> canonical product spec extraction
  -> pricing adequacy gate
  -> indicative non-binding estimate range
  -> opt-out OR presentation authorization
  -> anchor policy lock
  -> artifact package
  -> consistency evaluation
  -> downstream adapters / placement machinery
```

The consumer-facing intake boundary is governed by `docs/INTAKE_FLOW_V2_1.md`. Internal insurance vocabulary may exist behind that boundary; it must not leak into consumer-facing strings.

## Core Modules and Contracts

| Module / Contract | Role |
|---|---|
| `docs/INTAKE_FLOW_V2_1.md` | Binding front-end sequence, vocabulary, disclosures, gates, and scope boundary |
| `schemas/intake-audit-event.schema.json` | Machine-readable contract for acknowledgment, estimate, opt-out, authorization, and diff-decision logging |
| `models.py` | Typed access to canonical spec fields |
| `validation/product_spec.py` | JSON Schema plus factory discipline checks |
| `pricing/engine.py` | Expected loss, gross premium, ROL, stress tests |
| `artifacts/manifest.py` | Required artifact set and cross-artifact reconciliation contract |
| `adapters/socotra/` | First downstream product configuration reference target |
| `skills/insurance-product-factory/SKILL.md` | Orchestration instructions |

## Interface Boundary

The intake front end is a translation and authorization layer, not a selling surface.

It may:

- collect what the user wants to protect and what could go wrong
- reshape that need into a draft concept
- collect hypothetical proof/claims-protocol preferences
- show an indicative, non-binding estimate range
- collect explicit authorization to present the specification to licensed intermediaries/counterparties

It may not:

- imply protection exists
- present an estimate as a purchasable quote or offer
- collect payment information pre-binding
- bind anything through an IPF click
- silently modify downstream placement, negotiation, or binding behavior

## Design Principles

- The canonical spec is the internal source of truth.
- The intake contract is the consumer-interface source of truth.
- The anchor policy is the internal audit trail.
- Consumer copy must use plain English and preserve legal/commercial uncertainty.
- Disclosures appear at the moment the relevant misunderstanding could arise.
- Artifacts may simplify for an audience but may not change economics.
- Pricing assumptions must be named internally, not hidden in a blended rate.
- Adapters must preserve semantics before chasing platform-specific completeness.
- Front-end changes must stop at the placement handoff unless a downstream change is separately authorized.

## What This Is Not Yet

This repository still does not contain the Lovable front-end implementation itself. `docs/INTAKE_FLOW_V2_1.md` is the implementation contract for that front end. The current codebase is also not a full rating engine, Socotra deployment package, regulatory filing generator, or actuarial model.
