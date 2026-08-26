from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class ProductSpec:
    """Thin typed wrapper around the canonical JSON product specification."""

    raw: dict[str, Any]

    @property
    def product_id(self) -> str:
        return self.raw["product"]["id"]

    @property
    def product_name(self) -> str:
        return self.raw["product"]["name"]

    @property
    def anchor(self) -> dict[str, Any]:
        return self.raw["anchor_policy"]

    @property
    def pricing(self) -> dict[str, Any]:
        return self.raw["pricing"]

    @property
    def limit(self) -> float:
        return float(self.anchor["coverage"]["limit"])

    @property
    def rating_variable_names(self) -> list[str]:
        return [variable["name"] for variable in self.raw["rating"]["variables"]]
