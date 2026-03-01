import pytest
from pybisect.real import bisect_right


def test_bisect_right_basic():
    f = lambda x: x
    a, b = 0.0, 2.0
    target = 1.0
    tol = 1e-8
    m, left, right = bisect_right(f=f, a=a, b=b, target=target, tol=tol)
    assert abs(m.x - 1.0) <= tol / 2
    assert left.x < m.x < right.x
    assert left.fx == pytest.approx(f(left.x))
    assert right.fx == pytest.approx(f(right.x))
    assert m.fx == pytest.approx(f(m.x))
    assert left.fx <= target and target < right.fx


def test_bisect_right_plateau():
    def step(x):
        if x < 2.0:
            return 0.0
        if x < 4.0:
            return 1.0
        return 2.0

    tol = 1e-8
    m, left, right = bisect_right(f=step, a=0.0, b=5.0, target=1.0, tol=tol)
    assert left.fx == 1.0
    assert right.fx == 2.0
    assert right.x == pytest.approx(4.0, abs=tol)


def test_bisect_right_bracket_sqrt2():
    tol = 1e-8
    m, left, right = bisect_right(f=lambda x: x**2, a=0.0, b=5.0, target=2.0, tol=tol)
    assert left.fx <= 2.0 < right.fx


def test_bisect_right_invariant_fa_above_target():
    with pytest.raises(ValueError):
        bisect_right(f=lambda x: x, a=0.0, b=1.0, target=-1.0, tol=1e-6)


def test_bisect_right_invariant_fb_equals_target():
    with pytest.raises(ValueError):
        bisect_right(f=lambda x: x, a=0.0, b=1.0, target=1.0, tol=1e-6)


def test_bisect_right_invariant_fb_below_target():
    with pytest.raises(ValueError):
        bisect_right(f=lambda x: x, a=0.0, b=1.0, target=2.0, tol=1e-6)
