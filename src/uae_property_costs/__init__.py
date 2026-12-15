"""Transparent UAE property purchase-cost calculations.

A small, dependency-free library for buyers, agents, and developers who
need the *real* cash required to secure a property in Dubai/UAE — not
just the advertised down payment.
"""

from .calculator import (
    CashToSecure,
    PaymentInstalment,
    cash_to_secure,
    convert,
    dld_fee,
    golden_visa_eligible,
    gross_rental_yield,
    mortgage_payment,
    payment_schedule,
)

__all__ = [
    "CashToSecure",
    "PaymentInstalment",
    "cash_to_secure",
    "convert",
    "dld_fee",
    "golden_visa_eligible",
    "gross_rental_yield",
    "mortgage_payment",
    "payment_schedule",
]

__version__ = "0.1.0"
