import math
import pytest
from pybisect import find_first_root
from pybisect import find_last_root
import pybisect._tower as tower


def amount_to_fill(query_row: int, query_glass: int) -> float:
    result = find_first_root(
        f=lambda x: tower.champagne(x, query_row, query_glass),
        a=0,
        b=1e6,
        target=1,
        tol=1e-10,
    )
    if result is None:
        raise ValueError("Could not find root")
    return result.x


@pytest.mark.parametrize("tol", [1e-5, 1e-10])
def test_sqrt_2(tol: float):
    result = find_first_root(f=lambda x: x**2, a=0, b=5, target=2, tol=tol)
    assert result is not None and abs(result.x - math.sqrt(2.0)) <= tol / 2


def test_left_jump():
    tol = 1e-5
    result = find_first_root(f=math.floor, a=-1, b=5, target=0, tol=tol)
    assert result is not None and abs(result.x - 0) <= tol / 2


def test_root_descending():
    tol = 1e-5
    result = find_first_root(f=lambda x: -(x**2), a=0, b=5, target=-2, tol=tol)
    assert result is not None and abs(result.x - math.sqrt(2.0)) <= tol / 2


def test_find_first_root_ceil():
    tol = 1e-8
    result = find_first_root(f=math.ceil, a=0.0, b=3.0, target=2, tol=tol)
    assert result is not None and abs(result.x - 1.0) <= tol / 2


def test_find_first_root_none_flat():
    result = find_first_root(f=lambda x: 1.0, a=0, b=5, target=2, tol=1e-8)
    assert result is None


def test_find_first_root_none_out_of_range():
    result = find_first_root(f=math.ceil, a=0.0, b=1.0, target=5, tol=1e-8)
    assert result is None


def test_find_last_root_ceil():
    tol = 1e-8
    result = find_last_root(f=math.ceil, a=0.0, b=3.0, target=2, tol=tol)
    assert result is not None and abs(result.x - 2.0) <= tol / 2


def test_find_last_root_floor():
    tol = 1e-8
    result = find_last_root(f=math.floor, a=0.0, b=5.0, target=2, tol=tol)
    assert result is not None and abs(result.x - 3.0) <= tol / 2


def test_find_last_root_none_flat():
    result = find_last_root(f=lambda x: 1.0, a=0, b=5, target=2, tol=1e-8)
    assert result is None


def test_champagne_tower():
    assert amount_to_fill(1, 1) == pytest.approx(1, abs=1e-5)
    assert amount_to_fill(2, 2) == pytest.approx(3, abs=1e-5)
    assert amount_to_fill(3, 1) == pytest.approx(7, abs=1e-5)
    assert amount_to_fill(3, 2) == pytest.approx(5, abs=1e-5)
    assert amount_to_fill(3, 3) == pytest.approx(7, abs=1e-5)
    assert amount_to_fill(5, 2) == pytest.approx(13 + 2 / 3, abs=1e-5)
