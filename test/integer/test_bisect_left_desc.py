import pytest
from pybisect.integral import bisect_left_desc


def test_basic():
    # f=10-i is descending; invariant f(0)=10 > 6 >= f(10)=0
    # converges to left.x=3 (f=7>6), right.x=4 (f=6>=6)
    left, right = bisect_left_desc(lambda i: 10 - i, a=0, b=10, target=6)
    assert left.x == 3 and left.fx == 7
    assert right.x == 4 and right.fx == 6
    assert left.fx > 6 >= right.fx


def test_fb_equals_target():
    # f(b)==target is valid under f(a) > target >= f(b)
    left, right = bisect_left_desc(lambda i: 10 - i, a=0, b=4, target=6)
    assert right.x == 4 and right.fx == 6
    assert left.fx > 6 >= right.fx


def test_skip_loop():
    # b - a == 1: loop is skipped, endpoints returned directly
    left, right = bisect_left_desc(lambda i: 10 - i, a=3, b=4, target=6)
    assert left.x == 3 and right.x == 4
    assert left.fx > 6 >= right.fx


def test_invariant_b_le_a():
    with pytest.raises(ValueError):
        bisect_left_desc(lambda i: 10 - i, a=5, b=5, target=6)


def test_invariant_fa_le_target():
    # f(a) must be strictly greater than target
    with pytest.raises(ValueError):
        bisect_left_desc(lambda i: 10 - i, a=4, b=10, target=6)  # f(4)=6, not > 6


def test_invariant_fb_gt_target():
    # f(b) must be <= target
    with pytest.raises(ValueError):
        bisect_left_desc(lambda i: 10 - i, a=0, b=3, target=6)  # f(3)=7 > 6
