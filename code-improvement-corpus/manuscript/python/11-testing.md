---
title: "Testing: unittest vs pytest styles vs property-based"
number: 11
objectives:
  - explain why a green 3,848-test suite can still ship a silent failure
  - state what property-based tests search that example tests cannot
  - set a coverage bar and a fuzzing policy appropriate to the risk
---

# Testing: unittest vs pytest styles vs property-based

*Decision point:* **DP-PY-11**.

## Hook

A full test suite runs before every release: 3,848 tests, zero failures
(case PY-18). And not one of them touched the release code. A daily
hour-long "busy" shipped in that gap. Tests are not a volume; they are a
claim about which paths you have pinned down. This chapter is about what
the different testing styles actually pin down, and where each one fails.

## The ways

**unittest** - the standard library's xUnit:

```python
class TestParser(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(parse(""), [])
```

**pytest** - plain asserts, fixtures, parametrize:

```python
import pytest

@pytest.mark.parametrize("raw, want", [("", []), ("a", ["a"])])
def test_parse(raw, want):
    assert parse(raw) == want

@pytest.fixture
def store():
    s = Store()
    yield s
    s.close()          # teardown, even on failure
```

**Property-based (Hypothesis)** - state the invariant, let the framework
search for violations:

```python
from hypothesis import given, strategies as st

@given(st.lists(st.integers()))
def test_sort_is_sorted(lst):
    result = my_sort(lst)
    for a, b in zip(result, result[1:]):
        assert a <= b
```

**Doctests** - examples that cannot rot:

```python
def slugify(s):
    """Turn a title into a slug.

    >>> slugify("Hello, World!")
    'hello-world'
    """
```

**Mocks** - stand-ins at the network and clock:

```python
def test_retry(mocker):
    post = mocker.patch("client.post", side_effect=[Timeout, ok])
    assert client.send(payload).succeeded
    assert post.call_count == 2
```

## Why they differ

**Example tests verify the inputs you imagined.** That is their strength
(regression pins) and their ceiling: if a developer did not think of an
edge case, they likely did not handle it either. As the input domain $D$
grows, the slice covered by $n$ hand-written examples vanishes:

$$ \text{domain covered by } n \text{ example tests} = \frac{n}{|D|} \to 0, \qquad \text{property tests search } D \text{ via an invariant.} $${#eq-test-domain}

A property test states what must be true for *all* inputs ("output is
sorted", "JSON round-trips", "samples from the Wald distribution are
positive") and the framework generates candidates, shrinks any failure to a
minimal counterexample, and hands you a repro. The domain is searched, not
enumerated.

Case PY-23 shows what that search finds in the wild: an automated pipeline
wrote property-based Hypothesis tests for over 100 popular Python packages
and collected **984** candidate bug reports. Expert human review of a
sample found **56%** valid, **32%** valid-and-reportable; a rubric ranking
raised the top-scored reports to **86% valid**. Among the finds:
`numpy.random.wald` occasionally returned negative numbers, traced to a
catastrophic cancellation, with a merged fix. Example-based tests missed
all of this for the structural reason above: nobody writes the input
"random seed that triggers cancellation".

**A green suite proves nothing about the paths it does not reach.** PY-18's
3,848 tests were green while the release path ran untested. The fix there
was not more tests but a protocol: write the tests *against the unpatched
tree*, where they must fail first (6 failed, then 90 passed after the fix).
A test that never saw red has not yet proven it can see anything.

**Depth has a measurable ceiling.** For code that must survive hostile
input, SQLite maintains 100% MC/DC branch coverage (case C-03: branch-level,
not line-level, because a line can execute while a branch silently never
does), and Google's OSS-Fuzz runs coverage-guided fuzzing as permanent CI
infrastructure, finding thousands of bugs across hundreds of projects
(case C-06). Fuzzing and property-based testing are the same idea at
different intensities: generate, check the invariant, minimize.

**Style matters at the failure, not the pass.** pytest's plain asserts
print the actual values; fixtures give every test a fresh, torn-down
setup seam; parametrize turns one test into a table. Dropbox's reliability
program (PY-05) treated the suite as part of the code's changeability, not
an afterthought, and kept it fast enough to actually run.

![The input domain as a plane: hand-written example tests are a few scattered points, while a property-based search probes the whole plane and shrinks failures to a minimal counterexample; the measured outcomes from PY-23 (984 reports, 56% to 86% valid after review) and PY-18 (a green suite that missed the release path) anchor the two failure modes.](assets/fig-11-test-domain.svg)

## Decision rule

- New Python code → **pytest style** (plain asserts, fixtures,
  parametrize); unittest where the stdlib is a constraint.
- Parsers, pure functions, serializers, anything with a stated invariant →
  add **property-based tests** (Hypothesis); they search the domain your
  examples never will (PY-23).
- Every bug fix → **the test must fail on the unpatched tree first**
  (PY-18's protocol).
- Mocks only at true boundaries (network, clock, randomness); real objects
  everywhere else.
- Input-handling and safety-critical code → **branch-level coverage bar
  (C-03) and fuzzing wired into CI (C-06)**, proportionate to the risk.
- Keep the suite **fast enough to run constantly**; a slow suite is a
  suite nobody runs (PY-05).

## From the field

- **PY-23**: 984 property-based bug reports across 100+ packages, 56%
  valid on expert review, 86% for top-ranked; `numpy.random.wald`'s
  negative samples fixed via a merged patch.
- **PY-18**: 3,848 green tests, one untested release path, one daily
  hour-long incident; the test-first-on-the-bug protocol caught the fix.
- **PY-05**: Dropbox's typing + reliability program: tests and types as
  the infrastructure that made 4M lines safely changeable.
- **C-03**: SQLite's bar: 100% MC/DC branch coverage, maintained.
- **C-06**: OSS-Fuzz: fuzzing as permanent infrastructure, thousands of
  bugs found.

## Checks

1. Your team's suite has 5,000 tests, all green, and a customer hits a bug
   on a path you never wrote. Which case predicted this, and what is the
   two-step protocol for the fix?
2. Write one property that would have caught `numpy.random.wald` returning
   negative samples. Why is an example-based version of that test unlikely
   to exist?
3. Line coverage is 100% on a parser. Why is that compatible with a
   silently untested branch (think C-03)?
4. A teammate proposes mocking the database everywhere to speed the suite
   up. What do the fixture and boundary rules above say, and what failure
   mode does mass-mocking create?
