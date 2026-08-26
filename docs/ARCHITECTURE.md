# Architecture

Insurance Product Factory uses a hub-and-spoke architecture.

The hub is the canonical product spec. Everything else is either a validation layer, an artifact generated from the spec, or an adapter that translates the spec into a downstream system.

## Flow

```text
risk description
  -> product spec extraction
  -> pricing adequacy gate
  -> anchor policy lock
  -> artifact package
  -> consistency evaluation
  -> downstream adapters
```

## Core Modules

| Module | Role |
|---|---|
| `models.py` | Typed access to canonical spec fields |
| `validation/product_spec.py` | JSON Schema plus factory discipline checks |
| `pricing/engine.py` | Expected loss, gross premium, ROL, stress tests |
| `artifacts/manifest.py` | Required artifact set and cross-artifact reconciliation contract |
| `adapters/socotra/` | First downstream product configuration reference target |
| `skills/insurance-product-factory/SKILL.md` | Codex orchestration instructions |

## Design Principles

- The spec is more important than prose.
- The anchor policy is the audit trail.
- Artifacts must simplify without changing economics.
- Pricing assumptions must be named, not hidden in a blended rate.
- Adapters must preserve semantics before they chase platform-specific completeness.

## What This Is Not Yet

This first version is not a full rating engine, Socotra deployment package, regulatory filing generator, or actuarial model. It is the coherent factory frame those systems can attach to.
