import math
import pytest
from pybisect.real import bisect_right_desc
from pybisect.exceptions import ConvergenceError


def test_basic():
    # f(x) = -(x**2) is descending; find where f(x) = -2, i.e., x = sqrt(2)
    tol = 1e-8
    mid, left, right = bisect_right_desc(
        f=lambda x: -(x**2), a=0.0, b=5.0, target=-2.0, tol=tol
    )
    assert abs(mid.x - math.sqrt(2.0)) <= tol / 2


def test_bracket_invariant():
    tol = 1e-8
    mid, left, right = bisect_right_desc(
        f=lambda x: -(x**2), a=0.0, b=5.0, target=-2.0, tol=tol
    )
    assert left.fx >= -2.0 > right.fx


def test_fa_equals_target():
    # f(a)==target is valid under f(a) >= target > f(b)
    # use f(x)=-x (linear) so f(2)==-2 is exact
    tol = 1e-8
    mid, left, right = bisect_right_desc(
        f=lambda x: -x, a=2.0, b=5.0, target=-2.0, tol=tol
    )
    assert left.fx >= -2.0 > right.fx


def test_invariant_fa_lt_target():
    with pytest.raises(ValueError):
        bisect_right_desc(
            f=lambda x: -(x**2), a=2.0, b=5.0, target=-2.0, tol=1e-6
        )  # f(2)=-4 < -2


def test_invariant_fb_ge_target():
    with pytest.raises(ValueError):
        bisect_right_desc(
            f=lambda x: -(x**2), a=0.0, b=1.0, target=-2.0, tol=1e-6
        )  # f(1)=-1 >= -2


def test_invariant_b_le_a():
    with pytest.raises(ValueError):
        bisect_right_desc(f=lambda x: -(x**2), a=5.0, b=0.0, target=-2.0, tol=1e-6)


def test_invalid_tol():
    with pytest.raises(ValueError):
        bisect_right_desc(f=lambda x: -(x**2), a=0.0, b=5.0, target=-2.0, tol=0)


def test_convergence_error():
    with pytest.raises(ConvergenceError):
        bisect_right_desc(
            f=lambda x: -(x**2), a=0.0, b=100.0, target=-4.0, tol=1e-8, max_iter=1
        )
