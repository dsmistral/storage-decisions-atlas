---
title: "Reporting failure: return codes vs errno vs goto cleanup chains"
number: 1
objectives:
  - count the cleanup combinations a function's error paths demand
  - write the goto cleanup ladder so each resource is released exactly once
  - locate C's failure frontier: bounds and ownership
---

# Reporting failure: return codes vs errno vs goto cleanup chains

*Decision point:* **DP-C-1**.

## Hook

The Python volume's cleanup chapter had `with`. C has no `with`, no
exceptions, no `finally`, no collector standing behind you. A function
opens a file, allocates a buffer, and builds a cache; any of the three
steps can fail, and each failure must release everything already acquired
and report why. The naive nested-if version duplicates cleanup code faster
than it adds resources. The answer used by the kernel, curl, and SQLite is
the most famous keyword in C doing its least glamorous job: `goto`.

## The ways

**Return code per call** - the C baseline; the caller checks, the caller
cleans up:

```c
int write_config(const char *path, int k) {
    FILE *f = fopen(path, "w");
    if (!f) return -1;
    if (fprintf(f, "key=%d\n", k) < 0) { fclose(f); return -1; }
    if (fclose(f) != 0) return -1;      /* even close can fail */
    return 0;
}
```

**errno** - the return value says "failed", errno says why:

```c
#include <errno.h>
errno = 0;
long n = strtol(arg, NULL, 10);
if (n == 0 && errno == ERANGE) { /* out of range, not "the number 0" */ }
```

**Out-parameters** - result and status separated:

```c
int parse_size(const char *s, size_t *out);   /* 0 ok, -1 fail */
```

**The goto cleanup ladder** - one exit, releases in reverse order:

```c
int load(const char *path) {
    int ret = -1;
    FILE *f = NULL;
    char *buf = NULL;
    Cache *c = NULL;

    f = fopen(path, "r");
    if (!f) goto out;
    buf = malloc(BUFSZ);
    if (!buf) goto out;
    c = cache_new();
    if (!c) goto out;
    if (read_all(f, buf, BUFSZ) != 0) goto out;

    ret = 0;                    /* success falls through to cleanup */
out:
    if (f) fclose(f);           /* each release written exactly once */
    free(buf);                  /* free(NULL) is a no-op */
    cache_free(c);              /* assume NULL-safe like free */
    return ret;
}
```

**setjmp/longjmp** - the rare escape hatch:

```c
#include <setjmp.h>
jmp_buf err;
if (setjmp(err) != 0) { /* landed here from a longjmp */ }
```

## Why they differ

C reports failure as a value, because there is nothing else: no exception
will unwind for you, so every error must survive as data the caller can
check. That is why C's failure frontier is so sharp. curl measured it: about
half of its CVEs were plain C mistakes, dominated by memory handling
(case C-01), and the frontier between your data and the attacker's is where
they live. Heartbleed was one `memcpy` with an unvalidated length
(case C-04): the bounds check is the whole game.

**The nested-if tax.** Give a function $k$ resources and the naive pattern
duplicates cleanup: resource $i$'s release appears in every error branch
below it, so the cleanup text a reviewer must verify grows as

$$ \sum_{i=1}^{k} (k - i + 1) = \frac{k(k+1)}{2} \text{ statements} \quad \text{vs} \quad k \text{ in the ladder}. $${#eq-cleanup-review}

For four resources that is 10 versus 4, and the 10 are not identical: each
duplicated block is an independent chance to free the wrong pointer, free
twice, or forget one. The ladder writes each release exactly once, orders
them in reverse acquisition, and initializes handles to NULL so a
never-acquired resource is a no-op to release (note `free(NULL)` is defined
and safe, which is why `buf` needs no guard while `fclose` does). It is a
hand-written `finally` block, the one from the Python volume's chapter 10:
cleanup on every exit path, error delivered to one reviewed place. The
difference is that C makes you build it yourself, which is why the
discipline lives in conventions like CERT MEM12-C rather than in syntax.

**errno versus return codes.** The return code says that something failed;
errno says what, this time. The convention is load-bearing: callers who
treat any failure as the same failure lose retry logic, and callers who
ignore the return value entirely are the target of case C-03's assertions
and defensive API design. SQLite's answer to the whole problem is a
measurable bar: 100% MC/DC branch coverage, so every error branch of every
ladder actually executes in a test (case C-03), with fuzzing as permanent
infrastructure on top (case C-06).

**Ownership is the quiet half of the rule.** The ladder works only if each
resource has exactly one owner and one release site. Mixing ownership
models inside one function (who frees `buf`, the caller or me?) is how
double frees happen; curl's countermeasure was memory-safe internal APIs
plus a pipeline of review, fuzzing, and static analysis (case C-02).

![The goto cleanup ladder: resources acquired top-down, every failure point jumping to a single out label, releases written once in reverse order. The nested-if alternative duplicates each release across lower error branches, ten statements to review for four resources versus four.](assets/fig-01-cleanup-ladder.svg)

## Decision rule

- One resource → early return with inline cleanup.
- Two or more resources → **goto cleanup ladder** (CERT MEM12-C): single
  exit, releases in reverse acquisition order, handles initialized to NULL,
  exactly one release site per allocation (eq. @eq-cleanup-review).
- Match the platform's **errno conventions**: the return value signals,
  errno explains; check what the documentation says to check.
- The natural return value is the payload → **out-parameter**, so status
  and result never compete for the same channel.
- **Never mix ownership** in one function; every allocation has exactly one
  release site, ever.
- `setjmp/longjmp` only inside a framework that owns the convention;
  otherwise it is a bug factory.

## From the field

- **C-01**: about half of curl's CVEs were plain C mistakes, dominated by
  memory handling: the failure class this chapter's ladder exists to contain.
- **C-02**: curl's safety is a pipeline: conventions, review, fuzzing,
  static analysis. In C, improvement is a process, not a patch.
- **C-03**: SQLite's 100% MC/DC branch coverage: every error branch of
  every ladder executes in a test, not just in production.
- **C-04**: Heartbleed: one unvalidated length at the boundary; bounds
  checks and ownership discipline are the frontier.

## Checks

1. A function with 5 resources and nested-if error handling: how many
   cleanup statements does eq. @eq-cleanup-review predict, and what goes
   wrong in the duplicated ones in practice?
2. Why is `fclose(f)` guarded with `if (f)` while `free(buf)` is not? What
   does that reveal about the ladder's assumptions?
3. Your function returns -1 for both "file not found" and "out of memory".
   What can the caller no longer do, and which mechanism fixes it?
4. Case C-01 measured curl's CVE mix. Connect the ladder (this chapter)
   and curl's memory-safe internal APIs (C-02) to that measurement.
