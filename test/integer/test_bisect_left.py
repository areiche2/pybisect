import pytest
from pybisect.integral import bisect_left


def test_basic():
    # f=2*i is ascending; invariant f(0)=0 < 7 <= f(10)=20
    # converges to left.x=3 (f=6<7), right.x=4 (f=8>=7)
    left, right = bisect_left(lambda i: 2 * i, a=0, b=10, target=7)
    assert left.x == 3 and left.fx == 6
    assert right.x == 4 and right.fx == 8
    assert left.fx < 7 <= right.fx


def test_fb_equals_target():
    # f(b)==target is valid under f(a) < target <= f(b)
    left, right = bisect_left(lambda i: 2 * i, a=0, b=4, target=8)
    assert right.fx == 8
    assert left.fx < 8 <= right.fx


def test_skip_loop():
    # b - a == 1: loop is skipped, endpoints returned directly
    left, right = bisect_left(lambda i: 2 * i, a=3, b=4, target=7)
    assert left.x == 3 and right.x == 4
    assert left.fx < 7 <= right.fx


def test_invariant_b_le_a():
    with pytest.raises(ValueError):
        bisect_left(lambda i: i, a=5, b=5, target=3)


def test_invariant_fa_ge_target():
    # f(a) must be strictly less than target
    with pytest.raises(ValueError):
        bisect_left(lambda i: 2 * i, a=4, b=10, target=8)  # f(4)=8, not < 8


def test_invariant_fb_lt_target():
    # f(b) must be >= target
    with pytest.raises(ValueError):
        bisect_left(lambda i: 2 * i, a=0, b=3, target=7)  # f(3)=6 < 7
