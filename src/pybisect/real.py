import math
import typing as t

from . import bisection_result
from .exceptions import ConvergenceError

__all__ = ["bisect_left", "bisect_right"]

_MAX_ITER = 100


def bisect_left(
    f: t.Callable[[float], float],
    a: float,
    b: float,
    target: float,
    tol: float,
    max_iter: int = _MAX_ITER,
) -> t.Tuple[
    bisection_result.BisectionResult[float],
    bisection_result.BisectionResult[float],
    bisection_result.BisectionResult[float],
]:
    if not (0 < tol < math.inf):
        raise ValueError(f"tol must be a finite positive number, got {tol}")
    if not (a < b):
        raise ValueError(f"a must be less than b, got a={a}, b={b}")
    fa, fb = f(a), f(b)
    if not (fa < target and target <= fb):
        raise ValueError(
            f"need f({a}) < {target} <= f({b}), got f({a})={fa}, f({b})={fb}"
        )
    m = a + (b - a) / 2
    fm = f(m)
    for _ in range(max_iter):
        if (b - a) <= tol:
            break
        if fm < target:
            a = m
            fa = fm
        else:
            b = m
            fb = fm
        m = a + (b - a) / 2
        fm = f(m)
    else:
        raise ConvergenceError(
            f"bisect_left did not converge within {max_iter} iterations"
        )
    return (
        bisection_result.BisectionResult(x=m, fx=fm),
        bisection_result.BisectionResult(x=a, fx=fa),
        bisection_result.BisectionResult(x=b, fx=fb),
    )


def bisect_right(
    f: t.Callable[[float], float],
    a: float,
    b: float,
    target: float,
    tol: float,
    max_iter: int = _MAX_ITER,
) -> t.Tuple[
    bisection_result.BisectionResult[float],
    bisection_result.BisectionResult[float],
    bisection_result.BisectionResult[float],
]:
    if not (0 < tol < math.inf):
        raise ValueError(f"tol must be a finite positive number, got {tol}")
    if not (a < b):
        raise ValueError(f"a must be less than b, got a={a}, b={b}")
    fa, fb = f(a), f(b)
    if not (fa <= target and target < fb):
        raise ValueError(
            f"need f({a}) <= {target} < f({b}), got f({a})={fa}, f({b})={fb}"
        )
    m = a + (b - a) / 2
    fm = f(m)
    for _ in range(max_iter):
        if (b - a) <= tol:
            break
        if target < fm:
            b = m
            fb = fm
        else:
            a = m
            fa = fm
        m = a + (b - a) / 2
        fm = f(m)
    else:
        raise ConvergenceError(
            f"bisect_right did not converge within {max_iter} iterations"
        )
    return (
        bisection_result.BisectionResult(x=m, fx=fm),
        bisection_result.BisectionResult(x=a, fx=fa),
        bisection_result.BisectionResult(x=b, fx=fb),
    )
