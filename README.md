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

`tol` must be a finite positive number. `a < b` is required. Returns `None` if the target is out of range or if `f` is constant over `[a, b]`. Returns immediately with `BisectionResult(x=a, fx=f(a))` if `f(a) == target`.

### Integer (sequence) functions

These treat the input as a monotone sequence indexed by integers. They are exact—no tolerance parameter is needed.

You can pass either a **callable** `f(i)` or a **sequence** (list, tuple, etc.) directly. When a sequence is passed, it is indexed with `__getitem__` internally.

The input must be **strictly monotone** over `[a, b]`. Passing a flat or non-monotone sequence raises `ValueError`.

```python
import pybisect

data = [1, 3, 3, 3, 7, 9]

# Pass the list directly
pybisect.sequence_find_first(data, a=0, b=5, target=3)   # 1
pybisect.sequence_find_last(data, a=0, b=5, target=3)    # 3
pybisect.sequence_predecessor(data, a=0, b=5, target=3)  # BisectionResult(x=0, fx=1)
pybisect.sequence_successor(data, a=0, b=5, target=3)    # BisectionResult(x=4, fx=7)

# Or pass a callable
f = lambda i: data[i]
pybisect.sequence_find_first(f, a=0, b=5, target=3)      # 1
```

| Function | Returns | Description |
|---|---|---|
| `sequence_find_first(f, a, b, target)` | `int \| None` | Minimum index in `[a, b]` where `f(i) == target` |
| `sequence_find_last(f, a, b, target)` | `int \| None` | Maximum index in `[a, b]` where `f(i) == target` |
| `sequence_predecessor(f, a, b, target)` | `BisectionResult \| None` | Element at the largest index strictly before target's position |
| `sequence_successor(f, a, b, target)` | `BisectionResult \| None` | Element at the smallest index strictly after target's position |

**Predecessor** and **successor** are defined purely by index position — not by value:

- The **predecessor** is the element at the **highest index in `[a, b]` that is strictly less than target's position**. It is `None` if target's position is at or before index `a` (no room in `[a, b]` for a smaller-index element).
- The **successor** is the element at the **lowest index in `[a, b]` that is strictly greater than target's position**. It is `None` if target's position is at or after index `b` (no room in `[a, b]` for a larger-index element).

As a consequence of the sequence's monotonicity:
- For ascending sequences: predecessor has `f(i) < target`, successor has `f(i) > target`
- For descending sequences: predecessor has `f(i) > target`, successor has `f(i) < target`

Passing a flat or non-monotone sequence raises `ValueError`.

## Low-level API

For direct control over the bisection loop, import the primitive modules.

The low-level primitives require a **monotone ascending** function — the bracketing invariants encode this directly. To use them with a descending function, reflect the domain: pass `f=lambda x: g(-x), a=-b, b=-a`.

### `pybisect.real` — continuous bisection

```python
from pybisect import real

# Returns (midpoint, left_bracket, right_bracket) as BisectionResult triples.
# Invariant: f(a) < target <= f(b)
midpoint, left, right = real.bisect_left(f, a, b, target, tol)

# Invariant: f(a) <= target < f(b)
midpoint, left, right = real.bisect_right(f, a, b, target, tol)
```

Both functions converge when `b - a <= tol` and return three `BisectionResult` values: the current midpoint estimate and the two bracket endpoints.

### `pybisect.integral` — integer bisection

```python
from pybisect import integral

# Returns (left, right) where right.x - left.x == 1.
# Invariant: f(a) < target <= f(b)
left, right = integral.bisect_left(f, a, b, target)

# Invariant: f(a) <= target < f(b)
left, right = integral.bisect_right(f, a, b, target)
```

Convergence is exact: the loop runs until the bracket is a single step wide (`b - a == 1`). Both endpoints are always evaluated — `f(a)` and `f(b)` are called on entry regardless of the initial bracket width. `b > a` is required.

### Bracketing invariants

| Function | Required on entry |
|---|---|
| `bisect_left` | `b > a` and `f(a) < target <= f(b)` |
| `bisect_right` | `b > a` and `f(a) <= target < f(b)` |

Both raise `ValueError` if the invariant is not satisfied.
