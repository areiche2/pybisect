import math
import pytest
from pybisect.real import bisect_left


def test_bisect_left_basic():
    f = lambda x: x**2
    a, b = 0.0, 5.0
    target = 2.0
    tol = 1e-8
    m, left, right = bisect_left(f=f, a=a, b=b, target=target, tol=tol)
    assert abs(m.x - math.sqrt(2.0)) <= tol / 2
    assert left.x < m.x < right.x
    assert left.fx == pytest.approx(f(left.x))
    assert right.fx == pytest.approx(f(right.x))
    assert m.fx == pytest.approx(f(m.x))
    assert left.fx < target and target <= right.fx


def test_bisect_left_plateau():
    def step(x):
        if x < 2.0:
            return 0.0
        if x < 4.0:
            return 1.0
        return 2.0

    tol = 1e-8
    m, left, right = bisect_left(f=step, a=0.0, b=5.0, target=1.0, tol=tol)
    assert left.fx == 0.0
    assert right.fx == 1.0
    assert right.x == pytest.approx(2.0, abs=tol)


def test_bisect_left_bracket_sqrt2():
    tol = 1e-8
    m, left, right = bisect_left(f=lambda x: x**2, a=0.0, b=5.0, target=2.0, tol=tol)
    assert left.fx < 2.0 <= right.fx


def test_bisect_left_invariant_target_above_fb():
    with pytest.raises(ValueError):
        bisect_left(f=lambda x: x, a=0.0, b=1.0, target=2.0, tol=1e-6)


def test_bisect_left_invariant_fa_equals_target():
    with pytest.raises(ValueError):
        bisect_left(f=lambda x: x, a=1.0, b=2.0, target=1.0, tol=1e-6)


def test_bisect_left_invariant_fa_above_target():
    with pytest.raises(ValueError):
        bisect_left(f=lambda x: x, a=2.0, b=3.0, target=1.0, tol=1e-6)
