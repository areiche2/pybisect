import typing as t

from . import bisection_result
from .exceptions import ConvergenceError

__all__ = ["bisect_left", "bisect_right", "bisect_left_desc", "bisect_right_desc"]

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
    """Bisect a monotone integer function to find its leftmost crossing.

    Requires ``f(a) < target <= f(b)`` and ``b > a``. Converges to the
    adjacent pair ``(left, right)`` where ``right.x - left.x == 1`` and
    ``f(left.x) < target <= f(right.x)``.

    If ``b - a == 1`` on entry the loop is skipped and the endpoints are
    returned directly.

    Args:
        f: A monotone ascending callable on integers.
        a: Left endpoint of the search interval (inclusive).
        b: Right endpoint of the search interval (inclusive). Must satisfy
            ``b > a``.
        target: The value to search for.
        max_iter: Maximum number of iterations before raising
            :exc:`ConvergenceError`. Defaults to 100.

    Returns:
        A 2-tuple ``(left, right)`` of
        :class:`~pybisect.bisection_result.BisectionResult` values where
        ``right.x - left.x == 1``.

    Raises:
        ValueError: If ``b <= a`` or the bracketing invariant
            ``f(a) < target <= f(b)`` is violated.
        ConvergenceError: If convergence is not reached within ``max_iter``
            iterations.

    Example:
        >>> import pybisect.integral as integral
        >>> left, right = integral.bisect_left(lambda i: i * 2, a=0, b=10, target=7)
        >>> left.x, right.x
        (3, 4)
    """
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
            f"bisect_left did not converge within {max_iter} iterations",
            max_iter=max_iter,
        )
    return (
        bisection_result.BisectionResult(x=a, fx=fa),
        bisection_result.BisectionResult(x=b, fx=fb),
    )


def bisect_left_desc(
    f: t.Callable[[int], float],
    a: int,
    b: int,
    target: float,
    max_iter: int = _MAX_ITER,
) -> t.Tuple[
    bisection_result.BisectionResult[int],
    bisection_result.BisectionResult[int],
]:
    """Bisect a monotone descending integer function to find its leftmost crossing.

    Requires ``f(a) > target >= f(b)`` and ``b > a``. Converges to the
    adjacent pair ``(left, right)`` where ``right.x - left.x == 1`` and
    ``f(left.x) > target >= f(right.x)``.

    If ``b - a == 1`` on entry the loop is skipped and the endpoints are
    returned directly.

    Args:
        f: A monotone descending callable on integers.
        a: Left endpoint of the search interval (inclusive).
        b: Right endpoint of the search interval (inclusive). Must satisfy
            ``b > a``.
        target: The value to search for.
        max_iter: Maximum number of iterations before raising
            :exc:`ConvergenceError`. Defaults to 100.

    Returns:
        A 2-tuple ``(left, right)`` of
        :class:`~pybisect.bisection_result.BisectionResult` values where
        ``right.x - left.x == 1``.

    Raises:
        ValueError: If ``b <= a`` or the bracketing invariant
            ``f(a) > target >= f(b)`` is violated.
        ConvergenceError: If convergence is not reached within ``max_iter``
            iterations.

    Example:
        >>> import pybisect.integral as integral
        >>> left, right = integral.bisect_left_desc(lambda i: 10 - i, a=0, b=10, target=6)
        >>> left.x, right.x
        (3, 4)
    """
    if not (b > a):
        raise ValueError(f"b must be greater than a, got a={a}, b={b}")
    fa, fb = f(a), f(b)
    if not (fa > target and target >= fb):
        raise ValueError(
            f"need f({a}) > {target} >= f({b}), got f({a})={fa}, f({b})={fb}"
        )
    for _ in range(max_iter):
        if b - a < 2:
            break
        m = a + (b - a) // 2
        fm = f(m)
        if fm > target:
            a = m
            fa = fm
        else:
            b = m
            fb = fm
    else:
        raise ConvergenceError(
            f"bisect_left_desc did not converge within {max_iter} iterations",
            max_iter=max_iter,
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
    """Bisect a monotone integer function to find its rightmost crossing.

    Requires ``f(a) <= target < f(b)`` and ``b > a``. Converges to the
    adjacent pair ``(left, right)`` where ``right.x - left.x == 1`` and
    ``f(left.x) <= target < f(right.x)``.

    If ``b - a == 1`` on entry the loop is skipped and the endpoints are
    returned directly.

    Args:
        f: A monotone ascending callable on integers.
        a: Left endpoint of the search interval (inclusive).
        b: Right endpoint of the search interval (inclusive). Must satisfy
            ``b > a``.
        target: The value to search for.
        max_iter: Maximum number of iterations before raising
            :exc:`ConvergenceError`. Defaults to 100.

    Returns:
        A 2-tuple ``(left, right)`` of
        :class:`~pybisect.bisection_result.BisectionResult` values where
        ``right.x - left.x == 1``.

    Raises:
        ValueError: If ``b <= a`` or the bracketing invariant
            ``f(a) <= target < f(b)`` is violated.
        ConvergenceError: If convergence is not reached within ``max_iter``
            iterations.

    Example:
        >>> import pybisect.integral as integral
        >>> left, right = integral.bisect_right(lambda i: i * 2, a=0, b=10, target=6)
        >>> left.x, right.x
        (3, 4)
    """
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
            f"bisect_right did not converge within {max_iter} iterations",
            max_iter=max_iter,
        )
    return (
        bisection_result.BisectionResult(x=a, fx=fa),
        bisection_result.BisectionResult(x=b, fx=fb),
    )


def bisect_right_desc(
    f: t.Callable[[int], float],
    a: int,
    b: int,
    target: float,
    max_iter: int = _MAX_ITER,
) -> t.Tuple[
    bisection_result.BisectionResult[int],
    bisection_result.BisectionResult[int],
]:
    """Bisect a monotone descending integer function to find its rightmost crossing.

    Requires ``f(a) >= target > f(b)`` and ``b > a``. Converges to the
    adjacent pair ``(left, right)`` where ``right.x - left.x == 1`` and
    ``f(left.x) >= target > f(right.x)``.

    If ``b - a == 1`` on entry the loop is skipped and the endpoints are
    returned directly.

    Args:
        f: A monotone descending callable on integers.
        a: Left endpoint of the search interval (inclusive).
        b: Right endpoint of the search interval (inclusive). Must satisfy
            ``b > a``.
        target: The value to search for.
        max_iter: Maximum number of iterations before raising
            :exc:`ConvergenceError`. Defaults to 100.

    Returns:
        A 2-tuple ``(left, right)`` of
        :class:`~pybisect.bisection_result.BisectionResult` values where
        ``right.x - left.x == 1``.

    Raises:
        ValueError: If ``b <= a`` or the bracketing invariant
            ``f(a) >= target > f(b)`` is violated.
        ConvergenceError: If convergence is not reached within ``max_iter``
            iterations.

    Example:
        >>> import pybisect.integral as integral
        >>> left, right = integral.bisect_right_desc(lambda i: 10 - i, a=0, b=10, target=5)
        >>> left.x, right.x
        (5, 6)
    """
    if not (b > a):
        raise ValueError(f"b must be greater than a, got a={a}, b={b}")
    fa, fb = f(a), f(b)
    if not (fa >= target and target > fb):
        raise ValueError(
            f"need f({a}) >= {target} > f({b}), got f({a})={fa}, f({b})={fb}"
        )
    for _ in range(max_iter):
        if b - a < 2:
            break
        m = a + (b - a) // 2
        fm = f(m)
        if fm >= target:
            a = m
            fa = fm
        else:
            b = m
            fb = fm
    else:
        raise ConvergenceError(
            f"bisect_right_desc did not converge within {max_iter} iterations",
            max_iter=max_iter,
        )
    return (
        bisection_result.BisectionResult(x=a, fx=fa),
        bisection_result.BisectionResult(x=b, fx=fb),
    )
