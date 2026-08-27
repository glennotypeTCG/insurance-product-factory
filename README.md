# Insurance Product Factory

Anyone who can describe what they want to protect and what could go wrong should be able to turn that need into a structured, carrier-ready protection concept.

Insurance Product Factory (IPF) is a risk specification and design system. It is not an insurer and not a broker. The repository converts a plain-English protection need into a coherent product package while preserving a strict boundary between consumer-facing intake and downstream insurance/product-development machinery.

The canonical product spec remains the internal source of truth. Consumer-facing experiences must translate that internal vocabulary into plain English and must not imply that protection, a quote, or a purchasable offer exists before a licensed/risk-taking counterparty provides binding written confirmation.

## What This Repo Contains

| Area | Purpose |
|---|---|
| `schemas/` | JSON Schemas for the canonical insurance product spec and intake audit events |
| `src/insurance_product_factory/` | Validation, pricing, artifact planning, and adapter modules |
| `src/insurance_product_factory/skills/` | Orchestration skill for running the factory |
| `examples/` | End-to-end parametric flood example and integration references |
| `docs/INTAKE_FLOW_V2_1.md` | Binding front-end intake and language contract |
| `docs/` | Architecture, product spec, artifact, adapter, and evaluation docs |
| `tests/` | Contract tests for the factory spine |

## Front-End Contract

The current intake contract is [docs/INTAKE_FLOW_V2_1.md](docs/INTAKE_FLOW_V2_1.md). It governs the user-facing flow at `insproductfactory.lovable.app` and establishes these non-negotiables:

- ask **"What do you want to protect?"** and **"What could go wrong?"** rather than asking users to "describe the risk"
- keep insurance-industry vocabulary internal; translate all consumer-facing copy into plain English
- make the exploratory/non-binding nature of the service explicit at the moment misunderstanding could arise
- show ranges, never point estimates, for novel situations
- gate intake and presentation requests with unchecked acknowledgments that block progress
- log acknowledgments, estimates shown, placement authorization, opt-outs, and returned-term decisions
- collect no payment information pre-binding
- do not alter downstream placement, negotiation, or binding flows when implementing intake changes

## Quick Start

```bash
python -m pip install -e ".[dev]"
pytest
python -m insurance_product_factory examples/parametric-flood/product-spec.json
```

The CLI validates a product spec, calculates the anchor economics, checks artifact consistency, and emits a Socotra draft configuration.

## Factory Discipline

Internally, every product must pass the same gates:

1. Risk definition is explicit.
2. Exposure unit is stable across every artifact.
3. Rating variables are limited to 3-6 broker-explainable factors.
4. Anchor-policy numbers reconcile everywhere.
5. Expected loss, loads, premium, and rate-on-line are transparent internally.
6. Consumer copy translates those concepts without surfacing prohibited industry vocabulary.
7. Socotra configuration traces back to the canonical spec.

The internal vocabulary may remain technical. The consumer interface may not.

## Current Status

The repository includes:

- canonical product spec schema
- typed Python domain model
- pricing and stress-test helpers
- artifact manifest validation
- Socotra adapter skeleton
- example parametric flood product
- intake-flow v2.1 interface contract
- intake audit-event schema
- evaluation rubric and smoke tests

See [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) for the system map and [docs/INTAKE_FLOW_V2_1.md](docs/INTAKE_FLOW_V2_1.md) for the front-end source of truth.
