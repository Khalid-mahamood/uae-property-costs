"""Command-line interface: ``uae-property-costs 2650000``."""

from __future__ import annotations

import argparse

from .calculator import cash_to_secure, convert, golden_visa_eligible, payment_schedule


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="uae-property-costs",
        description="Real upfront cash and payment schedule for a UAE property.",
    )
    parser.add_argument("price", type=float, help="Property price in AED")
    parser.add_argument("--down", type=float, default=5, help="Down payment %% (default 5)")
    parser.add_argument("--dld", type=float, default=4, help="DLD fee %% (default 4)")
    parser.add_argument(
        "--plan",
        default="Booking:5,Construction:55,Handover:40",
        help="Comma-separated Label:Percent pairs summing to 100",
    )
    parser.add_argument("--rate", type=float, help="Target currency units per AED")
    parser.add_argument("--currency", help="Three-letter target currency code (e.g. USD)")
    args = parser.parse_args(argv)

    if (args.rate is None) != (args.currency is None):
        parser.error("--rate and --currency must be supplied together")
    if args.currency is not None:
        code = args.currency
        if len(code) != 3 or not code.isascii() or not code.isalpha():
            parser.error("--currency must be a three-letter code")

    def money(amount: float) -> str:
        original = f"AED {amount:,.0f}"
        if args.rate is None:
            return original
        try:
            equivalent = convert(amount, args.rate)
        except ValueError as exc:
            parser.error(str(exc))
        return f"{original} (~{args.currency.upper()} {equivalent:,.2f})"

    result = cash_to_secure(args.price, args.down / 100, args.dld / 100)
    print(f"Price:              {money(result.price_aed)}")
    print(f"Down payment:       {money(result.down_payment_aed)}")
    print(f"DLD fee:            {money(result.dld_fee_aed)}")
    print(f"Cash to secure:     {money(result.total_aed)}")
    print(
        "Golden Visa value threshold met: "
        + ("yes (eligibility only, not a guarantee)"
           if golden_visa_eligible(args.price) else "no")
    )
    plan = []
    for part in args.plan.split(","):
        label, _, percent = part.partition(":")
        plan.append((label.strip(), float(percent)))
    print("\nPayment schedule:")
    for item in payment_schedule(args.price, plan):
        print(f"  {item.label:<16} {item.percent:>5.1f}%  {money(item.amount_aed)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
