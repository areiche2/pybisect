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
uv run pytest test/real/test_bisect_left.py
uv run pytest test/real/test_bisect_left.py::test_bisect_left_basic
uv run ruff check .
uv run ruff format .
uv run mypy src/
```

## Architecture

`pybisect` is a bisection algorithm library with two domains: real-valued (continuous) and integer.

**`bisection_result.BisectionResult[X]`** — frozen generic dataclass `(x: X, fx: float)`. `X` is `float` for real-domain functions and `int` for integer-domain functions.

**`real.py`** — bisection on continuous functions:
- `bisect_left(f, a, b, target, tol, max_iter)`: requires `f(a) < target <= f(b)`. Returns `(midpoint, left_bracket, right_bracket)` as a 3-tuple of `BisectionResult[float]`. Converges to the leftmost x where `f(x) >= target`.
- `bisect_right(f, a, b, target, tol, max_iter)`: requires `f(a) <= target < f(b)`. Symmetric; converges to the rightmost x where `f(x) <= target`.
- Both validate `tol` (`0 < tol < inf`) before calling `f`. Both raise `RuntimeError` if `max_iter` is exceeded.

**`integral.py`** — bisection on integer domains (no `tol`; convergence is exact):
- `bisect_left(f, a, b, target, max_iter)`: requires `b > a` and `f(a) < target <= f(b)`. Returns 2-tuple `(left, right)` of `BisectionResult[int]` where `right.x - left.x == 1`.
- `bisect_right(f, a, b, target, max_iter)`: requires `b > a` and `f(a) <= target < f(b)`. Returns same 2-tuple shape.
- Both accept `b - a == 1`; the loop is simply skipped and the endpoints are returned directly. Both raise `RuntimeError` if `max_iter` is exceeded.

**`__init__.py`** — public recipes built on the primitives above:

| Function | Description |
|---|---|
| `find_first_root(f, a, b, target, tol)` | Minimum `x` where `f(x) ≈ target`. Validates `tol` and `a < b` first. |
| `find_last_root(f, a, b, target, tol)` | Maximum `x` where `f(x) ≈ target`. Delegates to `find_first_root` via `f(-x)`. |
| `sequence_find_first(f, a, b, target)` | Minimum index in `[a,b]` where `f(i) == target`, or `None`. |
| `sequence_find_last(f, a, b, target)` | Maximum index. Delegates to `sequence_find_first` via `f(-j)`. |
| `sequence_predecessor(f, a, b, target)` | `BisectionResult` at the index just before target's position, or `None`. |
| `sequence_successor(f, a, b, target)` | `BisectionResult` at the index just after target's position, or `None`. |

All recipe functions handle both ascending and descending monotone sequences. Descending functions are handled by reflecting the index domain via `g(j) = f(-j)`, which converts a descending sequence to ascending without negating values. The result index is negated on the way back. This is preferred over `-f(x)` because the latter changes value semantics.

### Bisection invariants

| Function | Bracketing invariant | Semantics |
|---|---|---|
| `bisect_left` | `f(a) < target <= f(b)` | leftmost crossing |
| `bisect_right` | `f(a) <= target < f(b)` | rightmost crossing |

### `sequence_predecessor` / `sequence_successor` call pattern

The bisect call used depends on both function and sequence direction:

| | ascending | descending |
|---|---|---|
| `sequence_predecessor` | `bisect_left` → left bracket | `bisect_right(g)` → right bracket, negate x |
| `sequence_successor` | `bisect_right` → right bracket | `bisect_left(g)` → left bracket, negate x |

Descending calls are swapped relative to ascending because index inversion reverses which bracket is the lower-/higher-index side. For descending sequences, `sequence_predecessor` has `f(i) > target` and `sequence_successor` has `f(i) < target`.

`E731` (lambda assignment) is suppressed in `test/` via `[tool.ruff.lint.per-file-ignores]` in `pyproject.toml`.
