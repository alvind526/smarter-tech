# Smarter Technology - Core Engineering Technical Screen

## Overview

This project implements:

    sort(width, height, length, mass)

The function classifies a package into one of three dispatch stacks:
STANDARD, SPECIAL, or REJECTED.

Dimensions are provided in centimeters and mass in kilograms.

---

## Rules

A package is considered:

Bulky if:
- volume >= 1_000_000 cm^3
- OR any dimension >= 150 cm

Heavy if:
- mass >= 20 kg

Dispatch logic:
- REJECTED -> bulky AND heavy
- SPECIAL -> bulky OR heavy
- STANDARD -> neither bulky nor heavy

---

## Implementation Notes

- Volume is computed as width * height * length.
- Boolean flags (`is_bulky`, `is_heavy`) are used for clarity.
- The REJECTED case is evaluated first to avoid logical overlap.
- Negative inputs raise a ValueError.
- Time complexity: O(1).

The implementation intentionally keeps the logic explicit and avoids unnecessary abstractions.

---

## Project Structure

smarter-tech/
- sort.py
- test_sort.py
- requirements.txt
- README.md

---

## Running the Tests

Create and activate a virtual environment.

Windows:
    python -m venv .venv
    .venv\Scripts\activate

macOS / Linux:
    python3 -m venv .venv
    source .venv/bin/activate

Install dependencies:
    pip install -r requirements.txt

Run tests:
    pytest

All tests should pass.

---

## Test Coverage

The test suite includes:

- Standard classification
- Bulky by volume
- Bulky by dimension
- Heavy classification
- Rejected classification
- Boundary cases
- Negative input validation