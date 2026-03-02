# Smarter Technology -- Core Engineering Technical Screen

## Overview

This project implements the `sort(width, height, length, mass)` function
to classify packages into the correct dispatch stack within an automated
robotic system.

The implementation strictly follows the rules provided in the technical
screen instructions and focuses on clarity, correctness, and
maintainability.

------------------------------------------------------------------------

## Classification Rules

A package is considered:

### Bulky

-   Volume (width × height × length) ≥ 1,000,000 cm³\
-   OR any single dimension ≥ 150 cm

### Heavy

-   Mass ≥ 20 kg

### Dispatch Logic

-   **REJECTED** -> Both bulky and heavy\
-   **SPECIAL** -> Either bulky or heavy\
-   **STANDARD** -> Neither bulky nor heavy

------------------------------------------------------------------------

## Approach

The solution:

-   Computes volume directly from input dimensions\
-   Uses explicit boolean flags (`is_bulky`, `is_heavy`) for clarity\
-   Prioritizes the `REJECTED` condition to avoid logical overlap\
-   Includes input validation for negative values\
-   Maintains constant time complexity: **O(1)**

The implementation intentionally avoids unnecessary abstractions to keep
the logic straightforward and maintainable.

------------------------------------------------------------------------

## Project Structure

    smarter-tech-assessment/
    |--- sort.py
    |--- test_sort.py
    |--- requirements.txt
    |--- README.md

------------------------------------------------------------------------

## Setup & Execution

### 1. Create and activate a virtual environment

**Windows**

    python -m venv .venv
    .venv\Scripts\activate

**macOS / Linux**

    python3 -m venv .venv
    source .venv/bin/activate

### 2. Install dependencies

    pip install -r requirements.txt

### 3. Run tests

    pytest

All tests should pass successfully.

------------------------------------------------------------------------

## Test Coverage

The test suite validates:

-   Standard package classification\
-   Bulky classification by volume\
-   Bulky classification by dimension\
-   Heavy classification\
-   Rejected classification (bulky + heavy)\
-   Boundary conditions (exact threshold values)\
-   Negative input handling

------------------------------------------------------------------------

## Design Considerations

-   Clear logical structure over clever abstractions\
-   Explicit condition handling for maintainability\
-   Edge-case awareness\
-   Deterministic behavior with no side effects

This implementation reflects production-level expectations for core
system logic: simple, reliable, and easy to reason about.
