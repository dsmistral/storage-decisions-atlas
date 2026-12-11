---
title: "Handling errors: checking first vs try/except vs custom hierarchies"
number: 6
objectives:
  - compute when EAFP beats LBYL and when it loses, from one error rate
  - design error paths that cannot be mistaken for success paths
  - write cleanup that is best-effort but never silent
---

# Handling errors: checking first vs try/except vs custom hierarchies

*Decision point:* **DP-PY-7**.

## Hook

A bug report lands: a "busy" status that shows up once a day, lasts exactly
an hour, and leaves nothing in the logs. The cause, four lines of Python:

```python
finally:
    try:
        store.release_gather_slot(slot, corpus)
    except Exception:
        pass
```

The release failed, said nothing, and returned the same `None` a successful
release returns (case PY-18). Meanwhile, another team argues about whether
`try/except` is "slow". Both problems are the same problem: error paths are
where code is least tested and least observed. This chapter gives you the
cost model first, then the visibility rules.

## The ways

**LBYL (look before you leap)** - check, then act:

```python
if key in config:
    value = config[key]
else:
    value = DEFAULT
```

**EAFP (easier to ask forgiveness than permission)** - act, catch, recover:

```python
try:
    value = config[key]
except KeyError:
    value = DEFAULT
```

**Custom exception hierarchies** - libraries give callers something narrow
to catch:

```python
class FetchError(Exception): ...
class RateLimited(FetchError): ...
class AuthFailed(FetchError): ...

try:
    data = fetch(url)
except RateLimited:
    backoff()
except FetchError:
    failover()
```

**Exception chaining** - preserve the cause across layers:

```python
try:
    raw = decode(blob)
except ValueError as e:
    raise ParseError(f"bad blob: {e}") from e
```

**Return-value contracts** - failure as a value that differs from success:

```python
released = store.release_gather_slot(slot, corpus)   # bool, never None
```

**Cleanup that is best-effort but not silent** - the corrected PY-18 shape:

```python
finally:
    try:
        if not store.release_gather_slot(slot, corpus):
            log.warning("slot %s still held, lapses at TTL", slot)
    except Exception:
        log.exception("release of %s failed", slot)
```

## Why they differ

The two styles pay different costs. LBYL pays the precondition check on
every call. EAFP pays almost nothing when the operation succeeds, and the
raise-and-catch machinery when it fails. If the operation fails with rate
$p$:

$$ C_{\text{EAFP}} \approx C_{\text{base}} + p \cdot C_{\text{raise}}, \qquad C_{\text{LBYL}} \approx C_{\text{base}} + C_{\text{check}}. $${#eq-error-expected-cost}

Measured on exactly this shape (case PY-17): on the all-success path EAFP
is faster (88.4 ns vs 99.6 ns per call), because it skips the check. At a
100% failure rate EAFP loses badly (313 ns vs 87.1 ns, about 3.6x), because
raising and catching costs far more than an `if`. Sweeping the error rate
over a million calls: at 10% EAFP is still behind (~17 ms vs ~14 ms), and
only at or below a 1% error rate do the two converge. Exceptions must be
exceptional; when failures are common, the failure is not an exception, it
is a branch.

But the cost model is the small half of the chapter. The big half is
visibility. A caught exception that leaves no trace, or a failure return
identical to success, is invisible by construction. Case PY-18's failure
path did eight compare-and-swap attempts, lost them all, and returned the
same `None` as success; a 3600-second lease then made the corpus answer
"busy" for an hour a day with clean logs. The fix was not a faster check;
it was making the failure path distinguishable: a `bool` return, plus one
WARN line naming the slot, the corpus, and the TTL. As the write-up puts
it: "A bool is better than `None`, but a bool gets dropped at the call site
just as easily as `None` did... The log line is the thing that survives."

Custom hierarchies exist for the caller, not the callee: they let a caller
catch what it can handle (`RateLimited`) and let the rest propagate.
Chain with `raise ... from e` so the cause survives across layers, and
never write a bare `except:`; each swallowed exception deletes the only
record that anything happened.

![Two panels from the measured data of case PY-17: per-call cost on pure success and pure failure paths, and the million-call sweep where EAFP's overhead decays as the error rate falls toward 1%.](assets/fig-06-eafp-lbyl-costs.svg)

## Decision rule

- Rare, genuinely exceptional failure → **EAFP** with the narrowest except
  that handles it. Free on the happy path (PY-17).
- Failure is common or expected → **check first**, or restructure so the
  failure is not per-item. Above a few percent error rate, EAFP loses.
- Cleanup in `finally` → **best-effort, never silent**: narrow except, log
  naming the resource, and failure returns that differ from success (PY-18).
- At a library boundary → **custom exceptions plus chaining**, so callers
  catch what they can handle and still see the cause when they cannot.

## From the field

- **PY-17**: the measured crossover. EAFP 88.4 ns vs LBYL 99.6 ns on the
  success path; 313 ns vs 87.1 ns on the all-failure path; convergence only
  near a 1% error rate.
- **PY-18**: the release that failed eight times and said nothing: one hour
  of clean-logged "busy" per day. The fix made the failure path leave a
  name, a TTL, and a WARN; the test that proved the fix was written against
  the unpatched tree and failed first.
- **PY-05**: Dropbox's 4M-line typing program made error contracts visible
  in signatures: when the type system knows what can fail, callers stop
  guessing.
- **Chapter 03** (DP-PY-2): lazy `%`-args pair with error logging: the one
  WARN line that names the failure should not pre-format strings nobody
  reads.

## Checks

1. An operation fails for 20% of its inputs, per item, in a tight loop.
   EAFP or LBYL (eq. @eq-error-expected-cost)? Which measured number from
   case PY-17 settles it?
2. Rewrite the "corrected cleanup" snippet without the `if not ...` branch.
   What information is lost, and what did that loss cost in PY-18?
3. Your library raises bare `ValueError` from five different causes. Why is
   that a problem for callers, and what is the two-part fix?
4. Why is `except Exception: pass` inside a `finally` more dangerous than
   the same construct in ordinary code?
