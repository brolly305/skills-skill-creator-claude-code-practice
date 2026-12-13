import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
import rates  # noqa: E402

# Test-only numbers. Not Ohana's prices.
FIXTURE = {
    "effective_date": "2000-01-01",
    "source": "test fixture",
    "currency": "USD",
    "rates": {
        "flat": {"label": "Flat thing", "amount": 10, "unit": "each"},
        "range": {"label": "Range thing", "min": 5, "max": 50, "unit": "per load", "open_ended": True},
    },
}


def write(data) -> Path:
    f = tempfile.NamedTemporaryFile("w", suffix=".json", delete=False)
    json.dump(data, f)
    f.close()
    return Path(f.name)


def with_rate(**rate):
    d = json.loads(json.dumps(FIXTURE))
    d["rates"]["x"] = {"label": "X", "unit": "each", **rate}
    return d


class LoadTests(unittest.TestCase):
    def test_valid_file_loads(self):
        self.assertEqual(rates.load(write(FIXTURE))["rates"]["flat"]["amount"], 10)

    def test_missing_file_refuses(self):
        with self.assertRaisesRegex(rates.RatesError, "not found"):
            rates.load("/nonexistent/ohana_rates.json")

    def test_bad_json_refuses(self):
        p = write({})
        p.write_text("{not json")
        with self.assertRaisesRegex(rates.RatesError, "not valid JSON"):
            rates.load(p)

    def test_missing_top_level_field(self):
        d = dict(FIXTURE); d.pop("source")
        with self.assertRaisesRegex(rates.RatesError, "source"):
            rates.validate(d)

    def test_empty_rates(self):
        with self.assertRaises(rates.RatesError):
            rates.validate({**FIXTURE, "rates": {}})


class PriceValidationTests(unittest.TestCase):
    def test_negative_amount(self):
        with self.assertRaises(rates.RatesError):
            rates.validate(with_rate(amount=-1))

    def test_amount_as_string(self):
        with self.assertRaises(rates.RatesError):
            rates.validate(with_rate(amount="199"))

    def test_amount_as_bool(self):
        with self.assertRaises(rates.RatesError):
            rates.validate(with_rate(amount=True))

    def test_nan_amount(self):
        with self.assertRaises(rates.RatesError):
            rates.validate(with_rate(amount=float("nan")))

    def test_min_above_max(self):
        with self.assertRaisesRegex(rates.RatesError, "greater"):
            rates.validate(with_rate(min=10, max=5))

    def test_amount_and_range_together(self):
        with self.assertRaises(rates.RatesError):
            rates.validate(with_rate(amount=1, min=1, max=2))

    def test_neither_amount_nor_range(self):
        with self.assertRaises(rates.RatesError):
            rates.validate(with_rate())

    def test_missing_unit(self):
        d = with_rate(amount=1); d["rates"]["x"].pop("unit")
        with self.assertRaisesRegex(rates.RatesError, "unit"):
            rates.validate(d)


class LookupTests(unittest.TestCase):
    def test_get_known(self):
        self.assertEqual(rates.get("flat", FIXTURE)["amount"], 10)

    def test_get_unknown_refuses(self):
        with self.assertRaisesRegex(rates.RatesError, "unknown"):
            rates.get("nope", FIXTURE)

    def test_describe_flat(self):
        self.assertEqual(rates.describe(FIXTURE["rates"]["flat"]), "Flat thing: $10 each")

    def test_describe_open_range(self):
        self.assertEqual(rates.describe(FIXTURE["rates"]["range"]), "Range thing: $5 to $50+ per load")

    def test_describe_cents(self):
        self.assertEqual(rates.describe({"label": "C", "amount": 19.5, "unit": "each"}), "C: $19.50 each")


class NoHardCodedPricesTest(unittest.TestCase):
    """Rule: no script hard-codes a price."""

    def test_tools_contain_no_dollar_amounts(self):
        import re
        tools = Path(__file__).resolve().parent.parent / "tools"
        for py in tools.glob("*.py"):
            code = "\n".join(l for l in py.read_text().splitlines()
                             if not l.strip().startswith("#") and '"amount": ' not in l)
            body = re.sub(r'""".*?"""', "", code, flags=re.S)
            self.assertNotRegex(body, r"\$\d", f"{py.name} looks like it hard-codes a price")


if __name__ == "__main__":
    unittest.main()
