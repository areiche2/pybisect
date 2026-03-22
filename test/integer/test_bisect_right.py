import pytest
from pybisect.integral import bisect_right


def test_basic():
    # f=2*i is ascending; invariant f(0)=0 <= 6 < f(10)=20
    # converges to left.x=3 (f=6<=6), right.x=4 (f=8>6)
    left, right = bisect_right(lambda i: 2 * i, a=0, b=10, target=6)
    assert left.x == 3 and left.fx == 6
    assert right.x == 4 and right.fx == 8
    assert left.fx <= 6 < right.fx


def test_fa_equals_target():
    # f(a)==target is valid under f(a) <= target < f(b)
    left, right = bisect_right(lambda i: 2 * i, a=3, b=10, target=6)
    assert left.fx <= 6 < right.fx


def test_skip_loop():
    # b - a == 1: loop is skipped, endpoints returned directly
    left, right = bisect_right(lambda i: 2 * i, a=3, b=4, target=6)
    assert left.x == 3 and right.x == 4
    assert left.fx <= 6 < right.fx


def test_invariant_b_le_a():
    with pytest.raises(ValueError):
        bisect_right(lambda i: i, a=5, b=5, target=3)


def test_invariant_fa_gt_target():
    # f(a) must be <= target
    with pytest.raises(ValueError):
        bisect_right(lambda i: 2 * i, a=4, b=10, target=6)  # f(4)=8 > 6


def test_invariant_fb_le_target():
    # f(b) must be strictly greater than target
    with pytest.raises(ValueError):
        bisect_right(lambda i: 2 * i, a=0, b=3, target=6)  # f(3)=6, not > 6
