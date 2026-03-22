import pytest
from pybisect.integral import bisect_right_desc


def test_basic():
    # f=10-i is descending; invariant f(0)=10 >= 5 > f(10)=0
    # converges to left.x=5 (f=5>=5), right.x=6 (f=4<5)
    left, right = bisect_right_desc(lambda i: 10 - i, a=0, b=10, target=5)
    assert left.x == 5 and left.fx == 5
    assert right.x == 6 and right.fx == 4
    assert left.fx >= 5 > right.fx


def test_fa_equals_target():
    # f(a)==target is valid under f(a) >= target > f(b)
    left, right = bisect_right_desc(lambda i: 10 - i, a=5, b=10, target=5)
    assert left.x == 5 and left.fx == 5
    assert right.x == 6 and right.fx == 4


def test_skip_loop():
    # b - a == 1: loop is skipped, endpoints returned directly
    left, right = bisect_right_desc(lambda i: 10 - i, a=5, b=6, target=5)
    assert left.x == 5 and right.x == 6
    assert left.fx >= 5 > right.fx


def test_invariant_b_le_a():
    with pytest.raises(ValueError):
        bisect_right_desc(lambda i: 10 - i, a=5, b=5, target=5)


def test_invariant_fa_lt_target():
    # f(a) must be >= target
    with pytest.raises(ValueError):
        bisect_right_desc(lambda i: 10 - i, a=6, b=10, target=5)  # f(6)=4 < 5


def test_invariant_fb_ge_target():
    # f(b) must be strictly less than target
    with pytest.raises(ValueError):
        bisect_right_desc(lambda i: 10 - i, a=0, b=5, target=5)  # f(5)=5, not < 5
