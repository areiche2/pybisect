import math
import typing as t
from . import real
from . import bisection_result
from . import integral
from .exceptions import ConvergenceError

__all__ = [
    "ConvergenceError",
    "find_first_root",
    "find_last_root",
    "sequence_find_first",
    "sequence_find_last",
    "sequence_predecessor",
    "sequence_successor",
]


def find_first_root(
    f: t.Callable[[float], float],
    a: float,
    b: float,
    target: float,
    tol: float,
) -> t.Optional[bisection_result.BisectionResult[float]]:
    """Return the leftmost ``x`` in ``[a, b]`` where ``f(x) ≈ target``.

    Works with both ascending and descending monotone functions. Returns
    immediately if ``f(a) == target``. Returns ``None`` if the target is
    outside the range of ``f`` over ``[a, b]`` or if ``f`` is flat.

    Args:
        f: A monotone callable (ascending or descending).
        a: Left endpoint of the search interval.
        b: Right endpoint of the search interval. Must satisfy ``a < b``.
        target: The function value to locate.
        tol: Convergence tolerance. Stop when the bracket width is ``<= tol``.
            Must be a finite positive number.

    Returns:
        A :class:`~pybisect.bisection_result.BisectionResult` at the leftmost
        crossing, or ``None`` if no crossing exists in ``[a, b]``.

    Raises:
        ValueError: If ``tol`` is not a finite positive number or ``a >= b``.

    Example:
        >>> import math
        >>> import pybisect
        >>> result = pybisect.find_first_root(math.sqrt, a=0.0, b=100.0, target=5.0, tol=1e-9)
        >>> round(result.x, 1)
        25.0
    """
    if not (0 < tol < math.inf):
        raise ValueError(f"tol must be a finite positive number, got {tol}")
    if not (a < b):
        raise ValueError(f"a must be less than b, got a={a}, b={b}")
    fa, fb = f(a), f(b)
    if fa == target:
        return bisection_result.BisectionResult(x=a, fx=fa)
    if fa == fb:  # flat
        return None
    if fa < fb:
        if not (fa < target and target <= fb):
            return None
        m, _, _ = real.bisect_left(
            f=f,
            a=a,
            b=b,
            target=target,
            tol=tol,
        )
        return m
    if not (fb <= target and target < fa):
        return None
    m, _, _ = real.bisect_left_desc(f=f, a=a, b=b, target=target, tol=tol)
    return m


def find_last_root(
    f: t.Callable[[float], float],
    a: float,
    b: float,
    target: float,
    tol: float,
) -> t.Optional[bisection_result.BisectionResult[float]]:
    """Return the rightmost ``x`` in ``[a, b]`` where ``f(x) ≈ target``.

    Works with both ascending and descending monotone functions. Returns
    ``None`` if the target is outside the range of ``f`` over ``[a, b]``
    or if ``f`` is flat.

    Args:
        f: A monotone callable (ascending or descending).
        a: Left endpoint of the search interval.
        b: Right endpoint of the search interval. Must satisfy ``a < b``.
        target: The function value to locate.
        tol: Convergence tolerance. Stop when the bracket width is ``<= tol``.
            Must be a finite positive number.

    Returns:
        A :class:`~pybisect.bisection_result.BisectionResult` at the rightmost
        crossing, or ``None`` if no crossing exists in ``[a, b]``.

    Raises:
        ValueError: If ``tol`` is not a finite positive number or ``a >= b``.

    Example:
        >>> import math
        >>> import pybisect
        >>> result = pybisect.find_last_root(math.sqrt, a=0.0, b=100.0, target=5.0, tol=1e-9)
        >>> round(result.x, 1)
        25.0
    """
    if not (a < b):
        raise ValueError(f"a must be less than b, got a={a}, b={b}")
    res = find_first_root(
        f=lambda x: f(-x),
        a=-b,
        b=-a,
        target=target,
        tol=tol,
    )
    return (
        None
        if res is None
        else bisection_result.BisectionResult(
            x=-res.x,
            fx=res.fx,
        )
    )


_SeqOrCallable = t.Union[t.Callable[[int], float], t.Sequence[float]]


def _to_callable(
    f: _SeqOrCallable,
    a: t.Optional[int],
    b: t.Optional[int],
) -> t.Tuple[t.Callable[[int], float], int, int]:
    if callable(f):
        if a is None or b is None:
            raise ValueError("a and b must be provided when f is a callable")
        return f, a, b
    resolved_a = 0 if a is None else a
    resolved_b = len(f) - 1 if b is None else b
    return f.__getitem__, resolved_a, resolved_b


def _sequence_find_first(
    f: t.Callable[[int], float],
    a: int,
    b: int,
    target: float,
) -> t.Optional[int]:
    if a > b:
        return None
    fa = f(a)
    if fa == target:
        return a
    if a == b:
        return None
    fb = f(b)
    if fa == fb:
        raise ValueError(f"sequence is not strictly monotone: f({a}) == f({b}) == {fa}")
    if fa < fb:  # ascending
        if not (fa < target <= fb):
            return None
        _, right = integral.bisect_left(f=f, a=a, b=b, target=target)
        return right.x if right.fx == target else None
    # descending
    if not (fb <= target < fa):
        return None
    _, right = integral.bisect_left_desc(f=f, a=a, b=b, target=target)
    return right.x if right.fx == target else None


def sequence_find_first(
    f: _SeqOrCallable,
    a: t.Optional[int],
    b: t.Optional[int],
    target: float,
) -> t.Optional[int]:
    """Return the minimum index in ``[a, b]`` where ``f(i) == target``, or ``None``.

    Accepts a callable ``f(i)`` or any sequence (list, tuple, etc.).  The
    sequence must be strictly monotone (ascending or descending) over
    ``[a, b]``.

    When ``f`` is a sequence, ``a`` and ``b`` may be ``None``; they default to
    ``0`` and ``len(f) - 1`` respectively.

    Args:
        f: A monotone callable or sequence.
        a: Start of the index range (inclusive). ``None`` defaults to ``0``
            when ``f`` is a sequence.
        b: End of the index range (inclusive). ``None`` defaults to
            ``len(f) - 1`` when ``f`` is a sequence.
        target: The value to search for.

    Returns:
        The smallest index where ``f(i) == target``, or ``None`` if the value
        is not present in the range.

    Raises:
        ValueError: If ``f(a) == f(b)`` (flat sequence), or if ``f`` is a
            callable and ``a`` or ``b`` is ``None``.

    Example:
        >>> pybisect.sequence_find_first([1, 3, 3, 3, 7], a=0, b=4, target=3)
        1
        >>> pybisect.sequence_find_first([1, 3, 3, 3, 7], a=None, b=None, target=3)
        1
    """
    g, ra, rb = _to_callable(f, a, b)
    return _sequence_find_first(g, ra, rb, target)


def sequence_find_last(
    f: _SeqOrCallable,
    a: t.Optional[int],
    b: t.Optional[int],
    target: float,
) -> t.Optional[int]:
    """Return the maximum index in ``[a, b]`` where ``f(i) == target``, or ``None``.

    Accepts a callable ``f(i)`` or any sequence (list, tuple, etc.).  The
    sequence must be strictly monotone (ascending or descending) over
    ``[a, b]``.

    When ``f`` is a sequence, ``a`` and ``b`` may be ``None``; they default to
    ``0`` and ``len(f) - 1`` respectively.

    Args:
        f: A monotone callable or sequence.
        a: Start of the index range (inclusive). ``None`` defaults to ``0``
            when ``f`` is a sequence.
        b: End of the index range (inclusive). ``None`` defaults to
            ``len(f) - 1`` when ``f`` is a sequence.
        target: The value to search for.

    Returns:
        The largest index where ``f(i) == target``, or ``None`` if the value
        is not present in the range.

    Raises:
        ValueError: If ``f(a) == f(b)`` (flat sequence), or if ``f`` is a
            callable and ``a`` or ``b`` is ``None``.

    Example:
        >>> pybisect.sequence_find_last([1, 3, 3, 3, 7], a=0, b=4, target=3)
        3
        >>> pybisect.sequence_find_last([1, 3, 3, 3, 7], a=None, b=None, target=3)
        3
    """
    g, ra, rb = _to_callable(f, a, b)
    result = _sequence_find_first(f=lambda j: g(-j), a=-rb, b=-ra, target=target)
    return -result if result is not None else None


def sequence_predecessor(
    f: _SeqOrCallable,
    a: t.Optional[int],
    b: t.Optional[int],
    target: float,
) -> t.Optional[bisection_result.BisectionResult[int]]:
    """Return the element at the highest index strictly before target's position.

    The predecessor is the element at the largest index in ``[a, b]`` whose
    position is strictly less than target's position.  For an ascending
    sequence this element has ``f(i) < target``; for a descending sequence it
    has ``f(i) > target``.

    Target does not need to exist in the sequence.  If target is present, the
    predecessor is the element immediately before it.  If target is absent, the
    predecessor is the element just before where target would be inserted.

    When ``f`` is a sequence, ``a`` and ``b`` may be ``None``; they default to
    ``0`` and ``len(f) - 1`` respectively.

    Args:
        f: A monotone callable or sequence.
        a: Start of the index range (inclusive). ``None`` defaults to ``0``
            when ``f`` is a sequence.
        b: End of the index range (inclusive). ``None`` defaults to
            ``len(f) - 1`` when ``f`` is a sequence.
        target: The reference value.

    Returns:
        A :class:`~pybisect.bisection_result.BisectionResult` for the
        predecessor element, or ``None`` if target's position is at or before
        index ``a``.

    Raises:
        ValueError: If ``f(a) == f(b)`` and ``a != b`` (flat sequence), or if
            ``f`` is a callable and ``a`` or ``b`` is ``None``.

    Example:
        >>> pybisect.sequence_predecessor([1, 3, 3, 3, 7], a=0, b=4, target=3)
        BisectionResult(x=0, fx=1)
        >>> pybisect.sequence_predecessor([1, 3, 3, 3, 7], a=None, b=None, target=3)
        BisectionResult(x=0, fx=1)
    """
    g, a, b = _to_callable(f, a, b)
    if a > b:
        return None
    fa, fb = g(a), g(b)
    if fa < fb:  # ascending: predecessor has f(i) < target
        if fa >= target:
            return None
        if fb < target:
            return bisection_result.BisectionResult(x=b, fx=fb)
        left, _ = integral.bisect_left(f=g, a=a, b=b, target=target)
        return left
    if fa > fb:  # descending: predecessor has f(i) > target
        if target >= fa:
            return None
        if target < fb:
            return bisection_result.BisectionResult(x=b, fx=fb)
        left, _ = integral.bisect_left_desc(f=g, a=a, b=b, target=target)
        return left
    if a == b:
        return None
    raise ValueError(f"sequence is not strictly monotone: f({a}) == f({b}) == {fa}")


def sequence_successor(
    f: _SeqOrCallable,
    a: t.Optional[int],
    b: t.Optional[int],
    target: float,
) -> t.Optional[bisection_result.BisectionResult[int]]:
    """Return the element at the lowest index strictly after target's position.

    The successor is the element at the smallest index in ``[a, b]`` whose
    position is strictly greater than target's position.  For an ascending
    sequence this element has ``f(i) > target``; for a descending sequence it
    has ``f(i) < target``.

    Target does not need to exist in the sequence.  If target is present, the
    successor is the element immediately after it.  If target is absent, the
    successor is the element just after where target would be inserted.

    When ``f`` is a sequence, ``a`` and ``b`` may be ``None``; they default to
    ``0`` and ``len(f) - 1`` respectively.

    Args:
        f: A monotone callable or sequence.
        a: Start of the index range (inclusive). ``None`` defaults to ``0``
            when ``f`` is a sequence.
        b: End of the index range (inclusive). ``None`` defaults to
            ``len(f) - 1`` when ``f`` is a sequence.
        target: The reference value.

    Returns:
        A :class:`~pybisect.bisection_result.BisectionResult` for the
        successor element, or ``None`` if target's position is at or after
        index ``b``.

    Raises:
        ValueError: If ``f(a) == f(b)`` and ``a != b`` (flat sequence), or if
            ``f`` is a callable and ``a`` or ``b`` is ``None``.

    Example:
        >>> pybisect.sequence_successor([1, 3, 3, 3, 7], a=0, b=4, target=3)
        BisectionResult(x=4, fx=7)
        >>> pybisect.sequence_successor([1, 3, 3, 3, 7], a=None, b=None, target=3)
        BisectionResult(x=4, fx=7)
    """
    g, a, b = _to_callable(f, a, b)
    if a > b:
        return None
    fa, fb = g(a), g(b)
    if fa < fb:  # ascending: successor has f(i) > target
        if fb <= target:
            return None
        if fa > target:
            return bisection_result.BisectionResult(x=a, fx=fa)
        _, right = integral.bisect_right(f=g, a=a, b=b, target=target)
        return right
    if fa > fb:  # descending: successor has f(i) < target
        if target <= fb:
            return None
        if target > fa:
            return bisection_result.BisectionResult(x=a, fx=fa)
        _, right = integral.bisect_right_desc(f=g, a=a, b=b, target=target)
        return right
    if a == b:
        return None
    raise ValueError(f"sequence is not strictly monotone: f({a}) == f({b}) == {fa}")
