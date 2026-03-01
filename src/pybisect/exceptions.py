__all__ = ["ConvergenceError"]

import typing as t


class ConvergenceError(Exception):
    """Raised when a bisection loop exceeds its iteration limit.

    This indicates that the bracket did not narrow to within the required
    tolerance before ``max_iter`` iterations were exhausted. Consider
    increasing ``max_iter`` or loosening ``tol``.

    Attributes:
        max_iter: The iteration limit that was reached.
        bracket_width: The width of the bracket at the point of failure.
            ``None`` for integer-domain bisection, where convergence is exact.
    """

    def __init__(
        self,
        message: str,
        max_iter: int,
        bracket_width: t.Optional[float] = None,
    ) -> None:
        super().__init__(message)
        self.max_iter = max_iter
        self.bracket_width = bracket_width
