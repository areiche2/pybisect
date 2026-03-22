# pybisect

A bisection algorithm library for monotone functions over real and integer domains.

## Overview

`pybisect` provides high-level search functions for common tasks—finding roots, locating values in sorted sequences, and finding neighbors—built on top of bisection primitives.

All results are returned as `BisectionResult(x, fx)` pairs holding the input and its function value.

## What is a monotone function?

A function is **ascending** if `f(x) <= f(y)` whenever `x < y`, and **descending** if `f(x) >= f(y)` whenever `x < y`. **Strictly** ascending or descending means the `<=` or `>=` can be replaced with `<` or `>`.

Examples: `math.sqrt`, `math.exp`, sorted lists/arrays, cumulative sums, monotone database columns.

Direction reversals will produce incorrect results. Completely flat functions (where `f(a) == f(b)`) raise `ValueError` or return `None`. Interior plateaus are handled correctly.

## Installation

```bash
pip install pybisect
```

## High-level API (`import pybisect`)

The top-level module offers six ready-to-use functions that return `None` when no result exists.

### Continuous (real-valued) functions

```python
import math
import pybisect

# The smallest x in [0, 100] where f(x) >= 5.0, within tolerance 1e-9
result = pybisect.find_first_root(f=math.sqrt, a=0, b=100, target=5.0, tol=1e-9)
# result.x ≈ 25.0,  result.fx ≈ 5.0

# The largest x in [0, 100] where f(x) <= 5.0
result = pybisect.find_last_root(f=math.sqrt, a=0, b=100, target=5.0, tol=1e-9)
```

| Function | Returns | Description |
|---|---|---|
| `find_first_root(f, a, b, target, tol)` | `BisectionResult \| None` | Leftmost `x` where `f(x) ≈ target` |
| `find_last_root(f, a, b, target, tol)` | `BisectionResult \| None` | Rightmost `x` where `f(x) ≈ target` |

Both functions work with **ascending and descending** monotone functions — direction is detected automatically from `f(a)` and `f(b)`.

`tol` must be a finite positive number. `a < b` is required. Returns `None` if the target is out of range or if `f` is constant over `[a, b]`. Returns immediately with `BisectionResult(x=a, fx=f(a))` if `f(a) == target`.

### Integer (sequence) functions

These treat the input as a monotone sequence indexed by integers. They are exact—no tolerance parameter is needed.

You can pass either a **callable** `f(i)` or a **sequence** (list, tuple, etc.) directly. When a sequence is passed, it is indexed with `__getitem__` internally.

The input must be **strictly monotone** over `[a, b]`. Passing a flat or non-monotone sequence raises `ValueError`.

When `f` is a **sequence**, `a` and `b` may be `None`; they default to `0` and `len(f) - 1` respectively. When `f` is a **callable**, `a` and `b` must be provided — `None` raises `ValueError`.

```python
import pybisect

data = [1, 3, 3, 3, 7, 9]

# Pass the list directly with explicit bounds
pybisect.sequence_find_first(data, a=0, b=5, target=3)   # 1
pybisect.sequence_find_last(data, a=0, b=5, target=3)    # 3
pybisect.sequence_predecessor(data, a=0, b=5, target=3)  # BisectionResult(x=0, fx=1)
pybisect.sequence_successor(data, a=0, b=5, target=3)    # BisectionResult(x=4, fx=7)

# Or omit a and b to search the whole sequence
pybisect.sequence_find_first(data, None, None, target=3)   # 1
pybisect.sequence_find_last(data, None, None, target=3)    # 3
pybisect.sequence_predecessor(data, None, None, target=3)  # BisectionResult(x=0, fx=1)
pybisect.sequence_successor(data, None, None, target=3)    # BisectionResult(x=4, fx=7)

# Or pass a callable (a and b required)
import pybisect
f = lambda i: data[i]
pybisect.sequence_find_first(f, a=0, b=5, target=3)      # 1
```

| Function | Returns | Description |
|---|---|---|
| `sequence_find_first(f, a, b, target)` | `int \| None` | Minimum index in `[a, b]` where `f(i) == target`. `a`/`b` may be `None` when `f` is a sequence. |
| `sequence_find_last(f, a, b, target)` | `int \| None` | Maximum index in `[a, b]` where `f(i) == target`. `a`/`b` may be `None` when `f` is a sequence. |
| `sequence_predecessor(f, a, b, target)` | `BisectionResult \| None` | Element at the largest index strictly before target's position. `a`/`b` may be `None` when `f` is a sequence. |
| `sequence_successor(f, a, b, target)` | `BisectionResult \| None` | Element at the smallest index strictly after target's position. `a`/`b` may be `None` when `f` is a sequence. |

**Predecessor** and **successor** are defined purely by index position — not by value:

- The **predecessor** is the element at the **highest index in `[a, b]` that is strictly less than target's position**. It is `None` if target's position is at or before index `a` (no room in `[a, b]` for a smaller-index element).
- The **successor** is the element at the **lowest index in `[a, b]` that is strictly greater than target's position**. It is `None` if target's position is at or after index `b` (no room in `[a, b]` for a larger-index element).

As a consequence of the sequence's monotonicity:
- For ascending sequences: predecessor has `f(i) < target`, successor has `f(i) > target`
- For descending sequences: predecessor has `f(i) > target`, successor has `f(i) < target`

Passing a flat or non-monotone sequence raises `ValueError`.

## Low-level API

For direct control over the bisection loop, import the primitive modules.

### Naming conventions

The `_left` / `_right` suffix follows the same convention as Python's `bisect` module: it controls where the result lands relative to a run of equal values.

- **`bisect_left`** — result is the **leftmost** valid position (before equal elements)
- **`bisect_right`** — result is the **rightmost** valid position (after equal elements)

The strict inequality in the bracketing invariant always falls on the **`a`-side** (left endpoint):

| | Ascending | Descending (`_desc`) |
|---|---|---|
| `bisect_left` | `f(a) < target <= f(b)` | `f(a) > target >= f(b)` |
| `bisect_right` | `f(a) <= target < f(b)` | `f(a) >= target > f(b)` |

Unlike the high-level API, the low-level functions do **not** detect direction. You must choose the correct function for your function's known direction: `bisect_left` / `bisect_right` for ascending, `bisect_left_desc` / `bisect_right_desc` for descending. Passing the wrong variant will raise `ValueError` when the bracketing invariant is checked on entry.

### `pybisect.real` — continuous bisection

```python
import pybisect.real

# Ascending. Returns (midpoint, left_bracket, right_bracket) as BisectionResult triples.
midpoint, left, right = pybisect.real.bisect_left(f, a, b, target, tol)   # f(a) < target <= f(b)
midpoint, left, right = pybisect.real.bisect_right(f, a, b, target, tol)  # f(a) <= target < f(b)

# Descending.
midpoint, left, right = pybisect.real.bisect_left_desc(f, a, b, target, tol)   # f(a) > target >= f(b)
midpoint, left, right = pybisect.real.bisect_right_desc(f, a, b, target, tol)  # f(a) >= target > f(b)
```

All four functions converge when `b - a <= tol` and return three `BisectionResult` values: the current midpoint estimate and the two bracket endpoints.

### `pybisect.integral` — integer bisection

```python
import pybisect.integral

# Ascending. Returns (left, right) where right.x - left.x == 1.
left, right = pybisect.integral.bisect_left(f, a, b, target)   # f(a) < target <= f(b)
left, right = pybisect.integral.bisect_right(f, a, b, target)  # f(a) <= target < f(b)

# Descending.
left, right = pybisect.integral.bisect_left_desc(f, a, b, target)   # f(a) > target >= f(b)
left, right = pybisect.integral.bisect_right_desc(f, a, b, target)  # f(a) >= target > f(b)
```

Convergence is exact: the loop runs until the bracket is a single step wide (`b - a == 1`). Both endpoints are always evaluated — `f(a)` and `f(b)` are called on entry regardless of the initial bracket width. `b > a` is required.

### Bracketing invariants

| Function | Required on entry | Converges to |
|---|---|---|
| `bisect_left` | `f(a) < target <= f(b)` | `f(left) < target <= f(right)` |
| `bisect_right` | `f(a) <= target < f(b)` | `f(left) <= target < f(right)` |
| `bisect_left_desc` | `f(a) > target >= f(b)` | `f(left) > target >= f(right)` |
| `bisect_right_desc` | `f(a) >= target > f(b)` | `f(left) >= target > f(right)` |

All four raise `ValueError` if the invariant is not satisfied.

### `ConvergenceError`

All low-level functions raise `pybisect.ConvergenceError` if the loop exhausts `max_iter` iterations without converging. The exception carries two attributes:

- `max_iter` — the limit that was reached
- `bracket_width` — the bracket width at failure (`float` for `real`, `None` for `integral` which always converges exactly)

```python
import pybisect.real

try:
    pybisect.real.bisect_left(f, a, b, target, tol=1e-15, max_iter=10)
except pybisect.ConvergenceError as e:
    print(e.max_iter)       # 10
    print(e.bracket_width)  # remaining bracket width
```
