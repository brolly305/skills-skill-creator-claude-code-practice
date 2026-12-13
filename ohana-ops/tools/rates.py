"""Load and look up Ohana prices from ohana_rates.json.

The only place prices may come from. Nothing in tools/ should hard-code an amount.

File shape:
{
  "effective_date": "YYYY-MM-DD",
  "source": "where these prices came from",
  "currency": "USD",
  "rates": {
    "<rate_id>": {"label": "...", "amount": 199, "unit": "per visit"},
    "<rate_id>": {"label": "...", "min": 89, "max": 875, "unit": "per load", "open_ended": true}
  }
}
A rate has either "amount", or "min" and "max". "open_ended" marks a range like "$875+".
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

DEFAULT_PATH = Path(__file__).resolve().parent.parent / "ohana_rates.json"


class RatesError(ValueError):
    pass


def _is_money(value) -> bool:
    return (isinstance(value, (int, float)) and not isinstance(value, bool)
            and math.isfinite(value) and value >= 0)


def validate(data: dict) -> dict:
    if not isinstance(data, dict):
        raise RatesError("rates file must be a JSON object")
    for key in ("effective_date", "source", "currency", "rates"):
        if key not in data:
            raise RatesError(f"missing top-level field: {key}")
    if not isinstance(data["rates"], dict) or not data["rates"]:
        raise RatesError("'rates' must be a non-empty object")
    for rate_id, rate in data["rates"].items():
        if not isinstance(rate, dict) or not rate.get("label"):
            raise RatesError(f"{rate_id}: needs a label")
        if not rate.get("unit"):
            raise RatesError(f"{rate_id}: needs a unit")
        has_amount = "amount" in rate
        has_range = "min" in rate or "max" in rate
        if has_amount == has_range:
            raise RatesError(f"{rate_id}: give either 'amount' or 'min'+'max', not both or neither")
        if has_amount and not _is_money(rate["amount"]):
            raise RatesError(f"{rate_id}: amount must be a number >= 0")
        if has_range:
            lo, hi = rate.get("min"), rate.get("max")
            if not (_is_money(lo) and _is_money(hi)):
                raise RatesError(f"{rate_id}: min and max must both be numbers >= 0")
            if lo > hi:
                raise RatesError(f"{rate_id}: min is greater than max")
    return data


def load(path: Path | str = DEFAULT_PATH) -> dict:
    path = Path(path)
    if not path.exists():
        raise RatesError(f"{path} not found. Prices come only from this file; do not substitute numbers.")
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        raise RatesError(f"{path} is not valid JSON: {e}") from e
    return validate(data)


def get(rate_id: str, data: dict | None = None) -> dict:
    data = data if data is not None else load()
    try:
        return data["rates"][rate_id]
    except KeyError:
        raise RatesError(f"unknown rate id: {rate_id}") from None


def describe(rate: dict) -> str:
    if "amount" in rate:
        price = f"${rate['amount']:,.2f}".replace(".00", "")
    else:
        hi = f"${rate['max']:,.2f}".replace(".00", "") + ("+" if rate.get("open_ended") else "")
        price = f"${rate['min']:,.2f}".replace(".00", "") + " to " + hi
    return f"{rate['label']}: {price} {rate['unit']}"


if __name__ == "__main__":
    try:
        d = load(sys.argv[1] if len(sys.argv) > 1 else DEFAULT_PATH)
    except RatesError as e:
        sys.exit(f"ERROR: {e}")
    print(f"Effective {d['effective_date']} (source: {d['source']})")
    for rid, r in d["rates"].items():
        print(f"  {rid}: {describe(r)}")
