# pybisect

A bisection algorithm library for monotone functions over real and integer domains.

## Installation

```bash
pip install pybisect
```

## Quick start

```python
import math
import pybisect

# Find the smallest x in [0, 100] where sqrt(x) ≈ 5.0
pybisect.find_first_root(f=math.sqrt, a=0, b=100, target=5.0, tol=1e-9)
# BisectionResult(x=25.0, fx=5.0)

# Search a sorted list for the first index where value == 3
pybisect.sequence_find_first([1, 3, 3, 3, 7, 9], target=3)
# 1
```

All results are returned as `BisectionResult(x, fx)` pairs holding the input and its function value. Functions return `None` when no result exists.

## High-level API

### Root finding (continuous)

Find where a monotone function crosses a target value. Direction (ascending/descending) is detected automatically.

```python
import math
import pybisect

pybisect.find_first_root(f=math.sqrt, a=0, b=100, target=5.0, tol=1e-9)  # leftmost crossing
pybisect.find_last_root(f=math.sqrt, a=0, b=100, target=5.0, tol=1e-9)   # rightmost crossing
```

| Function | Returns | Description |
|---|---|---|
| `find_first_root(f, a, b, target, tol)` | `BisectionResult \| None` | Leftmost `x` where `f(x) ≈ target` |
| `find_last_root(f, a, b, target, tol)` | `BisectionResult \| None` | Rightmost `x` where `f(x) ≈ target` |

- `tol` must be a finite positive number. `a < b` is required.
- Returns `None` if target is out of range or `f` is constant over `[a, b]`.

### Sequence search (integer)

Search a strictly monotone integer-indexed sequence. No tolerance parameter — convergence is exact.

Accepts a **callable** `f(i)` or a **sequence** (list, tuple, etc.) directly. When `f` is a sequence, `a` and `b` default to `0` and `len(f) - 1` if `None`. When `f` is a callable, `a` and `b` are required.

```python
import pybisect

data = [1, 3, 3, 3, 7, 9]

pybisect.sequence_find_first(data, None, None, target=3)   # 1
pybisect.sequence_find_last(data, None, None, target=3)     # 3
pybisect.sequence_predecessor(data, None, None, target=3)   # BisectionResult(x=0, fx=1)
pybisect.sequence_successor(data, None, None, target=3)     # BisectionResult(x=4, fx=7)
```

| Function | Returns | Description |
|---|---|---|
| `sequence_find_first(f, a, b, target)` | `int \| None` | Minimum index where `f(i) == target` |
| `sequence_find_last(f, a, b, target)` | `int \| None` | Maximum index where `f(i) == target` |
| `sequence_predecessor(f, a, b, target)` | `BisectionResult \| None` | Element at the largest index strictly before target's position |
| `sequence_successor(f, a, b, target)` | `BisectionResult \| None` | Element at the smallest index strictly after target's position |

#### Predecessor and successor

Target does **not** need to exist in the sequence:

- If target **is** in the sequence, the **predecessor** is the element immediately before it and the **successor** is the element immediately after it.
- If target is **not** in the sequence, the predecessor and successor are the elements on either side of where target would be inserted.

Returns `None` when no such element exists — predecessor is `None` if every element is at or past target, successor is `None` if every element is at or before target.

As a consequence of monotonicity:
- Ascending: predecessor has `f(i) < target`, successor has `f(i) > target`
- Descending: predecessor has `f(i) > target`, successor has `f(i) < target`

Passing a flat or non-monotone sequence raises `ValueError`.

## Low-level API

For direct control over the bisection loop, import the primitive modules.

### Naming conventions

The `_left` / `_right` suffix follows Python's `bisect` module: it controls where the result lands relative to a run of equal values.

- **`bisect_left`** — leftmost valid position (before equal elements)
- **`bisect_right`** — rightmost valid position (after equal elements)

The strict inequality always falls on the **`a`-side** (left endpoint). You must choose the correct function for your function's direction — passing the wrong variant raises `ValueError`.

### `pybisect.real` — continuous bisection

Returns `(midpoint, left_bracket, right_bracket)` as a triple of `BisectionResult`. Converges when `b - a <= tol`.

```python
import pybisect.real as real

midpoint, left, right = real.bisect_left(f, a, b, target, tol)        # f(a) < target <= f(b)
midpoint, left, right = real.bisect_right(f, a, b, target, tol)       # f(a) <= target < f(b)
midpoint, left, right = real.bisect_left_desc(f, a, b, target, tol)   # f(a) > target >= f(b)
midpoint, left, right = real.bisect_right_desc(f, a, b, target, tol)  # f(a) >= target > f(b)
```

### `pybisect.integral` — integer bisection

Returns `(left, right)` where `right.x - left.x == 1`. Convergence is exact. `b > a` is required.

```python
import pybisect.integral as integral

left, right = integral.bisect_left(f, a, b, target)        # f(a) < target <= f(b)
left, right = integral.bisect_right(f, a, b, target)       # f(a) <= target < f(b)
left, right = integral.bisect_left_desc(f, a, b, target)   # f(a) > target >= f(b)
left, right = integral.bisect_right_desc(f, a, b, target)  # f(a) >= target > f(b)
```

### Bracketing invariants

| Function | Required on entry | Converges to |
|---|---|---|
| `bisect_left` | `f(a) < target <= f(b)` | `f(left) < target <= f(right)` |
| `bisect_right` | `f(a) <= target < f(b)` | `f(left) <= target < f(right)` |
| `bisect_left_desc` | `f(a) > target >= f(b)` | `f(left) > target >= f(right)` |
| `bisect_right_desc` | `f(a) >= target > f(b)` | `f(left) >= target > f(right)` |

### `ConvergenceError`

Raised when `max_iter` is exhausted. Carries `max_iter` and `bracket_width` attributes (`bracket_width` is `None` for `integral` which always converges exactly).

```python
import pybisect
import pybisect.real as real

try:
    real.bisect_left(f, a, b, target, tol=1e-15, max_iter=10)
except pybisect.ConvergenceError as e:
    print(e.max_iter)       # 10
    print(e.bracket_width)  # remaining bracket width
```
