from __future__ import annotations

from pathlib import Path

from jsonschema import Draft202012Validator

from insurance_product_factory.io import load_json
from insurance_product_factory.models import ProductSpec

SCHEMA_PATH = Path(__file__).resolve().parents[3] / "schemas" / "product-spec.schema.json"


def validate_product_spec(spec: ProductSpec) -> list[str]:
    schema = load_json(SCHEMA_PATH)
    validator = Draft202012Validator(schema)
    errors = [error.message for error in sorted(validator.iter_errors(spec.raw), key=str)]
    errors.extend(_factory_discipline_errors(spec))
    return errors


def _factory_discipline_errors(spec: ProductSpec) -> list[str]:
    errors: list[str] = []
    variables = spec.raw["rating"]["variables"]
    if not 3 <= len(variables) <= 6:
        errors.append("rating.variables must contain 3-6 broker-explainable variables")

    anchor_inputs = set(spec.anchor["rating_inputs"].keys())
    variable_names = set(spec.rating_variable_names)
    if anchor_inputs != variable_names:
        errors.append("anchor_policy.rating_inputs must match rating.variables exactly")

    artifact_anchor = spec.raw["artifacts"]["anchor_policy_id"]
    if artifact_anchor != spec.anchor["id"]:
        errors.append("artifacts.anchor_policy_id must match anchor_policy.id")

    return errors
