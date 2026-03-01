import dataclasses
import typing as t

_X = t.TypeVar("_X", int, float)


@dataclasses.dataclass(frozen=True)
class BisectionResult(t.Generic[_X]):
    """The result of a bisection step, pairing an input with its function value.

    ``x`` is ``float`` for real-domain functions and ``int`` for integer-domain
    functions. Instances are immutable.

    Attributes:
        x: The input value (a position on the domain).
        fx: The function value at ``x``.
    """

    x: _X
    fx: float
