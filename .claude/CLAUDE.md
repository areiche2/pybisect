# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Commands

```bash
# Run everything (format check, lint, type check, tests on py39–py313)
tox

# Run a specific tox env
tox -e format   # ruff format --check
tox -e lint     # ruff check
tox -e mypy     # mypy src/
tox -e py311    # pytest on Python 3.11

# Pass args through to pytest
tox -e py311 -- test/real/test_bisect_left.py::test_bisect_left_basic -v

# One-time dev setup: editable install so pytest picks up source changes immediately.
# Re-run if uv sync resets it (check with: uv pip show pybisect | grep Editable).
uv pip install -e .

# Run tools directly (without tox)
uv run pytest
uv run pytest test/real/
uv run pytest test/integer/
uv run pytest test/real/test_bisect_left.py::test_bisect_left_basic
uv run ruff check .
uv run ruff format .
uv run mypy src/
```

## Test layout

Tests mirror the source modules and live in two subdirectories:

- `test/real/` — tests for `real.py` primitives and recipe functions (`test_bisect_left.py`, `test_bisect_right.py`, `test_bisect_left_desc.py`, `test_bisect_right_desc.py`, `test_root_finding.py`)
- `test/integer/` — tests for `integral.py` primitives and integer sequence recipes (`test_bisect_left_desc.py`, `test_bisect_right_desc.py`, `test_list_find.py`, `test_sequence_bracket.py`)

## Architecture

`pybisect` is a bisection algorithm library with two domains: real-valued (continuous) and integer.

**`bisection_result.BisectionResult[X]`** — frozen generic dataclass `(x: X, fx: float)`. `X` is `float` for real-domain functions and `int` for integer-domain functions.

**`real.py`** — bisection on continuous functions (all return `(midpoint, left_bracket, right_bracket)` as a 3-tuple of `BisectionResult[float]`):
- `bisect_left(f, a, b, target, tol, max_iter)`: requires `f(a) < target <= f(b)`. Converges to leftmost x where `f(x) >= target`.
- `bisect_right(f, a, b, target, tol, max_iter)`: requires `f(a) <= target < f(b)`. Converges to rightmost x where `f(x) <= target`.
- `bisect_left_desc(f, a, b, target, tol, max_iter)`: requires `f(a) > target >= f(b)`. Descending mirror of `bisect_left`.
- `bisect_right_desc(f, a, b, target, tol, max_iter)`: requires `f(a) >= target > f(b)`. Descending mirror of `bisect_right`.
- All four validate `tol` (`0 < tol < inf`) before calling `f` and raise `ConvergenceError` if `max_iter` is exceeded.

**`integral.py`** — bisection on integer domains (no `tol`; convergence is exact; all return 2-tuple `(left, right)` of `BisectionResult[int]` where `right.x - left.x == 1`):
- `bisect_left(f, a, b, target, max_iter)`: requires `b > a` and `f(a) < target <= f(b)`.
- `bisect_right(f, a, b, target, max_iter)`: requires `b > a` and `f(a) <= target < f(b)`.
- `bisect_left_desc(f, a, b, target, max_iter)`: requires `b > a` and `f(a) > target >= f(b)`. Descending mirror of `bisect_left`.
- `bisect_right_desc(f, a, b, target, max_iter)`: requires `b > a` and `f(a) >= target > f(b)`. Descending mirror of `bisect_right`.
- All four accept `b - a == 1`; the loop is skipped and endpoints returned directly.

**`__init__.py`** — public recipes built on the primitives above:

| Function | Description |
|---|---|
| `find_first_root(f, a, b, target, tol)` | Minimum `x` where `f(x) ≈ target`. Validates `tol` and `a < b` first. |
| `find_last_root(f, a, b, target, tol)` | Maximum `x` where `f(x) ≈ target`. Delegates to `find_first_root` via `f(-x)`. |
| `sequence_find_first(f, a, b, target)` | Minimum index in `[a,b]` where `f(i) == target`, or `None`. |
| `sequence_find_last(f, a, b, target)` | Maximum index. Delegates to `sequence_find_first` via `f(-j)`. |
| `sequence_predecessor(f, a, b, target)` | `BisectionResult` at the index just before target's position, or `None`. |
| `sequence_successor(f, a, b, target)` | `BisectionResult` at the index just after target's position, or `None`. |

All recipe functions handle both ascending and descending monotone sequences. Descending functions use the `_desc` primitives directly — no domain reflection.

### Bisection invariants

The strict inequality always falls on the **a-side** (left endpoint). `_left` lands before equal elements; `_right` lands after.

| Function | Bracketing invariant | Converges to |
|---|---|---|
| `bisect_left` | `f(a) < target <= f(b)` | `f(left) < target <= f(right)` |
| `bisect_right` | `f(a) <= target < f(b)` | `f(left) <= target < f(right)` |
| `bisect_left_desc` | `f(a) > target >= f(b)` | `f(left) > target >= f(right)` |
| `bisect_right_desc` | `f(a) >= target > f(b)` | `f(left) >= target > f(right)` |

### `sequence_predecessor` / `sequence_successor` call pattern

| | ascending | descending |
|---|---|---|
| `sequence_predecessor` | `bisect_left` → left bracket | `bisect_left_desc` → left bracket |
| `sequence_successor` | `bisect_right` → right bracket | `bisect_right_desc` → right bracket |

For descending sequences, `sequence_predecessor` has `f(i) > target` and `sequence_successor` has `f(i) < target`.

`E731` (lambda assignment) is suppressed in `test/` via `[tool.ruff.lint.per-file-ignores]` in `pyproject.toml`.

## Import style

Every imported identifier must be traceable to its module at the call site. Use `import x` or `import x.y as y` — never `from x import f`.

```python
# correct
import pybisect
import pybisect.real as real

pybisect.find_first_root(...)
real.bisect_left(...)

# wrong
from pybisect import find_first_root
from pybisect import real
find_first_root(...)   # origin unclear at call site
```

This applies to all example code in the README, docstrings, and documentation.
