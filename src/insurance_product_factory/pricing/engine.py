from __future__ import annotations

from dataclasses import dataclass

from insurance_product_factory.models import ProductSpec


@dataclass(frozen=True)
class PricingResult:
    frequency: float
    severity: float
    expected_loss: float
    target_loss_ratio: float
    expense_load: float
    profit_margin: float
    gross_premium: float
    rate_on_line: float
    expected_loss_ratio: float


def price_anchor_policy(spec: ProductSpec) -> PricingResult:
    pricing = spec.pricing
    frequency = float(pricing["frequency"])
    severity = float(pricing["severity"])
    expected_loss = frequency * severity
    target_loss_ratio = float(pricing["target_loss_ratio"])
    expense_load = float(pricing["expense_load"])
    profit_margin = float(pricing["profit_margin"])

    base_premium = expected_loss / target_loss_ratio
    gross_premium = base_premium * (1 + expense_load + profit_margin)
    rounded_to = int(pricing.get("round_premium_to", 1))
    gross_premium = round(gross_premium / rounded_to) * rounded_to

    return PricingResult(
        frequency=frequency,
        severity=severity,
        expected_loss=expected_loss,
        target_loss_ratio=target_loss_ratio,
        expense_load=expense_load,
        profit_margin=profit_margin,
        gross_premium=gross_premium,
        rate_on_line=gross_premium / spec.limit,
        expected_loss_ratio=expected_loss / gross_premium,
    )


def stress_test(spec: ProductSpec, result: PricingResult) -> dict[str, float | str]:
    frequency_2x_lr = (result.expected_loss * 2) / result.gross_premium
    severity_30_lr = (result.frequency * result.severity * 1.3) / result.gross_premium
    break_frequency = (0.8 * result.gross_premium) / result.severity
    return {
        "base_loss_ratio": result.expected_loss_ratio,
        "frequency_2x_loss_ratio": frequency_2x_lr,
        "severity_plus_30_loss_ratio": severity_30_lr,
        "break_frequency_at_80_lr": break_frequency,
        "correlation": spec.raw["risk"]["correlation"],
        "adverse_selection": spec.raw["risk"]["adverse_selection"],
    }
