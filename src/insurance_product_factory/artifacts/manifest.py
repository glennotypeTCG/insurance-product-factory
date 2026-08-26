from __future__ import annotations

from insurance_product_factory.models import ProductSpec
from insurance_product_factory.pricing.engine import PricingResult

REQUIRED_ARTIFACTS = [
    "policyholder_explainer",
    "internal_pricing_memo",
    "broker_enablement_sheet",
    "quick_quote_framework",
    "reinsurance_submission_brief",
]


def artifact_manifest(spec: ProductSpec, pricing: PricingResult) -> dict[str, object]:
    return {
        "product_id": spec.product_id,
        "product_name": spec.product_name,
        "anchor_policy_id": spec.anchor["id"],
        "required_artifacts": REQUIRED_ARTIFACTS,
        "consistency_checks": {
            "trigger": spec.raw["risk"]["trigger"]["definition"],
            "payout_logic": spec.raw["risk"]["payout"]["structure"],
            "rating_variables": spec.rating_variable_names,
            "anchor_gross_premium": pricing.gross_premium,
            "anchor_expected_loss": pricing.expected_loss,
        },
    }
