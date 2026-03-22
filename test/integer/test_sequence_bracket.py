import pytest

from pybisect import sequence_predecessor, sequence_successor
from pybisect.bisection_result import BisectionResult


# --- sequence_predecessor ascending ---


def test_predecessor_ascending_middle():
    seq = (1, 2, 3, 4, 5)
    assert sequence_predecessor(seq, 0, 4, 3) == BisectionResult(x=1, fx=2)


def test_predecessor_ascending_target_at_left():
    seq = (1, 2, 3, 4, 5)
    assert sequence_predecessor(seq, 0, 4, 2) == BisectionResult(x=0, fx=1)


def test_predecessor_ascending_target_beyond_right():
    seq = (1, 2, 3)
    assert sequence_predecessor(seq, 0, 2, 5) == BisectionResult(x=2, fx=3)


def test_predecessor_ascending_target_at_min():
    seq = (1, 2, 3)
    assert sequence_predecessor(seq, 0, 2, 1) is None


def test_predecessor_ascending_plateau():
    # predecessor is just before the first occurrence
    seq = (1, 2, 2, 2, 3)
    assert sequence_predecessor(seq, 0, 4, 2) == BisectionResult(x=0, fx=1)


# --- sequence_predecessor descending ---


def test_predecessor_descending_middle():
    # predecessor has higher value (lower index) than target
    seq = (5, 4, 3, 2, 1)
    assert sequence_predecessor(seq, 0, 4, 3) == BisectionResult(x=1, fx=4)


def test_predecessor_descending_target_beyond_right():
    seq = (5, 4, 3)
    assert sequence_predecessor(seq, 0, 2, 1) == BisectionResult(x=2, fx=3)


def test_predecessor_descending_target_at_max():
    seq = (5, 4, 3)
    assert sequence_predecessor(seq, 0, 2, 5) is None


def test_predecessor_descending_plateau():
    # predecessor is just before the first occurrence
    seq = (3, 2, 2, 2, 1)
    assert sequence_predecessor(seq, 0, 4, 2) == BisectionResult(x=0, fx=3)


# --- sequence_predecessor edge cases ---


def test_predecessor_invalid_range():
    assert sequence_predecessor(lambda i: i, 5, 3, 1) is None


def test_predecessor_flat():
    with pytest.raises(ValueError):
        sequence_predecessor(lambda i: 2, 0, 4, 3)


# --- sequence_successor ascending ---


def test_successor_ascending_middle():
    seq = (1, 2, 3, 4, 5)
    assert sequence_successor(seq, 0, 4, 3) == BisectionResult(x=3, fx=4)


def test_successor_ascending_target_at_right():
    seq = (1, 2, 3, 4, 5)
    assert sequence_successor(seq, 0, 4, 4) == BisectionResult(x=4, fx=5)


def test_successor_ascending_target_before_left():
    seq = (1, 2, 3)
    assert sequence_successor(seq, 0, 2, 0) == BisectionResult(x=0, fx=1)


def test_successor_ascending_target_at_max():
    seq = (1, 2, 3)
    assert sequence_successor(seq, 0, 2, 3) is None


def test_successor_ascending_plateau():
    # successor is just after the last occurrence
    seq = (1, 2, 2, 2, 3)
    assert sequence_successor(seq, 0, 4, 2) == BisectionResult(x=4, fx=3)


# --- sequence_successor descending ---


def test_successor_descending_middle():
    # successor has lower value (higher index) than target
    seq = (5, 4, 3, 2, 1)
    assert sequence_successor(seq, 0, 4, 3) == BisectionResult(x=3, fx=2)


def test_successor_descending_target_before_left():
    seq = (5, 4, 3)
    assert sequence_successor(seq, 0, 2, 6) == BisectionResult(x=0, fx=5)


def test_successor_descending_target_at_min():
    seq = (5, 4, 3)
    assert sequence_successor(seq, 0, 2, 3) is None


def test_successor_descending_plateau():
    # successor is just after the last occurrence
    seq = (3, 2, 2, 2, 1)
    assert sequence_successor(seq, 0, 4, 2) == BisectionResult(x=4, fx=1)


# --- sequence_successor edge cases ---


def test_successor_invalid_range():
    assert sequence_successor(lambda i: i, 5, 3, 1) is None


def test_successor_flat():
    with pytest.raises(ValueError):
        sequence_successor(lambda i: 2, 0, 4, 1)


# --- single-element range ---


def test_predecessor_single_element():
    assert sequence_predecessor([5], 0, 0, 3) is None
    assert sequence_predecessor([5], 0, 0, 5) is None
    assert sequence_predecessor([5], 0, 0, 7) is None


def test_successor_single_element():
    assert sequence_successor([5], 0, 0, 3) is None
    assert sequence_successor([5], 0, 0, 5) is None
    assert sequence_successor([5], 0, 0, 7) is None


# --- None defaults (sequence only) ---


def test_predecessor_none_both():
    seq = [1, 3, 3, 3, 7]
    assert sequence_predecessor(seq, None, None, 3) == BisectionResult(x=0, fx=1)


def test_predecessor_none_a_only():
    seq = [1, 3, 3, 3, 7]
    assert sequence_predecessor(seq, None, 4, 3) == BisectionResult(x=0, fx=1)


def test_predecessor_none_b_only():
    seq = [1, 3, 3, 3, 7]
    assert sequence_predecessor(seq, 0, None, 3) == BisectionResult(x=0, fx=1)


def test_successor_none_both():
    seq = [1, 3, 3, 3, 7]
    assert sequence_successor(seq, None, None, 3) == BisectionResult(x=4, fx=7)


def test_successor_none_a_only():
    seq = [1, 3, 3, 3, 7]
    assert sequence_successor(seq, None, 4, 3) == BisectionResult(x=4, fx=7)


def test_successor_none_b_only():
    seq = [1, 3, 3, 3, 7]
    assert sequence_successor(seq, 0, None, 3) == BisectionResult(x=4, fx=7)


def test_predecessor_callable_none_raises():
    with pytest.raises(ValueError):
        sequence_predecessor(lambda i: i, None, 4, 2)


def test_successor_callable_none_raises():
    with pytest.raises(ValueError):
        sequence_successor(lambda i: i, 0, None, 2)
