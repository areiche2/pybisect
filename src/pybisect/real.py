import math
import typing as t

from . import bisection_result
from .exceptions import ConvergenceError

__all__ = ["bisect_left", "bisect_right", "bisect_left_desc", "bisect_right_desc"]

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
    """Bisect a continuous ascending function to find its leftmost crossing.

    Requires ``f(a) < target <= f(b)`` and ``a < b``. Converges to the
    smallest ``x`` in ``[a, b]`` where ``f(x) >= target``.

    Args:
        f: A monotone ascending callable.
        a: Left endpoint of the search interval.
        b: Right endpoint of the search interval.
        target: The value to search for.
        tol: Stop when ``b - a <= tol``. Must be a finite positive number.
        max_iter: Maximum number of iterations before raising
            :exc:`ConvergenceError`. Defaults to 100.

    Returns:
        A 3-tuple ``(midpoint, left_bracket, right_bracket)`` of
        :class:`~pybisect.bisection_result.BisectionResult` values. The
        midpoint is the current best estimate; the brackets bound the crossing.

    Raises:
        ValueError: If ``tol`` is not a finite positive number, ``a >= b``,
            or the bracketing invariant ``f(a) < target <= f(b)`` is violated.
        ConvergenceError: If the bracket does not narrow to ``tol`` within
            ``max_iter`` iterations.

    Example:
        >>> import math
        >>> import pybisect.real as real
        >>> mid, left, right = real.bisect_left(math.sqrt, a=0.0, b=100.0, target=5.0, tol=1e-9)
        >>> round(mid.x, 4)
        25.0
    """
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
            f"bisect_left did not converge within {max_iter} iterations",
            max_iter=max_iter,
            bracket_width=b - a,
        )
    return (
        bisection_result.BisectionResult(x=m, fx=fm),
        bisection_result.BisectionResult(x=a, fx=fa),
        bisection_result.BisectionResult(x=b, fx=fb),
    )


def bisect_left_desc(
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
    """Bisect a continuous descending function to find its leftmost crossing.

    Requires ``f(a) > target >= f(b)`` and ``a < b``. Converges to the
    smallest ``x`` in ``[a, b]`` where ``f(x) <= target``.

    Args:
        f: A monotone descending callable.
        a: Left endpoint of the search interval.
        b: Right endpoint of the search interval.
        target: The value to search for.
        tol: Stop when ``b - a <= tol``. Must be a finite positive number.
        max_iter: Maximum number of iterations before raising
            :exc:`ConvergenceError`. Defaults to 100.

    Returns:
        A 3-tuple ``(midpoint, left_bracket, right_bracket)`` of
        :class:`~pybisect.bisection_result.BisectionResult` values.

    Raises:
        ValueError: If ``tol`` is not a finite positive number, ``a >= b``,
            or the bracketing invariant ``f(a) > target >= f(b)`` is violated.
        ConvergenceError: If the bracket does not narrow to ``tol`` within
            ``max_iter`` iterations.

    Example:
        >>> import math
        >>> import pybisect.real as real
        >>> mid, left, right = real.bisect_left_desc(lambda x: -x**2, a=0.0, b=5.0, target=-25.0, tol=1e-9)
        >>> round(mid.x, 4)
        5.0
    """
    if not (0 < tol < math.inf):
        raise ValueError(f"tol must be a finite positive number, got {tol}")
    if not (a < b):
        raise ValueError(f"a must be less than b, got a={a}, b={b}")
    fa, fb = f(a), f(b)
    if not (fa > target and target >= fb):
        raise ValueError(
            f"need f({a}) > {target} >= f({b}), got f({a})={fa}, f({b})={fb}"
        )
    m = a + (b - a) / 2
    fm = f(m)
    for _ in range(max_iter):
        if (b - a) <= tol:
            break
        if fm > target:
            a = m
            fa = fm
        else:
            b = m
            fb = fm
        m = a + (b - a) / 2
        fm = f(m)
    else:
        raise ConvergenceError(
            f"bisect_left_desc did not converge within {max_iter} iterations",
            max_iter=max_iter,
            bracket_width=b - a,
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
    """Bisect a continuous ascending function to find its rightmost crossing.

    Requires ``f(a) <= target < f(b)`` and ``a < b``. Converges to the
    largest ``x`` in ``[a, b]`` where ``f(x) <= target``.

    Args:
        f: A monotone ascending callable.
        a: Left endpoint of the search interval.
        b: Right endpoint of the search interval.
        target: The value to search for.
        tol: Stop when ``b - a <= tol``. Must be a finite positive number.
        max_iter: Maximum number of iterations before raising
            :exc:`ConvergenceError`. Defaults to 100.

    Returns:
        A 3-tuple ``(midpoint, left_bracket, right_bracket)`` of
        :class:`~pybisect.bisection_result.BisectionResult` values.

    Raises:
        ValueError: If ``tol`` is not a finite positive number, ``a >= b``,
            or the bracketing invariant ``f(a) <= target < f(b)`` is violated.
        ConvergenceError: If the bracket does not narrow to ``tol`` within
            ``max_iter`` iterations.

    Example:
        >>> import math
        >>> import pybisect.real as real
        >>> mid, left, right = real.bisect_right(math.sqrt, a=0.0, b=100.0, target=5.0, tol=1e-9)
        >>> round(mid.x, 4)
        25.0
    """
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
            f"bisect_right did not converge within {max_iter} iterations",
            max_iter=max_iter,
            bracket_width=b - a,
        )
    return (
        bisection_result.BisectionResult(x=m, fx=fm),
        bisection_result.BisectionResult(x=a, fx=fa),
        bisection_result.BisectionResult(x=b, fx=fb),
    )


def bisect_right_desc(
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
    """Bisect a continuous descending function to find its rightmost crossing.

    Requires ``f(a) >= target > f(b)`` and ``a < b``. Converges to the
    largest ``x`` in ``[a, b]`` where ``f(x) >= target``.

    Args:
        f: A monotone descending callable.
        a: Left endpoint of the search interval.
        b: Right endpoint of the search interval.
        target: The value to search for.
        tol: Stop when ``b - a <= tol``. Must be a finite positive number.
        max_iter: Maximum number of iterations before raising
            :exc:`ConvergenceError`. Defaults to 100.

    Returns:
        A 3-tuple ``(midpoint, left_bracket, right_bracket)`` of
        :class:`~pybisect.bisection_result.BisectionResult` values.

    Raises:
        ValueError: If ``tol`` is not a finite positive number, ``a >= b``,
            or the bracketing invariant ``f(a) >= target > f(b)`` is violated.
        ConvergenceError: If the bracket does not narrow to ``tol`` within
            ``max_iter`` iterations.

    Example:
        >>> import math
        >>> import pybisect.real as real
        >>> mid, left, right = real.bisect_right_desc(lambda x: -x**2, a=0.0, b=6.0, target=-25.0, tol=1e-9)
        >>> round(mid.x, 4)
        5.0
    """
    if not (0 < tol < math.inf):
        raise ValueError(f"tol must be a finite positive number, got {tol}")
    if not (a < b):
        raise ValueError(f"a must be less than b, got a={a}, b={b}")
    fa, fb = f(a), f(b)
    if not (fa >= target and target > fb):
        raise ValueError(
            f"need f({a}) >= {target} > f({b}), got f({a})={fa}, f({b})={fb}"
        )
    m = a + (b - a) / 2
    fm = f(m)
    for _ in range(max_iter):
        if (b - a) <= tol:
            break
        if fm >= target:
            a = m
            fa = fm
        else:
            b = m
            fb = fm
        m = a + (b - a) / 2
        fm = f(m)
    else:
        raise ConvergenceError(
            f"bisect_right_desc did not converge within {max_iter} iterations",
            max_iter=max_iter,
            bracket_width=b - a,
        )
    return (
        bisection_result.BisectionResult(x=m, fx=fm),
        bisection_result.BisectionResult(x=a, fx=fa),
        bisection_result.BisectionResult(x=b, fx=fb),
    )
