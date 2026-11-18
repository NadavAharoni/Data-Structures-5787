# Quickselect: the k-th smallest item (the median, a quantile) without sorting, with a "key" function,
# a trace of the recursive calls, and timing.
# Run from the code/ folder:  python quick_select.py
#
# A function that gets (a, lo, hi) works only on a part of the list, a[lo:hi]: from a[lo] to a[hi - 1].
# a[hi] is not included. For the whole list: lo = 0, hi = len(a).

import random
import time

from quick_sort import partition_lomuto
from scientists_list import scientists


def quick_select(a, k, lo=0, hi=None, key=lambda x: x):
    """Return the item that would be at index k if a were sorted by key (k = 0: the smallest).
    Changes the order of a: afterwards a[k] is that item, a[:k] holds the k smallest items (not sorted)."""
    if hi is None:
        hi = len(a)
    if hi - lo == 1:                         # one item left: it is a[k]
        return a[lo]
    p = partition_lomuto(a, lo, hi, key)     # the pivot is now in its final place, a[p]
    if k == p:
        return a[p]
    if k < p:
        return quick_select(a, k, lo, p, key)        # only the items before the pivot
    return quick_select(a, k, p + 1, hi, key)        # only the items after it


def quick_select_random(a, k, lo=0, hi=None, key=lambda x: x):
    """Like quick_select, with a random pivot: swap a random item to the end, then partition."""
    if hi is None:
        hi = len(a)
    if hi - lo == 1:
        return a[lo]
    r = random.randrange(lo, hi)
    a[r], a[hi - 1] = a[hi - 1], a[r]
    p = partition_lomuto(a, lo, hi, key)
    if k == p:
        return a[p]
    if k < p:
        return quick_select_random(a, k, lo, p, key)
    return quick_select_random(a, k, p + 1, hi, key)


def quick_select_traced(a, k, lo=0, hi=None, depth=0):
    """quick_select without key, printing each call, the pivot, and the list after the partition."""
    if hi is None:
        hi = len(a)
    indent = "    " * depth
    if hi - lo == 1:
        print(f"{indent}quick_select({a[lo:hi]}, k={k}) -> {a[lo]}")
        return a[lo]
    print(f"{indent}quick_select({a[lo:hi]}, k={k}), pivot {a[hi - 1]}")
    p = partition_lomuto(a, lo, hi)
    print(f"{indent}-> {a[lo:p]} {a[p]} {a[p + 1:hi]}, pivot at index {p}")
    if k == p:
        print(f"{indent}k = {p}: found {a[p]}")
        return a[p]
    if k < p:
        return quick_select_traced(a, k, lo, p, depth + 1)
    return quick_select_traced(a, k, p + 1, hi, depth + 1)


def main():
    a = [5, 6, 1, 8, 3, 7, 2, 4]
    k = len(a) // 2
    quick_select_traced(a[:], k)
    print(f"sorted: {sorted(a)}, index {k}: {sorted(a)[k]}")

    # Any k: the minimum, the quartiles, the maximum
    print()
    for k in range(len(a)):
        assert quick_select(a[:], k) == sorted(a)[k]
    print("quick_select(a, k) == sorted(a)[k] for every k")

    # Afterwards a[:k] holds the k smallest items, a[k + 1:] the larger ones
    b = random.sample(range(100), 20)
    k = 5
    quick_select(b, k)
    print(f"after quick_select(b, {k}): {b[:k]} | {b[k]} | {b[k + 1:]}")
    assert sorted(b[:k]) == sorted(b)[:k]

    # With a key: the scientist in the middle by year, and the 90th percentile of random grades
    print()
    s = quick_select(scientists[:], len(scientists) // 2, key=lambda r: r[2])
    print(f"median year: {s}")
    grades = [random.randint(40, 100) for _ in range(1000)]
    print(f"90th percentile of the grades: {quick_select(grades[:], len(grades) * 9 // 10)}")

    # Timing: doubling n, the median. Quickselect's times vary from run to run: they depend on the pivots.
    # sorted() is written in C, so here it is usually faster than our quick_select, written in Python.
    print()
    print(f"{'n':>9} {'quick_select':>13} {'random pivot':>13} {'sorted(a)[k]':>13}")
    for n in [100_000, 200_000, 400_000, 800_000]:
        data = [random.random() for _ in range(n)]
        k = n // 2
        times = []
        for select in [quick_select, quick_select_random]:
            b = data[:]
            start = time.perf_counter()
            result = select(b, k)
            times.append(time.perf_counter() - start)
        start = time.perf_counter()
        expected = sorted(data)[k]
        times.append(time.perf_counter() - start)
        assert result == expected
        print(f"{n:>9,}" + "".join(f" {t * 1000:>10.1f} ms" for t in times))


if __name__ == "__main__":
    main()
