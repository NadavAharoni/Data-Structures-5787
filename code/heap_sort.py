# Max-heaps in a list, heap sort, and a priority queue (push and pop), with a "key" function,
# step counters, and timing.
# Run from the code/ folder:  python heap_sort.py
#
# The heap is a[0:n]: the root is a[0]; the children of a[i] are a[2*i + 1] and a[2*i + 2].
# In heap sort, a[n:] (after the heap) holds the items already in their final place.

import math
import random
import time

from merge_sort import merge_sort
from quick_sort import quick_sort


def parent(i):
    return (i - 1) // 2


def left(i):
    return 2 * i + 1


def right(i):
    return 2 * i + 2


def is_max_heap(a, key=lambda x: x):
    """True if every item is <= its parent (by key)."""
    for i in range(1, len(a)):
        if key(a[i]) > key(a[parent(i)]):
            return False
    return True


def sift_down(a, i, n, key=lambda x: x):
    """a[0:n] is a max-heap, except that a[i] may be too small.
    Swap a[i] with its larger child until a[0:n] is a max-heap."""
    while True:
        largest = i
        l, r = left(i), right(i)
        if l < n and key(a[l]) > key(a[largest]):
            largest = l
        if r < n and key(a[r]) > key(a[largest]):
            largest = r
        if largest == i:             # a[i] >= its children: done
            return
        a[i], a[largest] = a[largest], a[i]
        i = largest


def build_heap(a, key=lambda x: x):
    """Turn the list a into a max-heap, in place."""
    n = len(a)
    for i in range(n // 2 - 1, -1, -1):   # from the last parent
        sift_down(a, i, n, key)


def heap_sort(a, key=lambda x: x):
    """Sort a in place."""
    build_heap(a, key)
    for end in range(len(a) - 1, 0, -1):
        a[0], a[end] = a[end], a[0]   # the largest: to its final place
        sift_down(a, 0, end, key)     # the heap is now a[0:end]


def sift_up(a, i, key=lambda x: x):
    """a is a max-heap, except that a[i] may be larger than its parent.
    Move a[i] up, swapping it with its parent, until a is a max-heap."""
    while i > 0 and key(a[i]) > key(a[parent(i)]):
        a[i], a[parent(i)] = a[parent(i)], a[i]
        i = parent(i)


def heap_push(a, item, key=lambda x: x):
    """Add item to the max-heap a."""
    a.append(item)
    sift_up(a, len(a) - 1, key)


def heap_pop(a, key=lambda x: x):
    """Remove the largest item from the max-heap a and return it."""
    a[0], a[-1] = a[-1], a[0]        # the largest goes to the end
    largest = a.pop()
    sift_down(a, 0, len(a), key)
    return largest


# Counted versions: the number of swaps (the number of levels an item moves)

def sift_down_counted(a, i, n):
    swaps = 0
    while True:
        largest = i
        l, r = left(i), right(i)
        if l < n and a[l] > a[largest]:
            largest = l
        if r < n and a[r] > a[largest]:
            largest = r
        if largest == i:
            return swaps
        a[i], a[largest] = a[largest], a[i]
        i = largest
        swaps += 1


def build_heap_counted(a):
    return sum(sift_down_counted(a, i, len(a)) for i in range(len(a) // 2 - 1, -1, -1))


def heap_sort_counted(a):
    """Return (swaps in build_heap, swaps in the second part)."""
    first = build_heap_counted(a)
    second = 0
    for end in range(len(a) - 1, 0, -1):
        a[0], a[end] = a[end], a[0]
        second += sift_down_counted(a, 0, end)
    return first, second


def main():
    a = [6, 3, 9, 1, 8, 2, 7, 5, 4, 10]
    print("a:              ", a, "max-heap:", is_max_heap(a))
    build_heap(a)
    print("after build_heap:", a, "max-heap:", is_max_heap(a))
    heap_sort(a)
    print("after heap_sort: ", a)

    # A priority queue
    print()
    h = []
    for x in [5, 12, 3, 8, 20, 1]:
        heap_push(h, x)
    print("after pushing 5, 12, 3, 8, 20, 1:", h)
    print("pop:", [heap_pop(h) for _ in range(6)])

    # Steps: build_heap moves items fewer than n levels in total; the second part of heap sort about n log2 n
    print()
    print(f"{'n':>9} {'build_heap swaps':>17} {'swaps / n':>10} {'2nd part swaps':>15} {'n log2 n':>12}")
    for n in [1000, 10_000, 100_000, 1_000_000]:
        data = random.sample(range(n), n)
        first, second = heap_sort_counted(data)
        assert data == sorted(data)
        print(f"{n:>9,} {first:>17,} {first / n:>10.2f} {second:>15,} {round(n * math.log2(n)):>12,}")

    # Not stable: equal keys may change their order
    small = [(1, "a"), (1, "b"), (0, "c")]
    heap_sort(small, key=lambda r: r[0])
    print()
    print("heap_sort([(1, 'a'), (1, 'b'), (0, 'c')], key=...) ->", small)

    # Timing
    print()
    print(f"{'n':>7} {'heap sort':>10} {'quick sort':>11} {'merge sort':>11} {'sorted()':>9}")
    for n in [10_000, 20_000, 40_000, 80_000]:
        data = [random.random() for _ in range(n)]
        times = []
        for sort in [heap_sort, quick_sort]:
            b = data[:]
            start = time.perf_counter()
            sort(b)
            times.append(time.perf_counter() - start)
            assert b == sorted(data)
        for sort in [merge_sort, sorted]:
            start = time.perf_counter()
            sort(data)
            times.append(time.perf_counter() - start)
        print(f"{n:>7,}" + "".join(f" {t * 1000:>{w}.1f} ms" for t, w in zip(times, [7, 8, 8, 6])))


if __name__ == "__main__":
    main()
