---
title: "Structured records: plain class vs __slots__ vs dataclass vs namedtuple vs attrs vs pydantic"
number: 2
objectives:
  - name the memory model of each record option and its cost per instance
  - choose the right record type for boundary validation vs internal invariants
  - explain why slots and fixed layouts matter more at scale than in demos
---

# Structured records: plain class vs `__slots__` vs dataclass vs namedtuple vs attrs vs pydantic

*Decision point:* **DP-PY-3**.

## Hook

Your service holds 50 million records in memory, each with three fixed fields.
Someone asks how much RAM that is. You write the obvious thing:

```python
class Point:
    def __init__(self, x, y, z):
        self.x = x
        self.y = y
        self.z = z
```

Each instance carries a `__dict__` for its attributes. That dict is the cost
center: it is a whole hash table per object, created just to hold three names.
Multiply by 50 million and the "small overhead" is the product.

## The ways

**Plain class** - dict-backed, maximally flexible:

```python
class Point:
    def __init__(self, x, y, z):
        self.x = x
        self.y = y
        self.z = z
```

**`__slots__`** - fixed attributes, no per-instance dict:

```python
class Point:
    __slots__ = ("x", "y", "z")

    def __init__(self, x, y, z):
        self.x = x
        self.y = y
        self.z = z
```

**dataclass** - the class written for you (can be slotted):

```python
from dataclasses import dataclass

@dataclass(frozen=True, slots=True)
class Point:
    x: float
    y: float
    z: float
```

**namedtuple** - tuple-backed, immutable, positional:

```python
from collections import namedtuple

Point = namedtuple("Point", ["x", "y", "z"])
```

**attrs** - dataclass-like with more muscle (validators, slots by default in
modern usage):

```python
import attrs

@attrs.frozen
class Point:
    x: float
    y: float
    z: float
```

**pydantic** - parsing and validation at the boundary:

```python
from pydantic import BaseModel

class Point(BaseModel):
    x: float
    y: float
    z: float
```

## Why they differ

The differences are all about *where the attribute table lives* and *when it
is checked*:

- A dict-backed instance pays a hash table per object and lets you attach
  anything, anywhere - flexibility you usually do not want for a record.
- `__slots__` replaces the dict with fixed storage at fixed offsets. The
  measured effect across real objects is roughly **40-60% less memory per
  instance** (case PY-04), and attribute access is a little faster too.
- `namedtuple` backs the record with a plain tuple: tiny, immutable, and
  indexable, but no optional fields and no validation.
- `dataclass`/`attrs` are generators of the class boilerplate; slots are
  opt-in (`slots=True`), frozenness too. attrs adds validators and converters.
- `pydantic` type-checks and coerces at construction time. That costs
  CPU per instance, which is exactly the point at a boundary and exactly
  the wrong trade for an internal hot loop.

Per-instance size, schematically (PY-04's measured range):

![Memory per record instance: the dict-backed class pays for a per-object hash table; slots and tuple-backed records do not. The 40-60% range is the measured result from case PY-04.](assets/fig-02-record-memory.svg)

## Decision rule

- Internal record, many instances, fixed fields → `__slots__`
  (hand-written or `@dataclass(slots=True)`).
- Immutable row-like value → `namedtuple` or frozen dataclass.
- Needs validation because it *comes from outside* (a request, a file, a
  queue message) → pydantic at the boundary.
- Internal hot path → never pay boundary-validation cost per instance;
  validate once where data enters, store slotted records inside.

## From the field

- **PY-04**: `__slots__` measured at roughly 40-60% memory reduction per
  instance across object shapes - the same lesson Cloudflare learned at DNS
  scale (**RS-02**): when you hold billions of records, the per-entry
  constant *is* the architecture.
- **PY-02**: Dropbox's speedup came from treating one hot function as a
  measurable object, not from a new framework; record layout is the same
  discipline applied to data instead of code.
- **RS-02**: the 1.1.1.1 DNS cache saved ~100 TB of memory by counting the
  bytes per entry; a Python dict-backed class is that same entry tax.

## Checks

1. Estimate the per-instance cost of a dict-backed class with 3 attributes
   versus a slotted one. Which parts of the dict are pure overhead for a
   fixed record?
2. Your API accepts user JSON. Where does pydantic belong in the request
   path, and where does it not?
3. You convert 50M dict-backed instances to `namedtuple`. What behavior
   changes beyond memory? (Hint: immutability and indexing.)
4. A teammate proposes `pydantic` models as internal cache entries. Argue
   for or against using case RS-02's reasoning.
