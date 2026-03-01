__all__ = ["ConvergenceError"]


class ConvergenceError(Exception):
    """Raised when a bisection loop exceeds its iteration limit.

    This indicates that the bracket did not narrow to within the required
    tolerance before ``max_iter`` iterations were exhausted. Consider
    increasing ``max_iter`` or loosening ``tol``.
    """
