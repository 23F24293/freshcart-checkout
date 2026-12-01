# FreshCart Oman — Online Grocery Checkout & Billing

## Project Overview

FreshCart Oman is an online grocery ordering platform for households in Oman.
This repository implements the core checkout and billing module aligned with
Oman's 5% VAT rules and OMR three-decimal (baisa) rounding.

## Business Requirements

### BR-01 — Checkout Total, Discounts, VAT, and Stock Validation

The checkout shall:

- Calculate the order total in Omani rials to three decimal places (nearest baisa).
- Apply loyalty discounts:
  - `GOLD` = 10%
  - `SILVER` = 5%
  - All other customers (`STANDARD`) = 0%
- Apply 5% VAT on the discounted subtotal.
- Apply a delivery charge of `OMR 1.500`, waived when the discounted amount is `OMR 20.000` or more.
- Reject orders with an empty cart (`EMPTY_CART`) or quantity exceeding available stock (`OUT_OF_STOCK`).

### BR-02 — Peak-Hour Checkout Performance

At least 95% of checkout requests shall complete in 3 seconds or less under
500 concurrent users, with an error rate below 1%.

## Running the Tests

Run all seven basis-path tests locally using Python `unittest`:

```bash
python -m unittest -v
```

| Path | Scenario |
|------|----------|
| P1 | Empty cart |
| P2 | Out of stock |
| P3 | Gold, free delivery |
| P4 | Silver, free delivery |
| P5 | Standard, free delivery |
| P6 | Standard, delivery charged |
| P7 | Gold, two items (loop repeats) |

## Initial Version

Version: v1.0 (baseline reviewed against BR-01).
