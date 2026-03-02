def sort(width: float, height: float, length: float, mass: float) -> str:
    """
    Classifies a package into STANDARD, SPECIAL, or REJECTED.

    Rules:
    - Bulky: volume >= 1,000,000 cm³ OR any dimension >= 150 cm
    - Heavy: mass >= 20 kg
    - REJECTED: both bulky and heavy
    - SPECIAL: either bulky or heavy
    - STANDARD: neither bulky nor heavy
    """

    # Basic input validation
    if any(x < 0 for x in (width, height, length, mass)):
        raise ValueError("Dimensions and mass must be non-negative.")

    volume = width * height * length

    is_bulky = (
        volume >= 1_000_000
        or width >= 150
        or height >= 150
        or length >= 150
    )

    is_heavy = mass >= 20

    if is_bulky and is_heavy:
        return "REJECTED"

    if is_bulky or is_heavy:
        return "SPECIAL"

    return "STANDARD"