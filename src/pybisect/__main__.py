import typing as t

from pybisect import find_first_root
from pybisect import _tower


def _fill_f(row: int, glass: int) -> t.Callable[[float], float]:
    def f(x: float) -> float:
        return _tower.champagne(x, row, glass)

    return f


def main() -> None:
    rows = 7
    print("Champagne tower — cups to pour to fill each glass\n")
    all_amounts = []
    for row in range(1, rows + 1):
        amounts = []
        for glass in range(1, row + 1):
            result = find_first_root(
                f=_fill_f(row, glass), a=0, b=1e6, target=1.0, tol=1e-6
            )
            amounts.append(result.x if result is not None else float("inf"))
        all_amounts.append(amounts)
    max_width = len("  ".join(f"{v:8.2f}" for v in all_amounts[-1]))
    for amounts in all_amounts:
        values = "  ".join(f"{v:8.2f}" for v in amounts)
        pad = (max_width - len(values)) // 2
        print(" " * pad + values)


if __name__ == "__main__":
    main()
