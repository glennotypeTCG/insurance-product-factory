from __future__ import annotations

from insurance_product_factory.models import ProductSpec


def to_socotra_config(spec: ProductSpec) -> dict[str, object]:
    """Draft a Socotra-flavored config from the canonical spec.

    This is a reference target, not a complete Socotra tenant export. It keeps product,
    exposure, rating, and trigger semantics traceable for downstream implementation.
    """

    return {
        "productName": spec.product_name,
        "productCode": spec.product_id,
        "policyTerm": spec.raw["product"]["policy_term"],
        "exposureName": spec.raw["exposure"]["unit"],
        "ratingInputs": [
            {
                "name": variable["name"],
                "label": variable["label"],
                "type": variable["type"],
                "required": True,
            }
            for variable in spec.raw["rating"]["variables"]
        ],
        "coverages": [
            {
                "name": spec.raw["risk"]["payout"]["name"],
                "limit": spec.anchor["coverage"]["limit"],
                "trigger": spec.raw["risk"]["trigger"]["definition"],
                "payoutStructure": spec.raw["risk"]["payout"]["structure"],
            }
        ],
        "rating": {
            "baseRate": spec.raw["rating"]["base_rate"],
            "formula": spec.raw["rating"]["formula"],
            "minimumPremium": spec.raw["rating"]["minimum_premium"],
        },
        "underwritingRules": spec.raw["underwriting"]["guardrails"],
    }
