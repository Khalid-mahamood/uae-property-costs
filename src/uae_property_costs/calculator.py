"""Core calculations.

All monetary values are in AED unless stated otherwise. Percentages are
expressed as fractions (``0.05`` means 5%) in function arguments and as
plain numbers in human-facing helpers where documented.

These are general-information calculations, not financial, tax, or legal
advice. Fees and eligibility rules change; verify before transacting.
"""

from __future__ import annotations

import math
from dataclasses import dataclass


def _require_positive(name: str, value: float) -> None:
    if value <= 0:
        raise ValueError(f"{name} must be greater than zero")


def _require_fraction(name: str, value: float) -> None:
    if not 0 <= value <= 1:
        raise ValueError(f"{name} must be a fraction between 0 and 1")


def convert(amount_aed: float, rate: float) -> float:
    """Convert AED at target currency units per dirham, rounded to two decimals."""
    if not math.isfinite(rate) or rate <= 0:
        raise ValueError("rate must be finite and greater than zero")
    return round(amount_aed * rate, 2)


def dld_fee(price_aed: float, rate: float = 0.04) -> float:
    """Dubai Land Department registration fee (default 4% of price)."""
    _require_positive("price_aed", price_aed)
    _require_fraction("rate", rate)
    return round(price_aed * rate, 2)


@dataclass(frozen=True)
class CashToSecure:
    """Upfront cash needed to book a property."""

    price_aed: float
    down_payment_aed: float
    dld_fee_aed: float
    other_fees_aed: float
    total_aed: float


def cash_to_secure(
    price_aed: float,
    down_payment_rate: float = 0.05,
    dld_rate: float = 0.04,
    other_fees_aed: float = 0.0,
) -> CashToSecure:
    """Real upfront cash: down payment + DLD fee + other known fees.

    Example: a AED 2,650,000 townhouse at 5% down needs AED 132,500
    down payment plus AED 106,000 DLD fee = AED 238,500 to secure.
    """
    _require_positive("price_aed", price_aed)
    _require_fraction("down_payment_rate", down_payment_rate)
    if other_fees_aed < 0:
        raise ValueError("other_fees_aed cannot be negative")
    down = round(price_aed * down_payment_rate, 2)
    fee = dld_fee(price_aed, dld_rate)
    return CashToSecure(
        price_aed=price_aed,
        down_payment_aed=down,
        dld_fee_aed=fee,
        other_fees_aed=other_fees_aed,
        total_aed=round(down + fee + other_fees_aed, 2),
    )


@dataclass(frozen=True)
class PaymentInstalment:
    label: str
    percent: float
    amount_aed: float


def payment_schedule(
    price_aed: float, plan: list[tuple[str, float]]
) -> list[PaymentInstalment]:
    """Build a construction-linked payment schedule.

    ``plan`` is a list of ``(label, percent)`` pairs whose percents must
    sum to 100, e.g. ``[("Booking", 5), ("Construction", 55),
    ("Handover", 40)]`` for a 60/40 plan with 5% booking.
    """
    _require_positive("price_aed", price_aed)
    if not plan:
        raise ValueError("plan cannot be empty")
    total_percent = sum(p for _, p in plan)
    if abs(total_percent - 100) > 0.01:
        raise ValueError(f"plan percents must sum to 100, got {total_percent}")
    return [
        PaymentInstalment(label, percent, round(price_aed * percent / 100, 2))
        for label, percent in plan
    ]


def golden_visa_eligible(
    property_value_aed: float, threshold_aed: float = 2_000_000
) -> bool:
    """Whether a property value meets the commonly cited AED 2M threshold.

    Meeting the threshold indicates potential eligibility only. Approval
    is never guaranteed and conditions apply.
    """
    _require_positive("property_value_aed", property_value_aed)
    return property_value_aed >= threshold_aed


def gross_rental_yield(price_aed: float, annual_rent_aed: float) -> float:
    """Gross rental yield as a percentage (before costs and vacancy)."""
    _require_positive("price_aed", price_aed)
    if annual_rent_aed < 0:
        raise ValueError("annual_rent_aed cannot be negative")
    return round(annual_rent_aed / price_aed * 100, 2)


def mortgage_payment(
    principal_aed: float, annual_rate_percent: float, years: int
) -> float:
    """Fixed monthly mortgage payment (principal and interest)."""
    _require_positive("principal_aed", principal_aed)
    if annual_rate_percent < 0:
        raise ValueError("annual_rate_percent cannot be negative")
    if years <= 0:
        raise ValueError("years must be greater than zero")
    months = years * 12
    monthly_rate = annual_rate_percent / 100 / 12
    if monthly_rate == 0:
        return round(principal_aed / months, 2)
    factor = (1 + monthly_rate) ** months
    return round(principal_aed * monthly_rate * factor / (factor - 1), 2)
