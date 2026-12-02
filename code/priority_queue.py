# Priority queues with Python's heapq (a min-heap), and merging k sorted lists.
# Run from the code/ folder:  python priority_queue.py

import heapq
import random
import time

from scientists_list import scientists


def merge_k(lists, key=lambda x: x):
    """lists: k lists, each sorted by key. Return one sorted list with all their items.
    The heap holds at most one item from each list: (its key, the list number, its index in that list)."""
    heap = []
    for j, lst in enumerate(lists):
        if lst:
            heapq.heappush(heap, (key(lst[0]), j, 0))
    result = []
    while heap:
        _, j, i = heapq.heappop(heap)   # the smallest first item
        result.append(lists[j][i])
        if i + 1 < len(lists[j]):       # its list's next item joins
            heapq.heappush(heap, (key(lists[j][i + 1]), j, i + 1))
    return result


def merge_two_at_a_time(lists):
    """Merge the first two lists, then the result with the third, and so on (for comparison)."""
    result = []
    for lst in lists:
        result = sorted_merge(result, lst)
    return result


def sorted_merge(a, b):
    result = []
    i = j = 0
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            result.append(a[i])
            i += 1
        else:
            result.append(b[j])
            j += 1
    result.extend(a[i:])
    result.extend(b[j:])
    return result


def main():
    # heapq: a min-heap in a list
    h = []
    for x in [5, 12, 3, 8, 20, 1]:
        heapq.heappush(h, x)
    print("heap:", h, " smallest:", h[0])
    print("pop:", [heapq.heappop(h) for _ in range(6)])

    # A max-heap with heapq: push -x
    h = []
    for x in [5, 12, 3, 8, 20, 1]:
        heapq.heappush(h, -x)
    print("largest first:", [-heapq.heappop(h) for _ in range(3)])

    # heapify: build a heap from a list, in place
    a = [6, 3, 9, 1, 8, 2, 7, 5, 4, 10]
    heapq.heapify(a)
    print("heapify:", a)

    # Tasks with priorities: (priority, name); tuples are compared by their first item
    tasks = []
    heapq.heappush(tasks, (2, "write the report"))
    heapq.heappush(tasks, (1, "fix the server"))
    heapq.heappush(tasks, (3, "answer emails"))
    while tasks:
        priority, name = heapq.heappop(tasks)
        print(priority, name)

    # The 3 earliest scientists, and the 3 latest
    print()
    print([s[0] for s in heapq.nsmallest(3, scientists, key=lambda s: s[2])])
    print([s[0] for s in heapq.nlargest(3, scientists, key=lambda s: s[2])])

    # Merging k sorted lists
    print()
    lists = [[2, 9, 14], [1, 5, 6, 20], [3, 4, 18]]
    print(merge_k(lists))
    print(list(heapq.merge(*lists)))
    by_century = [sorted([s for s in scientists if s[2] // 100 == c], key=lambda s: s[0]) for c in (16, 17, 18, 19)]
    print([s[0] for s in merge_k(by_century, key=lambda s: s[0])])

    # Timing: n items in k lists. Merging two at a time copies the result k times: skipped for large k
    print()
    n = 200_000
    print(f"{'k':>5} {'merge_k':>9} {'heapq.merge':>12} {'two at a time':>14} {'sorted(all)':>12}")
    for k in [2, 10, 100, 1000]:
        data = [random.random() for _ in range(n)]
        lists = [sorted(data[j::k]) for j in range(k)]
        line = f"{k:>5}"
        for f, w in [(merge_k, 6), (lambda ls: list(heapq.merge(*ls)), 9), (merge_two_at_a_time, 11),
                     (lambda ls: sorted([x for lst in ls for x in lst]), 9)]:
            if f is merge_two_at_a_time and k > 100:
                line += f" {'-':>{w + 3}}"
                continue
            start = time.perf_counter()
            result = f(lists)
            t = time.perf_counter() - start
            assert result == sorted(data)
            line += f" {t * 1000:>{w}.0f} ms"
        print(line)


if __name__ == "__main__":
    main()
