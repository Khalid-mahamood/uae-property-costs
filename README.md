# uae-property-costs

**The real cash needed to buy property in Dubai/UAE — not just the advertised down payment.**

Most property ads say "5% down". They rarely mention the 4% Dubai Land
Department (DLD) fee on top. This small, dependency-free Python library
calculates the full upfront cash, construction-linked payment schedules,
rental yield, mortgage payments, and whether a property meets the
commonly cited AED 2M Golden Visa value threshold.

## Example

A 3BR townhouse advertised at AED 2,650,000 with "5% down":

```python
from uae_property_costs import cash_to_secure, payment_schedule

result = cash_to_secure(2_650_000)
print(result.down_payment_aed)  # 132500.0
print(result.dld_fee_aed)       # 106000.0
print(result.total_aed)         # 238500.0  <- real cash to secure it

for item in payment_schedule(
    2_650_000, [("Booking", 5), ("Construction", 55), ("Handover", 40)]
):
    print(item.label, item.percent, item.amount_aed)
```

## Command line

```bash
pip install uae-property-costs
uae-property-costs 2650000
```

```text
Price:              AED 2,650,000
Down payment:       AED 132,500
DLD fee:            AED 106,000
Cash to secure:     AED 238,500
Golden Visa value threshold met: yes (eligibility only, not a guarantee)

Payment schedule:
  Booking            5.0%  AED 132,500
  Construction      55.0%  AED 1,457,500
  Handover          40.0%  AED 1,060,000
```

To show approximate equivalents alongside the AED amounts, supply both
options. The rate is the number of units of your currency per AED.
This example uses an illustrative rate of 0.25 USD per AED. The calculator
does not fetch exchange rates.

```bash
uae-property-costs 2650000 --currency USD --rate 0.25
```

```text
Price:              AED 2,650,000 (~USD 662,500.00)
Down payment:       AED 132,500 (~USD 33,125.00)
DLD fee:            AED 106,000 (~USD 26,500.00)
Cash to secure:     AED 238,500 (~USD 59,625.00)
```

## Install from source

```bash
git clone https://github.com/Khalid-mahamood/uae-property-costs
cd uae-property-costs
pip install -e .
python -m unittest discover -s tests -v
```

## API

| Function | What it does |
|---|---|
| `cash_to_secure(price, down=5%, dld=4%, other_fees)` | Down payment + DLD + fees = real upfront cash |
| `convert(amount_aed, rate)` | Multiply AED by a positive, finite rate and round to two decimals |
| `dld_fee(price, rate=4%)` | Dubai Land Department registration fee |
| `payment_schedule(price, [(label, percent), ...])` | Construction-linked instalments |
| `golden_visa_eligible(value)` | Meets AED 2M threshold? (eligibility only) |
| `gross_rental_yield(price, annual_rent)` | Gross yield % before costs |
| `mortgage_payment(principal, rate %, years)` | Fixed monthly payment |

## Why this exists

Built by a Dubai real-estate marketer who kept seeing overseas buyers
surprised by fees nobody mentioned. Transparent numbers first.

## Contributing

Issues and pull requests welcome — especially fee/regulatory updates for
other Emirates, currency helpers, and translations. See
[CONTRIBUTING.md](CONTRIBUTING.md).

## Disclaimer

General information only, not financial, tax, or legal advice. Fees,
thresholds, and eligibility rules change; verify with the relevant
authority and your own advisers before transacting.

## License

MIT — see [LICENSE](LICENSE).
