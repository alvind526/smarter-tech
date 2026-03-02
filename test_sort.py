import pytest
from sort import sort


def test_standard_package():
    assert sort(10, 10, 10, 5) == "STANDARD"


def test_bulky_by_volume():
    # 100 * 100 * 100 = 1,000,000
    assert sort(100, 100, 100, 10) == "SPECIAL"


def test_bulky_by_dimension():
    assert sort(150, 10, 10, 5) == "SPECIAL"


def test_heavy_only():
    assert sort(10, 10, 10, 20) == "SPECIAL"


def test_rejected_package():
    assert sort(200, 10, 10, 25) == "REJECTED"


def test_negative_input():
    with pytest.raises(ValueError):
        sort(-1, 10, 10, 5)