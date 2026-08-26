from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from insurance_product_factory.models import ProductSpec


def load_json(path: str | Path) -> dict[str, Any]:
    return json.loads(Path(path).read_text(encoding="utf-8"))


def load_product_spec(path: str | Path) -> ProductSpec:
    return ProductSpec(load_json(path))


def dump_json(data: dict[str, Any]) -> str:
    return json.dumps(data, indent=2, sort_keys=True) + "\n"
