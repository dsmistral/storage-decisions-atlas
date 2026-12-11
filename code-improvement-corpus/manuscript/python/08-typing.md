---
title: "Typing: none vs hints vs the strictness ladder"
number: 8
objectives:
  - order the typing ladder and know which rung buys what
  - separate statically checked types from runtime-enforced validation
  - run an adoption program that survives contact with a real codebase
---

# Typing: none vs hints vs the strictness ladder

*Decision point:* **DP-PY-12**.

## Hook

You refactor a function's return shape. Every call site updates, the tests
pass, the deploy goes out, and three weeks later a job fails at 2am on an
attribute that no longer exists. In an untyped codebase that signal arrives
only at runtime, and only on the paths that happen to run. The same change
in a type-checked codebase is a red squiggle before you save the file.

The argument "types are ceremony" and the argument "strict everything now"
are both wrong, and the ecosystem's own measurements show what actually
works.

## The ways

**No annotations** - duck typing, errors at runtime:

```python
def get_user(id):
    return db.query(id)          # shape known only by reading the query
```

**Hints on boundaries** - annotate what callers depend on:

```python
def get_user(id: int) -> User | None:
    return db.query(id)
```

**Full annotations + mypy** - the whole module checked:

```python
def total(prices: list[Decimal]) -> Decimal:
    return sum(prices, start=Decimal(0))     # mypy checks every path
```

**The strictness ladder** - strictness raised gradually, module by module:

```ini
# per-module settings: new code strict, legacy code climbing
[mypy-myapp.new_module]
disallow_untyped_defs = True
```

**Runtime-enforced types (Pydantic)** - validation on actual data:

```python
class OrderIn(BaseModel):
    sku: str
    qty: int = Field(gt=0)

OrderIn.model_validate(raw_json)     # raises on real bad data
```

**`typing.Protocol`** - structural contracts without inheritance
(DP-PY-6's chapter covers this in depth):

```python
class Closable(Protocol):
    def close(self) -> None: ...
```

## Why they differ

**Static hints and runtime validation are different instruments.** A type
hint is checked by a tool against the code as written: mypy, pyright, or
Pyrefly read your source and ask "can this call fail this way?" It catches
shape errors before they run, but it cannot see the bytes coming over the
network. Pydantic is the opposite: it validates the actual data at the
boundary where it enters your program. You want both, at different places:
static types for the code you wrote, runtime validation for the data you
did not.

**Why boundaries first.** Annotating one public function buys static
checking at every place that calls it, forever:

$$ \text{benefit of one annotation} \sim k_{\text{call sites}}, \qquad \text{cost} \sim 1. $${#eq-annotation-leverage}

Private helpers with one caller can wait; the shared seams cannot. This is
also why boundary annotations are where the runtime checks belong: the
outside world does not read your hints.

**Adoption is a program, not a flag.** Dropbox type-checked 4 million
lines gradually, module by module, with migration tooling and enforced
conventions (case PY-05); the point of the program was not style, it was
making a huge codebase safely changeable, and the payoff arrives as bugs
surfacing at check time instead of runtime. The community's measured
behavior (case PY-14, 1,000+ developers ten years after PEP 484) matches:
88% use types always or often, mypy is the most used checker (67%, Pyright
38%), and the stated drivers are better IDE support (59%), preventing bugs
(49.8%), and documentation (49.2%). Notably, adoption stays high even
without CI enforcement. What drags on people: checker latency and
cross-checker inconsistency.

**Which is why checker speed is a first-order design factor, not a
nicety.** Meta rebuilt Pyre in Rust as Pyrefly and measured 1.8 million
lines per second on large codebases (case PY-13), exactly to move type
feedback from CI-time to keystroke-time. When the checker is slow, types
become a gate people resent; when it is fast, they become the inner loop
that makes the rest of the ladder worth climbing.

![Types live in two lanes: static checkers (mypy, pyright, Pyrefly) verify the code as written before it runs, while runtime validators (Pydantic) verify the actual data where it enters from outside; the two lanes meet at your module's public boundaries.](assets/fig-08-two-lanes.svg)

## Decision rule

- Annotate **public boundaries first** (eq. @eq-annotation-leverage): one
  hint buys checking at every call site.
- Raise strictness **gradually, module by module**; that is the path the
  largest typed Python codebase actually took (PY-05).
- Use hints for what you wrote, **Pydantic (runtime) for what arrives**
  from users, queues, or the network; 62% of surveyed developers already
  run types at runtime this way (PY-14).
- Treat **checker latency as an adoption blocker**, not an annoyance
  (PY-13, PY-14): if round-trips are slow, fix the tooling before mandating
  more annotations.
- For polymorphism seams, reach for `Protocol` before ABCs (DP-PY-6).

## From the field

- **PY-05**: 4 million lines type-checked gradually at Dropbox: the
  strictness ladder is a proven adoption program, not a theory.
- **PY-13**: Pyrefly's Rust rebuild checks 1.8M lines/s; checker speed is
  what converts annotations from a CI gate into an IDE tool.
- **PY-14**: the community measured: 88% adoption, mypy 67%, Pydantic 62%,
  drivers IDE/bugs/docs, friction latency and inconsistency.
- **PY-15** (chapter 02): Pydantic v2's Rust core made the runtime lane 5x
  faster; the two lanes keep getting cheaper.

## Checks

1. A teammate proposes `mypy --strict` on a 500k-line legacy repo next
   sprint. Using PY-05's program and eq. @eq-annotation-leverage, what do
   you propose instead?
2. An API endpoint validates input with type hints alone. Which lane is
   missing, and what does that lane catch that the static one cannot?
3. Why does PY-14's friction list (latency, inconsistency) matter more for
   adoption than the absence of CI enforcement?
4. Your dataclass has 40 fields, all annotated, and still accepts garbage
   from the queue. Which single change fixes it, and why do hints not?
