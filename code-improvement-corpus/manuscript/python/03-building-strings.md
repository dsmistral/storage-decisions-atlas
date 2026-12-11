---
title: "Building strings: + vs join vs f-strings vs lazy logging args"
number: 3
objectives:
  - predict when repeated concatenation becomes quadratic and when it does not
  - choose between +, join, f-strings, and lazy logging arguments
  - explain why the optimizer's help is not a contract
---

# Building strings: `+` vs `join` vs f-strings vs lazy logging args

*Decision point:* **DP-PY-2**.

## Hook

You need to build a big report string, one line at a time. The natural code:

```python
report = ""
for line in lines:
    report += format_line(line)   # a "new" string every time?
```

It works. Then the input grows from a thousand lines to a million and the
loop crawls. Meanwhile a colleague writes the same thing with `join` and it
finishes before you finish reading the log. And someone else tells you
"+ in a loop is fine in modern Python." All three of you are partly right.

## The ways

**`+` in a loop** - the naive accumulator:

```python
report = ""
for line in lines:
    report += format_line(line)
```

**Accumulate, then `join`** - one copy at the end:

```python
parts = []
for line in lines:
    parts.append(format_line(line))
report = "".join(parts)
```

**f-string** - a fixed, small number of pieces:

```python
greeting = f"Hello, {name}! You have {count} messages."
```

**`%`-formatting** - the legacy form, still ideal for lazy logging:

```python
log.debug("Processing %s items from %s", count, source)
```

**`str.format()`** - the pre-f-string workhorse:

```python
greeting = "Hello, {name}!".format(name=name)
```

**Write parts straight to a stream** - skip the big string entirely:

```python
with open("report.txt", "w") as out:
    for line in lines:
        out.write(format_line(line))
```

## Why they differ

Strings in Python are **immutable**. Every `+` conceptually builds a brand
new string containing a copy of everything so far plus the new piece. Do that
in a loop and the total copying work is 1 + 2 + 3 + ... + n pieces, which is
quadratic: doubling the input quadruples the copying.

CPython has a trick that sometimes saves you: when a string being `+=`'d has
exactly one reference, it can resize the buffer in place instead of copying.
That is why the naive loop sometimes *seems* fine in benchmarks. It is an
implementation detail of one interpreter - not a contract. Other
implementations (PyPy) and other runtimes make different trades. Modern Java
went the opposite direction and made naive `+` genuinely fast by moving the
decision into the runtime (case JV-12): Python's `+` is *sometimes* fast by
accident, Java's is fast by design.

`"".join(parts)` makes exactly one pass and one allocation sized to the
final result. f-strings are compiled to efficient bytecode for a small,
fixed number of pieces - the right tool when you are combining 2-5 known
parts, not a thousand. Lazy `%`-args in logging matter for a different
reason: `log.debug("Processing %s", x)` passes the *unformatted* pieces, so
if the debug level is off, no string is built at all.

The costs, schematically:

![Repeated + copies the growing string on every iteration (quadratic total work); join sizes one buffer and copies once. CPython's in-place realloc trick can hide this, which is why benchmarks sometimes disagree.](assets/fig-03-string-accumulation.svg)

## Decision rule

- Fixed, small number of known pieces → **f-string** (readable, fast).
- Many pieces, accumulated in a loop → **list + `"".join`**.
- Output that goes straight to a file, socket, or response → **write
  directly to the stream**, don't build the giant string at all.
- Log lines → **lazy `%`-args**, so disabled levels cost nothing.
- `+` for two or three pieces is fine and idiomatic; just never let it
  become a loop's accumulator.

## From the field

- **PY-02**: Dropbox's fastest wins came from profiling one hot function and
  rewriting it in optimized Python - string handling in hot paths was
  exactly the kind of thing profiling surfaced, not framework swaps.
- **PY-08**: Instagram ran efficiency as a measurement program; the lesson
  generalizes: measure the loop before choosing the concatenation style,
  because CPython's realloc trick makes naive benchmarks lie.
- **JV-12**: the cross-language mirror - Java moved naive `+` into the
  runtime (JEP 280's invokedynamic) and measured real startup wins. The
  Python lesson is the inverse: our `+` is *sometimes* optimized by accident;
  the portable code says what it means (`join` for many parts).
- **PY-15**: Pydantic v2's 5x came from moving work out of Python entirely;
  string building rarely deserves a rewrite - it deserves the right idiom.

## Checks

1. Why is `report += piece` quadratic in the worst case, and what CPython
   detail can hide it?
2. You are logging a debug line inside a tight loop. Why is
   `log.debug("x=%s", x)` preferred over `log.debug(f"x={x}")`?
3. A function returns a report built from 200,000 lines, but the caller
   immediately writes it to a file. What is the better interface?
4. Your team's style guide bans `+=` accumulation and demands `join`
   everywhere, including two-part strings. Argue for or against, using the
   decision rule.
