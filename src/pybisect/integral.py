import typing as t

from . import bisection_result
from .exceptions import ConvergenceError

__all__ = ["bisect_left", "bisect_right"]

_MAX_ITER = 100


def bisect_left(
    f: t.Callable[[int], float],
    a: int,
    b: int,
    target: float,
    max_iter: int = _MAX_ITER,
) -> t.Tuple[
    bisection_result.BisectionResult[int],
    bisection_result.BisectionResult[int],
]:
    if not (b > a):
        raise ValueError(f"b must be greater than a, got a={a}, b={b}")
    fa, fb = f(a), f(b)
    if not (fa < target and target <= fb):
        raise ValueError(
            f"need f({a}) < {target} <= f({b}), got f({a})={fa}, f({b})={fb}"
        )
    for _ in range(max_iter):
        if b - a < 2:
            break
        m = a + (b - a) // 2
        fm = f(m)
        if fm < target:
            a = m
            fa = fm
        else:
            b = m
            fb = fm
    else:
        raise ConvergenceError(
            f"bisect_left did not converge within {max_iter} iterations"
        )
    return (
        bisection_result.BisectionResult(x=a, fx=fa),
        bisection_result.BisectionResult(x=b, fx=fb),
    )


def bisect_right(
    f: t.Callable[[int], float],
    a: int,
    b: int,
    target: float,
    max_iter: int = _MAX_ITER,
) -> t.Tuple[
    bisection_result.BisectionResult[int],
    bisection_result.BisectionResult[int],
]:
    if not (b > a):
        raise ValueError(f"b must be greater than a, got a={a}, b={b}")
    fa, fb = f(a), f(b)
    if not (fa <= target and target < fb):
        raise ValueError(
            f"need f({a}) <= {target} < f({b}), got f({a})={fa}, f({b})={fb}"
        )
    for _ in range(max_iter):
        if b - a < 2:
            break
        m = a + (b - a) // 2
        fm = f(m)
        if target < fm:
            b = m
            fb = fm
        else:
            a = m
            fa = fm
    else:
        raise ConvergenceError(
            f"bisect_right did not converge within {max_iter} iterations"
        )
    return (
        bisection_result.BisectionResult(x=a, fx=fa),
        bisection_result.BisectionResult(x=b, fx=fb),
    )
