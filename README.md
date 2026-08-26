# Insurance Product Factory

Anyone who can describe a risk should be able to turn it into a carrier-ready insurance product proposal.

Insurance Product Factory is a repo pattern, schema, and orchestration skill for converting a plain-English risk idea into a coherent insurance product package:

- one canonical product specification
- one exposure unit
- one anchor policy
- one expected-loss and premium logic
- five synchronized go-to-market and capacity artifacts
- downstream adapter outputs, starting with Socotra

This repository is intentionally product-led. The canonical product spec is the source of truth; artifacts, pricing exhibits, quote logic, and adapter files are generated or validated against it.

## What This Repo Contains

| Area | Purpose |
|---|---|
| `schemas/` | JSON Schema for the canonical insurance product spec |
| `src/insurance_product_factory/` | Validation, pricing, artifact planning, and adapter modules |
| `src/insurance_product_factory/skills/` | Codex orchestrator skill for running the factory |
| `examples/` | End-to-end parametric flood example and integration references |
| `docs/` | Architecture, product spec, artifact, adapter, and evaluation docs |
| `tests/` | Contract tests for the initial factory spine |

## Quick Start

```bash
python -m pip install -e ".[dev]"
pytest
python -m insurance_product_factory examples/parametric-flood/product-spec.json
```

The CLI validates a product spec, calculates the anchor policy economics, checks artifact consistency, and emits a Socotra draft configuration.

## Factory Discipline

Every product must pass the same gates:

1. Risk definition is explicit.
2. Exposure unit is stable across every artifact.
3. Rating variables are limited to 3-6 broker-explainable factors.
4. Anchor policy numbers reconcile everywhere.
5. Expected loss, loads, premium, and rate-on-line are transparent.
6. Socotra configuration traces back to the canonical spec.

The first implementation is deliberately small, inspectable, and strict. It is a foundation for agentic generation, not a black-box rating engine.

## Current Status

This is the initial repository buildout. It includes:

- canonical product spec schema
- typed Python domain model
- pricing and stress-test helpers
- artifact manifest validation
- Socotra adapter skeleton
- example parametric flood product
- evaluation rubric and smoke tests

See [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) for the system map.
