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
    m, _, _ = real.bisect_right(
        f=lambda x: f(-x),
        a=-b,
        b=-a,
        target=target,
        tol=tol,
    )
    return bisection_result.BisectionResult(x=-m.x, fx=m.fx)


def find_last_root(
    f: t.Callable[[float], float],
    a: float,
    b: float,
    target: float,
    tol: float,
) -> t.Optional[bisection_result.BisectionResult[float]]:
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


def _to_callable(f: _SeqOrCallable) -> t.Callable[[int], float]:
    if callable(f):
        return f  # type: ignore[return-value]
    return f.__getitem__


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
    # descending: reflect via g(j) = f(-j) on [-b, -a], which is ascending
    if not (fb <= target < fa):
        return None
    left, _ = integral.bisect_right(f=lambda j: f(-j), a=-b, b=-a, target=target)
    i = -left.x
    return i if f(i) == target else None


def sequence_find_first(
    f: _SeqOrCallable,
    a: int,
    b: int,
    target: float,
) -> t.Optional[int]:
    """Return the minimum index in [a, b] where f(i) == target, or None. f must be monotone."""
    return _sequence_find_first(_to_callable(f), a, b, target)


def sequence_find_last(
    f: _SeqOrCallable,
    a: int,
    b: int,
    target: float,
) -> t.Optional[int]:
    """Return the maximum index in [a, b] where f(i) == target, or None. f must be monotone."""
    g = _to_callable(f)
    result = _sequence_find_first(f=lambda j: g(-j), a=-b, b=-a, target=target)
    return -result if result is not None else None


def sequence_predecessor(
    f: _SeqOrCallable,
    a: int,
    b: int,
    target: float,
) -> t.Optional[bisection_result.BisectionResult[int]]:
    """Return (index, value) of the element just before target's position in [a, b], or None.
    For ascending f this has f(i) < target; for descending f this has f(i) > target.
    f must be monotone."""
    g = _to_callable(f)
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
    if fa > fb:  # descending: predecessor has f(i) > target; reflect via g(j) = f(-j)
        if target >= fa:
            return None
        if target < fb:
            return bisection_result.BisectionResult(x=b, fx=fb)
        _, right = integral.bisect_right(f=lambda j: g(-j), a=-b, b=-a, target=target)
        return bisection_result.BisectionResult(x=-right.x, fx=right.fx)
    if a == b:
        return None
    raise ValueError(f"sequence is not strictly monotone: f({a}) == f({b}) == {fa}")


def sequence_successor(
    f: _SeqOrCallable,
    a: int,
    b: int,
    target: float,
) -> t.Optional[bisection_result.BisectionResult[int]]:
    """Return (index, value) of the element just after target's position in [a, b], or None.
    For ascending f this has f(i) > target; for descending f this has f(i) < target.
    f must be monotone."""
    g = _to_callable(f)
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
    if fa > fb:  # descending: successor has f(i) < target; reflect via g(j) = f(-j)
        if target <= fb:
            return None
        if target > fa:
            return bisection_result.BisectionResult(x=a, fx=fa)
        left, _ = integral.bisect_left(f=lambda j: g(-j), a=-b, b=-a, target=target)
        return bisection_result.BisectionResult(x=-left.x, fx=left.fx)
    if a == b:
        return None
    raise ValueError(f"sequence is not strictly monotone: f({a}) == f({b}) == {fa}")
