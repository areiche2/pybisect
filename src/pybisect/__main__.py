import typing as t

from pybisect import find_first_root
from pybisect import _tower


def _fill_f(row: int, glass: int) -> t.Callable[[float], float]:
    def f(x: float) -> float:
        return _tower.champagne(x, row, glass)

    return f


def main() -> None:
    rows = 5
    print("Champagne tower — cups to pour to fill each glass\n")
    for row in range(1, rows + 1):
        amounts = []
        for glass in range(1, row + 1):
            result = find_first_root(
                f=_fill_f(row, glass), a=0, b=1e6, target=1.0, tol=1e-6
            )
            amounts.append(result.x if result is not None else float("inf"))
        values = "  ".join(f"{v:8.2f}" for v in amounts)
        print(f"Row {row}:  {values}")


if __name__ == "__main__":
    main()
