import dataclasses
import typing as t

_X = t.TypeVar("_X", int, float)


@dataclasses.dataclass(frozen=True)
class BisectionResult(t.Generic[_X]):
    x: _X
    fx: float
