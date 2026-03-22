from pybisect import sequence_find_first, sequence_find_last


# --- ascending ---


def test_find_first_ascending_single_occurrence():
    seq = (1, 2, 3, 4, 5)
    assert sequence_find_first(seq, 0, 4, 3) == 2


def test_find_first_ascending_plateau():
    seq = (1, 2, 2, 3)
    assert sequence_find_first(seq, 0, 3, 2) == 1


def test_find_first_ascending_left_boundary():
    seq = (2, 3, 4, 5)
    assert sequence_find_first(seq, 0, 3, 2) == 0


def test_find_first_ascending_right_boundary():
    seq = (1, 2, 3, 5)
    assert sequence_find_first(seq, 0, 3, 5) == 3


def test_find_first_ascending_not_present():
    seq = (1, 3, 4)
    assert sequence_find_first(seq, 0, 2, 2) is None


def test_find_first_ascending_out_of_range():
    seq = (1, 2, 3)
    assert sequence_find_first(seq, 0, 2, 5) is None


def test_find_last_ascending_single_occurrence():
    seq = (1, 2, 3, 4, 5)
    assert sequence_find_last(seq, 0, 4, 3) == 2


def test_find_last_ascending_plateau():
    seq = (1, 2, 2, 3)
    assert sequence_find_last(seq, 0, 3, 2) == 2


def test_find_last_ascending_left_boundary():
    seq = (2, 3, 4, 5)
    assert sequence_find_last(seq, 0, 3, 2) == 0


def test_find_last_ascending_right_boundary():
    seq = (1, 2, 3, 5)
    assert sequence_find_last(seq, 0, 3, 5) == 3


def test_find_last_ascending_not_present():
    seq = (1, 3, 4)
    assert sequence_find_last(seq, 0, 2, 2) is None


def test_find_last_ascending_out_of_range():
    seq = (1, 2, 3)
    assert sequence_find_last(seq, 0, 2, 5) is None


# --- descending ---


def test_find_first_descending_single_occurrence():
    seq = (5, 4, 3, 2, 1)
    assert sequence_find_first(seq, 0, 4, 3) == 2


def test_find_first_descending_plateau():
    seq = (3, 2, 2, 1)
    assert sequence_find_first(seq, 0, 3, 2) == 1


def test_find_first_descending_left_boundary():
    seq = (5, 4, 3, 2)
    assert sequence_find_first(seq, 0, 3, 5) == 0


def test_find_first_descending_right_boundary():
    seq = (5, 4, 3, 1)
    assert sequence_find_first(seq, 0, 3, 1) == 3


def test_find_first_descending_not_present():
    seq = (5, 3, 1)
    assert sequence_find_first(seq, 0, 2, 2) is None


def test_find_first_descending_out_of_range():
    seq = (5, 4, 3)
    assert sequence_find_first(seq, 0, 2, 6) is None


def test_find_last_descending_single_occurrence():
    seq = (5, 4, 3, 2, 1)
    assert sequence_find_last(seq, 0, 4, 3) == 2


def test_find_last_descending_plateau():
    seq = (3, 2, 2, 1)
    assert sequence_find_last(seq, 0, 3, 2) == 2


def test_find_last_descending_left_boundary():
    seq = (5, 4, 3, 2)
    assert sequence_find_last(seq, 0, 3, 5) == 0


def test_find_last_descending_right_boundary():
    seq = (5, 4, 3, 1)
    assert sequence_find_last(seq, 0, 3, 1) == 3


def test_find_last_descending_not_present():
    seq = (5, 3, 1)
    assert sequence_find_last(seq, 0, 2, 2) is None


def test_find_last_descending_out_of_range():
    seq = (5, 4, 3)
    assert sequence_find_last(seq, 0, 2, 6) is None


# --- edge cases ---


def test_find_first_invalid_range():
    assert sequence_find_first(lambda i: i, 5, 3, 1) is None


def test_find_first_single_element_found():
    assert sequence_find_first([3], 0, 0, 3) == 0


def test_find_first_single_element_not_found():
    assert sequence_find_first([3], 0, 0, 1) is None


def test_find_last_single_element_found():
    assert sequence_find_last([3], 0, 0, 3) == 0


def test_find_last_single_element_not_found():
    assert sequence_find_last([3], 0, 0, 1) is None


# --- None defaults (sequence only) ---


def test_find_first_none_both_found():
    seq = [1, 3, 3, 3, 7]
    assert sequence_find_first(seq, None, None, 3) == 1


def test_find_first_none_a_only():
    seq = [1, 3, 3, 3, 7]
    assert sequence_find_first(seq, None, 4, 3) == 1


def test_find_first_none_b_only():
    seq = [1, 3, 3, 3, 7]
    assert sequence_find_first(seq, 0, None, 3) == 1


def test_find_first_none_both_not_found():
    seq = [1, 3, 5, 7, 9]
    assert sequence_find_first(seq, None, None, 4) is None


def test_find_last_none_both_found():
    seq = [1, 3, 3, 3, 7]
    assert sequence_find_last(seq, None, None, 3) == 3


def test_find_last_none_both_not_found():
    seq = [1, 3, 5, 7, 9]
    assert sequence_find_last(seq, None, None, 4) is None


def test_find_first_callable_none_raises():
    import pytest

    with pytest.raises(ValueError):
        sequence_find_first(lambda i: i, None, 4, 2)


def test_find_last_callable_none_raises():
    import pytest

    with pytest.raises(ValueError):
        sequence_find_last(lambda i: i, 0, None, 2)
