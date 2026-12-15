import unittest
from contextlib import redirect_stderr, redirect_stdout
from io import StringIO

from uae_property_costs import convert
from uae_property_costs.cli import main


class TestConversion(unittest.TestCase):
    def test_target_units_per_dirham(self):
        self.assertEqual(convert(100, 22.5), 2250)
        self.assertEqual(convert(12.34, 0.27), 3.33)
        self.assertEqual(convert(0, 0.25), 0)

    def test_invalid_rates(self):
        for rate in (0, -1, float("nan"), float("inf"), float("-inf")):
            with self.subTest(rate=rate), self.assertRaises(ValueError):
                convert(100, rate)

    def test_cli_includes_upfront_costs_and_instalments(self):
        with redirect_stdout(StringIO()) as output:
            main(["1000", "--currency", "usd", "--rate", "0.25"])
        text = output.getvalue()
        self.assertIn("AED 1,000 (~USD 250.00)", text)
        self.assertIn("AED 90 (~USD 22.50)", text)
        self.assertIn("AED 550 (~USD 137.50)", text)

    def test_cli_defaults_to_aed_only(self):
        with redirect_stdout(StringIO()) as output:
            main(["1000"])
        self.assertEqual(output.getvalue().splitlines()[0], "Price:              AED 1,000")
        self.assertNotIn("~", output.getvalue())

    def test_cli_rejects_incomplete_or_invalid_options(self):
        for options in (
            ["--rate", "0.25"],
            ["--currency", "USD"],
            ["--currency", "US1", "--rate", "0.25"],
            ["--currency", "USD", "--rate", "nan"],
            ["--currency", "USD", "--rate", "0"],
        ):
            with self.subTest(options=options), redirect_stderr(StringIO()) as errors:
                with self.assertRaises(SystemExit) as caught:
                    main(["1000", *options])
                self.assertEqual(caught.exception.code, 2)
                self.assertIn("error:", errors.getvalue())
