from __future__ import annotations

from pathlib import Path

from insurance_product_factory.adapters.socotra import to_socotra_config
from insurance_product_factory.artifacts import artifact_manifest
from insurance_product_factory.io import load_product_spec
from insurance_product_factory.pricing import price_anchor_policy, stress_test
from insurance_product_factory.validation import validate_product_spec

ROOT = Path(__file__).resolve().parents[1]
EXAMPLE = ROOT / "examples" / "parametric-flood" / "product-spec.json"


def test_example_spec_validates() -> None:
    spec = load_product_spec(EXAMPLE)

    assert validate_product_spec(spec) == []


def test_anchor_policy_pricing_reconciles() -> None:
    spec = load_product_spec(EXAMPLE)
    result = price_anchor_policy(spec)

    assert result.expected_loss == 6000
    assert result.gross_premium == 14000
    assert round(result.rate_on_line, 3) == 0.187
    assert round(result.expected_loss_ratio, 3) == 0.429


def test_stress_test_exposes_break_point() -> None:
    spec = load_product_spec(EXAMPLE)
    result = price_anchor_policy(spec)
    stress = stress_test(spec, result)

    assert round(float(stress["frequency_2x_loss_ratio"]), 3) == 0.857
    assert round(float(stress["severity_plus_30_loss_ratio"]), 3) == 0.557
    assert round(float(stress["break_frequency_at_80_lr"]), 3) == 0.149


def test_artifact_manifest_contains_consistency_contract() -> None:
    spec = load_product_spec(EXAMPLE)
    result = price_anchor_policy(spec)
    manifest = artifact_manifest(spec, result)

    assert manifest["anchor_policy_id"] == "riverfront-restaurant-chicago"
    assert manifest["consistency_checks"]["anchor_gross_premium"] == 14000
    assert manifest["consistency_checks"]["rating_variables"] == [
        "flood_zone",
        "gauge_distance",
        "prior_event_free_years",
        "coverage_limit",
    ]


def test_socotra_adapter_preserves_core_semantics() -> None:
    spec = load_product_spec(EXAMPLE)
    config = to_socotra_config(spec)

    assert config["productCode"] == "riverfront-flood-cash"
    assert config["coverages"][0]["limit"] == 75000
    assert config["coverages"][0]["trigger"] == spec.raw["risk"]["trigger"]["definition"]
    assert [item["name"] for item in config["ratingInputs"]] == spec.rating_variable_names
