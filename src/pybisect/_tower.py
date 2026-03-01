__all__ = ["champagne"]


def _overflow(v: float) -> float:
    return max((v - 1) / 2, 0)


def champagne(poured: float, query_row: int, query_glass: int) -> float:
    if not poured:
        return 0
    row = [poured]
    for i in range(2, query_row + 1):
        next_row = [0.0] * i
        next_row[0] = _overflow(row[0])
        next_row[-1] = _overflow(row[-1])
        for j in range(1, i - 1):
            next_row[j] = _overflow(row[j - 1]) + _overflow(row[j])
        row = next_row
    return min(row[query_glass - 1], 1)
