from __future__ import annotations

import argparse
import json
import sys

from insurance_product_factory.adapters.socotra import to_socotra_config
from insurance_product_factory.artifacts import artifact_manifest
from insurance_product_factory.io import load_product_spec
from insurance_product_factory.pricing import price_anchor_policy, stress_test
from insurance_product_factory.validation import validate_product_spec


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate and package an insurance product spec.")
    parser.add_argument("product_spec", help="Path to canonical product spec JSON")
    args = parser.parse_args(argv)

    spec = load_product_spec(args.product_spec)
    errors = validate_product_spec(spec)
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1

    pricing = price_anchor_policy(spec)
    payload = {
        "product_id": spec.product_id,
        "pricing": pricing.__dict__,
        "stress_test": stress_test(spec, pricing),
        "artifact_manifest": artifact_manifest(spec, pricing),
        "socotra_config": to_socotra_config(spec),
    }
    print(json.dumps(payload, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
