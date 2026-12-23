---
title: "Data Structures"
subtitle: "44019.1.1 — Michlala Jerusalem College, 2026–2027"
author: "Nadav Aharoni"
institute: "© 2026 · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)"
date: now                      # render time, shown in the footer
date-format: "YYYY-MM-DD HH:mm"
lang: en
dir: ltr
format:
  revealjs:
    embed-resources: false   # GitHub Pages: a small HTML + data-structures-slides_files/ (Quarto's libraries, rarely change); the figures stay in media/
    slide-number: true
    footer: "Data Structures · updated {{< meta date >}}"
    css: slides.css
    code-line-numbers: false
    highlight-style: github
    # \class{fragment}{...} in a formula reveals that part on a click. After MathJax typesets:
    # - remove the class from MathJax's hidden copy of the formula (for screen readers), which would add empty clicks;
    # - in an aligned formula, give the cells of one row (e.g. a line and its reason after &&) the same click,
    #   and number the other fragments of that slide after them, in page order.
    include-after-body:
      text: |
        <script>
        window.addEventListener("load", function () {
          function renumber(slide) {
            var keys = new Map(), step = 0;
            slide.querySelectorAll(".fragment").forEach(function (f) {
              var cell = f.closest(".mtd"), key = f;
              if (cell && cell.parentElement && cell.parentElement.style.top) {
                key = f.closest(".MathJax").id + "@" + cell.parentElement.style.top;   // same row, any column
              }
              if (!keys.has(key)) keys.set(key, step++);
              f.setAttribute("data-fragment-index", keys.get(key));
            });
          }
          (function hook() {
            if (!window.MathJax || !MathJax.Hub) { setTimeout(hook, 200); return; }
            MathJax.Hub.Register.MessageHook("End Process", function () {
              document.querySelectorAll(".MJX_Assistive_MathML .fragment").forEach(function (e) {
                e.classList.remove("fragment");
              });
              document.querySelectorAll(".reveal .slides section").forEach(function (slide) {
                if (slide.querySelector(".MathJax .fragment")) renumber(slide);
              });
              Reveal.sync();
            });
          })();
          // A slide with the class .fast-forward (## Title {.fast-forward}) gets a button that shows all its steps at once
          document.querySelectorAll(".reveal .slides section.fast-forward").forEach(function (slide) {
            var button = document.createElement("button");
            button.className = "fast-forward-button";
            button.textContent = "⏭";
            button.title = "Show the last step";
            button.addEventListener("click", function () {
              var last = -1;
              slide.querySelectorAll(".fragment").forEach(function (f) {
                last = Math.max(last, parseInt(f.getAttribute("data-fragment-index"), 10));
              });
              Reveal.navigateFragment(last);
            });
            slide.appendChild(button);
          });
        });
        </script>
---

# Introduction

## What is this course about?

- **Data structure**: a way to organize data in memory so that some operations are fast.
- **Algorithm**: a precise sequence of steps that solves a problem.
- The two go together: the structure decides which algorithms are possible, and how fast they are.

## Why does it matter?

Find one name in a list of 1,000,000 names:

| method | comparisons (worst case) |
|---|---|
| check every name | 1,000,000 |
| sorted list, binary search | 20 |

- Same computer, same language — a different algorithm.
- With 1,000,000,000 names: 1,000,000,000 vs **30**.

## How we measure

- Not seconds: they depend on the computer, the language, other programs...
- We count **steps** (comparisons, assignments, loop iterations) as a function of the input size `n`.
- We ask: how does the number of steps **grow** when `n` grows?
- Worst case, best case, average case.
- Memory: how much **extra** memory, beyond the input itself?

## Course topics

- Math tools: powers, logarithms, sums, recurrences, induction
- Searching: linear search, binary search
- Sorting: insertion sort, merge sort, quicksort, heap sort
- Asymptotic notation: $O$, $\Omega$, $\Theta$
- Heaps and priority queues, quickselect
- Linked lists, stacks and queues (linked list, circular buffer)
- Binary search trees
- Hash tables

## Python

- Example code and exercises will be in Python.
- Python already has lists, `sorted`, `dict`, `set`, `bisect`, `heapq`...
- We implement the algorithms ourselves to understand **how** they work and **what they cost**.
- Then we know which built-in tool to choose, and why.

# Powers and logarithms

## Powers

$$
a^n = \underbrace{a \cdot a \cdots a}_{n \text{ times}}
\qquad 2^3 = 8 \qquad 10^6 = 1{,}000{,}000
$$

$$
a^m \cdot a^n = a^{m+n} \qquad \frac{a^m}{a^n} = a^{m-n} \qquad (a^m)^n = a^{m \cdot n}
$$

. . .

The rules decide what non-natural powers mean:

- $a^0 \cdot a^n = a^{0+n} = a^n \;\Rightarrow\; a^0 = 1$
- $a^{-n} \cdot a^n = a^0 = 1 \;\Rightarrow\; a^{-n} = \dfrac{1}{a^n}$
- $a^{1/2} \cdot a^{1/2} = a^1 \;\Rightarrow\; a^{1/2} = \sqrt{a}$

## Powers of 2

| $k$ | $2^k$ | about |
|---|---|---|
| 8 | 256 | |
| 10 | 1,024 | $10^3$ (thousand) |
| 20 | 1,048,576 | $10^6$ (million) |
| 30 | 1,073,741,824 | $10^9$ (billion) |
| 64 | 18,446,744,073,709,551,616 | $16 \cdot 10^{18}$ |

$2^{10} \approx 10^3$ is a useful approximation in this course.

$2^{64} = 2^{4} \cdot (2^{10})^6 \approx 16 \cdot (10^3)^6 = 16 \cdot 10^{18}$

## Logarithms

$\log_b x$ :\
**to what power do we raise $b$ to get $x$?**

$$
\log_b x = y \iff b^y = x
$$

- $\log_2 8 = 3$ because $2^3 = 8$
- $\log_2 1024 = 10$, $\log_2 1 = 0$, $\log_2 2 = 1$
- $\log_{10} 1{,}000{,}000 = 6$
- $\log_2 1{,}000{,}000 \approx 20$

In this course, $\log n$ without a base means $\log_2 n$.

## Logarithm rules

From the power rules:

$$
\log_b (x \cdot y) = \log_b x + \log_b y
$$

Proof:

Define: $m=\log_b x$, and $n=\log_b y$.

$\Rightarrow x = b^m$, $y = b^n$.

$\Rightarrow x \cdot y = b^m \cdot b^n = b^{m+n}$

$\Rightarrow\log_b(x \cdot y) = m + n$.

$\blacksquare$


## Logarithm rules (contd.)

$$
\log_b \frac{x}{y} = \log_b x - \log_b y
\qquad
\log_b x^k = k \cdot \log_b x
$$

Example: $\log_2 (1000 \cdot 1000) = \log_2 1000 + \log_2 1000 \approx 10 + 10 = 20$

## Change of base

$$
\log_b x = \frac{\log_a x}{\log_a b}
$$

- $\log_8 1024 = \dfrac{\log_2 1024}{\log_2 8} = \dfrac{10}{3} = 3.33...$
- $\dfrac{\log_2 n}{\log_{10} n} = \log_2 10 \approx 3.32$ — for **every** $n$.

All logarithms differ only by a constant factor.
That is why we often do not care about the base.

## How many times can we halve $n$?

$n \to n/2 \to n/4 \to \dots \to 1$

After $k$ halvings we have $n / 2^k$. We stop when $n / 2^k = 1$, that is $2^k = n$:

$$
k = \log_2 n
$$

| $n$ | 1,000 | 1,000,000 | 1,000,000,000 |
|---|---|---|---|
| halvings | ~10 | ~20 | ~30 |

The same for any constant fraction: dividing by 3, or keeping $3/4$ each time — still about $\log n$ steps (with a different base).

## In Python

```python
import math

math.log2(1024)         # 10.0
math.log2(1_000_000)    # 19.931568569324174
math.log(1024, 8)       # 3.3333333333333335
math.log10(1_000_000)   # 6.0
2 ** 64                 # 18446744073709551616  (Python ints have no size limit)
```

## Exercises

Exercises 1–3 in the exercises file.

# Sums

## Arithmetic series

$$
1 + 2 + 3 + \dots + n = \sum_{i=1}^{n} i = \frac{n(n+1)}{2}
$$

Pair the first with the last:

```text
  1 +   2 +   3 + ... + 100
100 +  99 +  98 + ... +   1
---------------------------
101 + 101 + 101 + ... + 101   = 100 · 101 = 2 × (the sum)
```

So $1 + \dots + 100 = \dfrac{100 \cdot 101}{2} = 5050$.

For large $n$: about $\dfrac{n^2}{2}$.

## Where it appears: nested loops

```python
count = 0
for i in range(n):
    for j in range(i):
        count += 1
```

- Inner loop runs $0, 1, 2, \dots, n-1$ times.
- Total: $0 + 1 + \dots + (n-1) = \dfrac{n(n-1)}{2}$
- $n = 1000$: 499,500 — about half of $n^2$.

See `code/count_steps.py`.

## Geometric series

$$
1 + 2 + 4 + \dots + 2^k = \sum_{i=0}^{k} 2^i = 2^{k+1} - 1
$$

In binary: `1 + 10 + 100 + 1000 = 1111`, and `1111 + 1 = 10000`.

## Proof by induction

Claim: $\sum_{i=0}^{k} 2^i = 2^{k+1} - 1$ for every $k \ge 0$.

- **Base**: $k = 0$: $2^0 = 1 = 2^1 - 1$. ✓
- **Step**: assume it holds for $k$. Then

$$
\sum_{i=0}^{k+1} 2^i = \underbrace{\sum_{i=0}^{k} 2^i}_{2^{k+1} - 1} + 2^{k+1} = 2 \cdot 2^{k+1} - 1 = 2^{k+2} - 1
$$

which is the claim for $k + 1$. ✓

## Geometric series: any ratio

In general, for $q \ne 1$:

$$
\sum_{i=0}^{k} q^i = \frac{q^{k+1} - 1}{q - 1}
$$

- $q = 2$: $\dfrac{2^{k+1} - 1}{1}$
- $q = \frac{1}{2}$: $1 + \frac12 + \frac14 + \dots < 2$ — always.

## Exercises

Exercises 4–5 in the exercises file.

# Searching

## Linear search

```python
def linear_search(a, target):
    for i in range(len(a)):
        if a[i] == target:
            return i
    return None
```

- Works on **any** list, sorted or not.
- Best case: 1 comparison. Worst case (last, or not found): $n$.
- Average (target is in the list, every position equally likely): about $n/2$.
- Python's `target in a` and `a.index(target)` are linear searches too.

## Lists of records

Often the items are records, and we search by one field:

```python
scientists = [("Curie", "Marie", 1898),
              ("Darwin", "Charles", 1859),
              ("Lovelace", "Ada", 1843),
              ("Newton", "Isaac", 1687)]
```

In this example we use a Python tuple as a record.

If we want to search for a scientist with the first name `"Isaac"`, the previous function will not work.

`linear_search(scientists, "Isaac")` returns `None`.

💡 Why?

## Searching by a field (1)

If we want to search by a specific field, we first need to define a function that gets a record and returns the field we search by:

```python
def last_name(s):
    return s[0]

def first_name(s):
    return s[1]

last_name(scientists[0])    # 'Curie'
first_name(scientists[3])   # 'Isaac'
```

## Searching by a field (2)

Then we add an additional parameter to `linear_search`, which is the "field" function.

The standard name for such a function is `key`.

```python
def linear_search(a, target, key):
    for i in range(len(a)):
        if key(a[i]) == target:
            return i
    return None

linear_search(scientists, "Newton", last_name)   # 3
linear_search(scientists, "Ada", first_name)     # 2
linear_search(scientists, "Curie", first_name)   # None
```

- `linear_search` does not know which field it compares: `key` decides.

## Python functions are values

In Python a function is a value, like a number or a string: it can be assigned to a variable and passed to another function.

```python
f = last_name                     # no parentheses: f is the same function
f(scientists[0])                  # 'Curie'

print(last_name)                  # <function last_name at 0x...>
print(last_name(scientists[0]))   # Curie
```

- `last_name` (no parentheses) is a reference to the function; it does not call it.
- `last_name(s)` calls it.

## Lambda: a function without a name

A short function can be written in one expression:

```python
def year(s):
    return s[2]

year = lambda s: s[2]       # the same function
```

- In `lambda s: s[2]`, the parameter is `s` and the value returned is `s[2]` (no `return`).
- Usually written directly in the call, without a name:

```python
linear_search(scientists, 1843, lambda s: s[2])     # 2
```

## A default key

```python
def linear_search(a, target, key=lambda x: x):
    for i in range(len(a)):
        if key(a[i]) == target:
            return i
    return None

linear_search([7, 3, 9], 9)                          # 2
linear_search(scientists, 1843, key=lambda s: s[2])  # 2
```

- The default `key` is the identity function: it returns the item itself.
- Python's `sorted`, `min` and `max` have the same `key` parameter.

## Binary search: the idea

The list is **sorted**. Look at the middle item:

- equal to the target: found;
- target is smaller: continue in the left half only;
- target is larger: continue in the right half only.

Each step throws away half of the candidates.

Like searching a word in a printed dictionary, or a guessing game: "I'm thinking of a number between 1 and 1000" — 10 questions are enough.

## Binary search: an example

Search for 41:

![](media/binary_search.svg){width=100%}

## Binary search: the code

```python
def binary_search(a, target):
    lo = 0           # first index that may still hold target
    hi = len(a)      # one past the last index that may still hold target
    while lo < hi:
        mid = (lo + hi) // 2
        if a[mid] == target:
            return mid
        if target < a[mid]:
            hi = mid         # target can only be left of mid
        else:
            lo = mid + 1     # target can only be right of mid
    return None
```

- The candidates are always `a[lo:hi]` (`hi` not included).
- `lo == hi`: no candidates left — not found.
- Easy to get wrong: `hi = mid` vs `hi = mid - 1`, `lo < hi` vs `lo <= hi`. Keep **one** convention.

## Binary search: how many steps?

- Each step: candidates go from $m$ to at most $m/2$.
- At most $\lfloor \log_2 n \rfloor + 1$ steps.

| $n$ | linear (worst) | binary (worst) |
|---|---|---|
| 10 | 10 | 4 |
| 100 | 100 | 7 |
| 1,000 | 1,000 | 10 |
| 1,000,000 | 1,000,000 | 20 |

- The price: the list must be sorted (sorting is the next topic).
- Worth it when we search the same list many times.

See `code/search.py`.

## In Python: `bisect`

```python
import bisect

a = [1, 3, 3, 3, 7]
bisect.bisect_left(a, 3)    # 1  first index where 3 could be inserted
bisect.bisect_right(a, 3)   # 4  last index where 3 could be inserted
bisect.bisect_left(a, 4)    # 4  4 is not in a: this is where it would go
```

- Binary search that returns a **position**, not "found / not found".
- Found? Check `i < len(a) and a[i] == target`.
- Also has a `key` parameter (Python 3.10+).

## Timing

1,000,000 sorted numbers, average time of one search:

| method | time |
|---|---|
| `t in numbers` (list, linear) | tens of milliseconds |
| `bisect` (binary search) | ~2 microseconds |
| `t in as_set` (set) | ~0.2 microseconds |

- Binary search is ~10,000 times faster than linear here.
- `set` is even faster — it is a **hash table** (end of the course).

See `code/search_timing.py` (exact times depend on the computer).

## Exercises

Exercises 6–10 in the exercises file (11 is a bonus).

# Sorting

## Sorting in Python

```python
grades = [("Dana", 90), ("Noa", 85), ("Tamar", 90),
          ("Rivka", 85), ("Lea", 95)]

sorted(grades, key=lambda g: g[1])
# [('Noa', 85), ('Rivka', 85), ('Dana', 90), ('Tamar', 90), ('Lea', 95)]

sorted(grades, key=lambda g: g[1], reverse=True)
# [('Lea', 95), ('Dana', 90), ('Tamar', 90), ('Noa', 85), ('Rivka', 85)]
```

- `sorted(a)` returns a **new** sorted list; `a.sort()` sorts `a` **in place** (and returns `None`).
- Both take `key` and `reverse`.
- Two keys: `key=lambda g: (-g[1], g[0])` — by grade descending, then by name.

## Stability

A sort is **stable** if items with equal keys keep their original order.

```python
grades = [("Dana", 90), ("Noa", 85), ("Tamar", 90),
          ("Rivka", 85), ("Lea", 95)]
sorted(grades, key=lambda g: g[1])
# [('Noa', 85), ('Rivka', 85), ('Dana', 90), ('Tamar', 90), ('Lea', 95)]
```

- Noa before Rivka, Dana before Tamar — as in the input.
- Python's `sorted` is always stable.
- Why it matters: sort by name, then (stably) by grade → sorted by grade, and by name within each grade.

## Insertion sort: the idea

Like sorting cards in your hand:

- The left part of the list is already sorted (at first: one item).
- Take the next item, and move it left until the item before it is not larger.
- Larger items shift one place to the right to make room.
- Repeat until the sorted part is the whole list.

## Insertion sort: step i = 1 {.fast-forward}

::: {.r-stack}
![](media/insertion_steps/i1_00.svg){width=100%}

![](media/insertion_steps/i1_01.svg){.fragment width=100%}

![](media/insertion_steps/i1_02.svg){.fragment width=100%}

![](media/insertion_steps/i1_03.svg){.fragment width=100%}

![](media/insertion_steps/i1_04.svg){.fragment width=100%}

![](media/insertion_steps/i1_05.svg){.fragment width=100%}
:::

## Insertion sort: step i = 2 {.fast-forward}

::: {.r-stack}
![](media/insertion_steps/i2_00.svg){width=100%}

![](media/insertion_steps/i2_01.svg){.fragment width=100%}

![](media/insertion_steps/i2_02.svg){.fragment width=100%}

![](media/insertion_steps/i2_03.svg){.fragment width=100%}

![](media/insertion_steps/i2_04.svg){.fragment width=100%}

![](media/insertion_steps/i2_05.svg){.fragment width=100%}
:::

## Insertion sort: step i = 3 {.fast-forward}

::: {.r-stack}
![](media/insertion_steps/i3_00.svg){width=100%}

![](media/insertion_steps/i3_01.svg){.fragment width=100%}

![](media/insertion_steps/i3_02.svg){.fragment width=100%}

![](media/insertion_steps/i3_03.svg){.fragment width=100%}
:::

## Insertion sort: step i = 5 {.fast-forward}

::: {.r-stack}
![](media/insertion_steps/i5_00.svg){width=100%}

![](media/insertion_steps/i5_01.svg){.fragment width=100%}

![](media/insertion_steps/i5_02.svg){.fragment width=100%}

![](media/insertion_steps/i5_03.svg){.fragment width=100%}

![](media/insertion_steps/i5_04.svg){.fragment width=100%}

![](media/insertion_steps/i5_05.svg){.fragment width=100%}

![](media/insertion_steps/i5_06.svg){.fragment width=100%}

![](media/insertion_steps/i5_07.svg){.fragment width=100%}

![](media/insertion_steps/i5_08.svg){.fragment width=100%}

![](media/insertion_steps/i5_09.svg){.fragment width=100%}
:::

## Insertion sort: all the steps

![](media/insertion_sort.svg){height=520px}

## Insertion sort: the code

```python
def insertion_sort(a, key=lambda x: x):
    for i in range(1, len(a)):
        item = a[i]          # a[0:i] is sorted; insert a[i] into it
        j = i - 1
        while j >= 0 and key(a[j]) > key(item):
            a[j + 1] = a[j]  # shift a larger item one place to the right
            j -= 1
        a[j + 1] = item
```

- Sorts **in place**: no new list, only a few extra variables.
- **Stable**: `>` (not `>=`) — an item never moves past an equal one.
- `j >= 0` is checked **first**: `and` stops as soon as it is false.

## Insertion sort: how many steps?

Count the comparisons `key(a[j]) > key(item)`:

| input | comparisons | shifts |
|---|---|---|
| already sorted (best case) | $n - 1$ | $0$ |
| reversed (worst case) | $\dfrac{n(n-1)}{2}$ | $\dfrac{n(n-1)}{2}$ |
| random (average) | about $\dfrac{n^2}{4}$ | about $\dfrac{n^2}{4}$ |

- Worst case: item number $i$ moves all the way left: $1 + 2 + \dots + (n-1)$ — an arithmetic series.
- Average: each item moves about half way.
- Fast on lists that are **almost** sorted.

## Insertion sort: timing

Random floats, insertion sort vs Python's `sorted`:

| $n$ | insertion sort | `sorted` |
|---|---|---|
| 1,000 | ~18 ms | ~0.07 ms |
| 2,000 | ~75 ms | ~0.15 ms |
| 4,000 | ~330 ms | ~0.3 ms |
| 8,000 | ~1,200 ms | ~0.7 ms |

- Double $n$ → insertion sort takes about **4 times** longer ($n^2$).
- `sorted` takes a little more than twice as long — it uses a faster method, based on merge sort (the next topic).

See `code/insertion_sort.py` (exact times depend on the computer).

## Exercises

Exercises 12–16 in the exercises file (17 is a bonus).

# Merge sort

## Merge sort: the idea

- Insertion sort needs about $n^2/4$ steps: for a million items, about 250 billion.
- A different idea — **divide and conquer**:
  1. Split the list into two halves.
  2. Sort each half — the same way (recursion).
  3. **Merge** the two sorted halves into one sorted list.
- A list of 0 or 1 items is already sorted: nothing to do.

First: how do we merge two sorted lists?

## Merging two sorted lists

Two sorted piles of cards, face up:

- Compare the two top cards, and take the smaller one.
- Repeat until one of the piles is empty.
- Then take the rest of the other pile, as it is.

Each comparison moves **one** item to the result.

## Merging: step by step {.fast-forward}

::: {.r-stack}
![](media/merge_steps/merge_00.svg){width=100%}

![](media/merge_steps/merge_01.svg){.fragment width=100%}

![](media/merge_steps/merge_02.svg){.fragment width=100%}

![](media/merge_steps/merge_03.svg){.fragment width=100%}

![](media/merge_steps/merge_04.svg){.fragment width=100%}

![](media/merge_steps/merge_05.svg){.fragment width=100%}

![](media/merge_steps/merge_06.svg){.fragment width=100%}

![](media/merge_steps/merge_07.svg){.fragment width=100%}

![](media/merge_steps/merge_08.svg){.fragment width=100%}
:::

## merge: the code

```python
def merge(a, b, key=lambda x: x):
    result = []
    i = 0
    j = 0
    while i < len(a) and j < len(b):
        if key(a[i]) <= key(b[j]):   # <= : on equal keys take from a first
            result.append(a[i])
            i += 1
        else:
            result.append(b[j])
            j += 1
    result.extend(a[i:])             # one of the lists is used up:
    result.extend(b[j:])             # copy the rest of the other one
    return result
```

- `<=`: on equal keys, the item from `a` goes first, so merging is **stable**.
- `extend` adds all the items of a list; `a[i:]` is empty if `a` is used up.

## merge: how many steps?

`a` and `b` together have $n$ items:

- Every item is copied to the result **once**: $n$ copies.
- Every comparison copies one item, and the last items are copied without comparing: at most $n - 1$ comparisons.
- In the example: 8 items, 6 comparisons.
- Extra memory: the new list, $n$ items.

`merge` is **linear**: the number of steps is proportional to $n$.

## Recursion: a reminder

A function that calls itself, on a **smaller** input:

```python
def largest(a):
    """The largest item of a non-empty list."""
    if len(a) == 1:              # base case: answer directly
        return a[0]
    mid = len(a) // 2
    return max(largest(a[:mid]), largest(a[mid:]))
```

- **Base case**: a small input with a direct answer. Without it, the calls never stop.
- Each call gets a smaller list, so the calls always reach the base case.
- `largest([6, 5, 3, 1, 8, 7, 2, 4])` is the larger of `largest([6, 5, 3, 1])` and `largest([8, 7, 2, 4])`.

## Merge sort: the code

```python
def merge_sort(a, key=lambda x: x):
    """Return a new sorted list, like sorted(a, key=key)."""
    if len(a) <= 1:
        return a[:]              # 0 or 1 items: already sorted
    mid = len(a) // 2
    left = merge_sort(a[:mid], key)
    right = merge_sort(a[mid:], key)
    return merge(left, right, key)
```

- The same structure as `largest`: a base case, two calls on the halves, then combine the answers.
- Returns a **new** list, like `sorted`: `a` itself does not change.
- **Stable**, because `merge` is stable.

## Merge sort: an example {.fast-forward}

::: {.r-stack}
![](media/merge_sort_calls/calls_00.svg){height=470px}

![](media/merge_sort_calls/calls_01.svg){.fragment height=470px}

![](media/merge_sort_calls/calls_02.svg){.fragment height=470px}

![](media/merge_sort_calls/calls_03.svg){.fragment height=470px}

![](media/merge_sort_calls/calls_04.svg){.fragment height=470px}

![](media/merge_sort_calls/calls_05.svg){.fragment height=470px}

![](media/merge_sort_calls/calls_06.svg){.fragment height=470px}

![](media/merge_sort_calls/calls_07.svg){.fragment height=470px}

![](media/merge_sort_calls/calls_08.svg){.fragment height=470px}

![](media/merge_sort_calls/calls_09.svg){.fragment height=470px}

![](media/merge_sort_calls/calls_10.svg){.fragment height=470px}

![](media/merge_sort_calls/calls_11.svg){.fragment height=470px}

![](media/merge_sort_calls/calls_12.svg){.fragment height=470px}

![](media/merge_sort_calls/calls_13.svg){.fragment height=470px}

![](media/merge_sort_calls/calls_14.svg){.fragment height=470px}

![](media/merge_sort_calls/calls_15.svg){.fragment height=470px}

![](media/merge_sort_calls/calls_16.svg){.fragment height=470px}

![](media/merge_sort_calls/calls_17.svg){.fragment height=470px}

![](media/merge_sort_calls/calls_18.svg){.fragment height=470px}

![](media/merge_sort_calls/calls_19.svg){.fragment height=470px}

![](media/merge_sort_calls/calls_20.svg){.fragment height=470px}

![](media/merge_sort_calls/calls_21.svg){.fragment height=470px}

![](media/merge_sort_calls/calls_22.svg){.fragment height=470px}

![](media/merge_sort_calls/calls_23.svg){.fragment height=470px}

![](media/merge_sort_calls/calls_24.svg){.fragment height=470px}

![](media/merge_sort_calls/calls_25.svg){.fragment height=470px}

![](media/merge_sort_calls/calls_26.svg){.fragment height=470px}

![](media/merge_sort_calls/calls_27.svg){.fragment height=470px}

![](media/merge_sort_calls/calls_28.svg){.fragment height=470px}
:::

## Merge sort: the calls

```text
merge_sort([6, 5, 3, 1])
    merge_sort([6, 5])
        merge_sort([6])
        merge_sort([5])
    -> merge([6], [5]) = [5, 6]
    merge_sort([3, 1])
        merge_sort([3])
        merge_sort([1])
    -> merge([3], [1]) = [1, 3]
-> merge([5, 6], [1, 3]) = [1, 3, 5, 6]
```

- Indentation = depth of the recursion.
- The left half is sorted completely before the right half starts.

See `merge_sort_traced` in `code/merge_sort.py`.

## Merge sort: number of steps

**Claim**: the number of steps merge sort needs to sort a list of $n$ items ($n$ a power of 2) is

$$
T(n) = n \log_2 n
$$

- First an intuition: count the copies.
- Then a proof: a recurrence formula, and induction.

## Merge sort: counting the copies {.fast-forward}

::: {.r-stack}
![](media/merge_sort_cost/cost_00.svg){height=480px}

![](media/merge_sort_cost/cost_01.svg){.fragment height=480px}

![](media/merge_sort_cost/cost_02.svg){.fragment height=480px}

![](media/merge_sort_cost/cost_03.svg){.fragment height=480px}

![](media/merge_sort_cost/cost_04.svg){.fragment height=480px}
:::

## Merge sort: counting the number of steps

- Each **merge level** copies $n$ items.\
  Number of comparisons can be less, because "tails" can be merged without comparison.
- Number of levels:\
  The number of times we can halve $n$: $\quad\log_2 n$.
- Total: $\quad n \log_2 n$\
  Copies: $\quad n \log_2 n$ (exactly, when $n$ is a power of 2)\
  Comparisons: fewer.

## Merge sort vs. insertion sort

| $n$ | merge sort: $n \log_2 n$ | insertion sort: about $n^2/4$ |
|---|---|---|
| 8 | 24 | 16 |
| 1,024 | 10,240 | 262,144 |
| 1,048,576 | 20,971,520 | 274,877,906,944 |

For small lists insertion sort is fine; for large lists $n^2$ grows much faster.

## Recurrence formula for merge sort

$T(n)$ = number of steps when sorting $n$ items:

$$
T(1) = 0 \qquad\qquad T(n) = \underbrace{2\,T(n/2)}_{\text{sort the two halves}} + \underbrace{n}_{\text{merge}}
$$

For $n=2$ and $n=4$:
$$
\begin{aligned}
T(2) &= 2\,T(1) + 2 = 2\\
T(4) &= 2\,T(2) + 4 = 4 + 4 = 8
\end{aligned}
$$

## The recurrence for $n = 8$

$$
T(n) = 2\,T(n/2) + n
$$



$$
\begin{aligned}
T(8) &= 2\,\bbox[2px,border:1px solid #2e8b57]{\color{#2e8b57}{T(4)}} + 8 \\
&\class{fragment}{= 2\,\bbox[2px,border:1px solid #2e8b57]{\color{#2e8b57}{(2\,T(2) + 4)}} + 8} \\
&\class{fragment}{= (4\,T(2) + 8) + 8} \\
&\class{fragment}{= 4\,\bbox[2px,border:1px solid #1f5fbf]{\color{#1f5fbf}{T(2)}} + 8 + 8} \\
&\class{fragment}{= 4\,\bbox[2px,border:1px solid #1f5fbf]{\color{#1f5fbf}{(2\,T(1) + 2)}} + 8 + 8} \\
&\class{fragment}{= (8\,T(1) + 8) + 8 + 8} \\
&\class{fragment}{= 8\,\bbox[2px,border:1px solid #c25a00]{\color{#c25a00}{T(1)}} + 8 + 8 + 8} \\
&\class{fragment}{= \bbox[2px,border:1px solid #c25a00]{\color{#c25a00}{0}} + 8 + 8 + 8 = 24 = 8 \cdot 3 = 8 \log_2 8}
\end{aligned}
$$

<!-- Each expanded term and its expansion on the next line share a color, with a thin box of the same color
     (for color vision). \class{fragment}{...} shows one line per click and keeps the lines aligned. -->


## Recurrence formulas

The number of steps of a recursive algorithm is often given by a **recurrence formula**.

- A recurrence formula defines a function by its own values on **smaller** inputs.
- It must also give the **base** value (or values): these are given directly, without the function.

Example: the Fibonacci numbers.

$$
\begin{aligned}
F(0) &= 0, \quad F(1) = 1 && \text{the base values} \\
F(n) &= F(n-1) + F(n-2) && \text{for } n \ge 2
\end{aligned}
$$

$F$: $\;0, 1, 1, 2, 3, 5, 8, 13, 21, \dots$

## Recurrence formulas (contd.)

For many recurrence formulas there is no **closed formula** (a formula without $H$ on the right side).

Example: the harmonic numbers.

$$
H(1) = 1 \qquad\qquad H(n) = H(n-1) + \frac{1}{n}
$$

$$
H(n) = 1 + \frac{1}{2} + \frac{1}{3} + \dots + \frac{1}{n}
$$

- There is no closed formula for this sum.
- But we can bound it: $\;\ln n < H(n) \le \ln n + 1$.

## The iteration method

The iteration method helps to **guess** a closed formula for a recurrence formula:
substitute the formula into itself again and again, and look for a pattern.

Let's use it to guess a closed formula for merge sort:

$$
T(1) = 0 \qquad\qquad T(n) = 2\,T(n/2) + n
$$

The guess is not a proof: then we prove it by induction.


## The iteration method for merge sort

Substitute $T(n/2) = 2\,T(n/4) + n/2$, and so on ($n$ a power of 2):

$$
\begin{aligned}
T(n) &= 2\,\bbox[2px,border:1px solid #2e8b57]{\color{#2e8b57}{T(n/2)}} + n \\
&\class{fragment}{= 2\,\bbox[2px,border:1px solid #2e8b57]{\color{#2e8b57}{(2\,T(n/4) + n/2)}} + n} \\
&\class{fragment}{= (4\,T(n/4) + n) + n} \\
&\class{fragment}{= 4\,\bbox[2px,border:1px solid #1f5fbf]{\color{#1f5fbf}{T(n/4)}} + 2n} \\
&\class{fragment}{= 4\,\bbox[2px,border:1px solid #1f5fbf]{\color{#1f5fbf}{(2\,T(n/8) + n/4)}} + 2n} \\
&\class{fragment}{= (8\,T(n/8) + n) + 2n} \\
&\class{fragment}{= 8\,T(n/8) + 3n} \\
&\class{fragment}{\;\;\vdots} \\
&\class{fragment}{= 2^k\,T(n/2^k) + k\,n \qquad \text{stop when } n/2^k = 1 \text{, that is } k = \log_2 n} \\
&\class{fragment}{= n \cdot T(1) + n \log_2 n = n \log_2 n}
\end{aligned}
$$

## Proof by induction: the claim

We guessed that $T(n) = n \log_2 n$. Now we prove it by induction, for $n$ a power of 2.

Guess, then prove by induction: this is called the **substitution method**.

Let $n = 2^k$, that is $k = \log_2 n$.

**Claim**: for every $k \ge 0$,

$$
T(n) = T(2^k) = k \cdot 2^k = n \log_2 n
$$

We prove it by induction on $k$.

- **Base**: $k = 0$, that is $n = 2^0 = 1$:

$$
T(1) = 0 = 0 \cdot 2^0 \quad ✓
$$

## Proof by induction: the step

**Assume** the claim holds for $k$: $\;T(2^k) = k \cdot 2^k$.

**Show** that it holds for $k + 1$: $\;T(2^{k+1}) = (k + 1) \cdot 2^{k+1}$.

$$
\begin{aligned}
T(2^{k+1}) &= 2\,T(2^{k+1} / 2) + 2^{k+1} && \text{the recurrence, with } n = 2^{k+1} \\
&\class{fragment}{= 2\,\bbox[2px,border:1px solid #2e8b57]{\color{#2e8b57}{T(2^k)}} + 2^{k+1}} && \class{fragment}{\text{because } 2^{k+1} / 2 = 2^k} \\
&\class{fragment}{= 2 \cdot \bbox[2px,border:1px solid #2e8b57]{\color{#2e8b57}{k \cdot 2^k}} + 2^{k+1}} && \class{fragment}{\text{the assumption}} \\
&\class{fragment}{= k \cdot 2^{k+1} + 2^{k+1}} && \class{fragment}{\text{because } 2 \cdot 2^k = 2^{k+1}} \\
&\class{fragment}{= (k + 1) \cdot 2^{k+1}} && \class{fragment}{\text{common factor } 2^{k+1}}
\end{aligned}
$$

::: {.fragment}
This is the claim for $k + 1$. ✓
:::

<!-- Each line and its reason (after &&) are both \class{fragment}; the script in the header shows them on the same click. -->


## When $n$ is not a power of 2

`mid = len(a) // 2`: the halves have $\lfloor n/2 \rfloor$ and $\lceil n/2 \rceil$ items.

$$
T(1) = 0 \qquad\qquad T(n) = T(\lfloor n/2 \rfloor) + T(\lceil n/2 \rceil) + n
$$

- Upper bound: halving until 1 item, rounding up, takes $\lceil \log_2 n \rceil$ merge levels.
  Each level copies at most $n$ items (fewer at the bottom, where some lists already stopped at 1 item).
- Lower bound: in the top $\lfloor \log_2 n \rfloor$ levels, every list has 2 items or more,
  so each of these levels copies all $n$ items.

$$
n \lfloor \log_2 n \rfloor \;\le\; T(n) \;\le\; n \lceil \log_2 n \rceil
$$

## Not a power of 2: how close to $n \log_2 n$?

| $n$ | $T(n)$ | $n \log_2 n$ | $n \lceil \log_2 n \rceil$ |
|---|---|---|---|
| 5 | 12 | 11.6 | 15 |
| 6 | 16 | 15.5 | 18 |
| 7 | 20 | 19.7 | 21 |
| 10 | 34 | 33.2 | 40 |
| 1,000 | 9,976 | 9,965.8 | 10,000 |
| 1,000,000 | 19,951,424 | 19,931,569 | 20,000,000 |

In these examples, $T(n)$ is close to $n \log_2 n$.

## Merge sort: memory

- `merge` builds a new list: $n$ extra items at the top level.
- The slices `a[:mid]` and `a[mid:]` are copies too.
- Recursion depth: $\log_2 n$ calls wait for each other, each with its own variables.
- Extra memory proportional to $n$. Insertion sort sorts **in place**: only a few extra variables.

## Insertion sort vs merge sort

| | insertion sort | merge sort |
|---|---|---|
| already sorted | $n - 1$ comparisons | $\frac{1}{2} n \log_2 n$ comparisons |
| average | about $n^2/4$ | about $n \log_2 n$ |
| worst case | about $n^2/2$ | about $n \log_2 n$ |
| extra memory | a few variables | proportional to $n$ |
| stable | yes | yes |

## Merge sort: timing

| $n$ | insertion sort | merge sort | `sorted` |
|---|---|---|---|
| 1,000 | ~24 ms | ~2 ms | ~0.1 ms |
| 2,000 | ~100 ms | ~5 ms | ~0.2 ms |
| 4,000 | ~420 ms | ~9 ms | ~0.3 ms |
| 8,000 | ~1,600 ms | ~18 ms | ~0.8 ms |

- Double $n$: merge sort takes a little more than **twice** as long, insertion sort **4 times**.
- A million numbers: merge sort ~5 seconds; insertion sort about 7 hours.
- `sorted` uses Timsort: merge sort, with insertion sort for short pieces, written in C.

See `code/merge_sort.py` (exact times depend on the computer).

# Another recurrence

## $T(n) = n + T(n - 1)$

$$
T(1) = 1 \qquad\qquad T(n) = n + T(n - 1)
$$

- Do $n$ steps of work, then solve the same problem for **one item less**.
- Merge sort is different: it solves two problems of **half** the size.
- Example: insertion sort, written recursively. Sort the first $n - 1$ items, then insert the last one:
  in the worst case $n - 1$ comparisons, so $T(n) = T(n - 1) + (n - 1)$. Almost the same recurrence.

## Solving it by iteration

$$
\begin{aligned}
T(n) &= n + \bbox[2px,border:1px solid #2e8b57]{\color{#2e8b57}{T(n - 1)}} \\
&\class{fragment}{= n + \bbox[2px,border:1px solid #2e8b57]{\color{#2e8b57}{(n - 1) + T(n - 2)}}} \\
&\class{fragment}{= n + (n - 1) + \bbox[2px,border:1px solid #1f5fbf]{\color{#1f5fbf}{T(n - 2)}}} \\
&\class{fragment}{= n + (n - 1) + \bbox[2px,border:1px solid #1f5fbf]{\color{#1f5fbf}{(n - 2) + T(n - 3)}}} \\
&\class{fragment}{\;\;\vdots} \\
&\class{fragment}{= n + (n - 1) + (n - 2) + \dots + 2 + \bbox[2px,border:1px solid #c25a00]{\color{#c25a00}{T(1)}}} \\
&\class{fragment}{= n + (n - 1) + (n - 2) + \dots + 2 + \bbox[2px,border:1px solid #c25a00]{\color{#c25a00}{1}}} \\
&\class{fragment}{= \frac{n(n + 1)}{2}} && \class{fragment}{\text{arithmetic series (see "Sums")}}
\end{aligned}
$$

## Halves vs. one less

| | merge sort | $n + T(n - 1)$ |
|---|---|---|
| recurrence | $T(n) = 2\,T(n/2) + n$ | $T(n) = n + T(n - 1)$ |
| levels | $\log_2 n$ | $n$ |
| work per level | $n$ | $n, n - 1, \dots, 1$ |
| total | $n \log_2 n$ | $\frac{n(n + 1)}{2}$, about $\frac{n^2}{2}$ |
| $n = 1{,}000$ | 9,966 | 500,500 |

Cutting the problem in **half** at each level is what makes merge sort fast.

# Asymptotic notation

## Asymptotic analysis

A common way to compare algorithms is **asymptotic analysis**. It makes two assumptions:

1. We care mainly about the performance for **large inputs** (large $n$).
2. A difference in a **constant factor** is not significant: $2n$ and $100\,n$ count as the same.

It is a mathematical **model**: important, accepted in computer science, and useful in many cases.
But it is not the whole truth: in practice, making a program 2 or 10 times faster does matter.

## Why this model?

- Insertion sort, worst case: $\frac{n(n-1)}{2}$ comparisons. Merge sort: $n \log_2 n$ copies.
- The exact count depends on what we count (comparisons? copies?).
  The running time also depends on the computer, the language and the implementation.
- These details change the **constant factors**. **How fast the count grows** with $n$ depends only on the algorithm.
- For large $n$, the growth rate matters more than any constant (next slide).

Asymptotic notation keeps the growth rate, and drops constant factors and lower-order terms.
It compares **algorithms**, not programs.

## Growth beats constants

| $n$ | $100\,n$ | $n^2 / 100$ |
|---|---|---|
| 10 | 1,000 | 1 |
| 100 | 10,000 | 100 |
| 1,000 | 100,000 | 10,000 |
| 10,000 | 1,000,000 | 1,000,000 |
| 100,000 | 10,000,000 | 100,000,000 |
| 1,000,000 | 100,000,000 | 10,000,000,000 |

- For small $n$, $n^2/100$ is smaller. From $n = 10{,}000$ on, $100\,n$ is smaller, and the gap keeps growing.
- For large enough $n$, a slower-growing function wins, whatever the constants.

## What happens when $n$ doubles?

- Another reason to ignore constants: what happens when $n$ **doubles**?
- It does not depend on the constant: $3n^2$ and $100\,n^2$ both grow $\times 4$.
- So we compare algorithms by **how much worse they get when $n$ doubles**:

| steps | from $n$ to $2n$ |
|---|---|
| $\log_2 n$ | $+1$ |
| $n$ | $\times 2$ |
| $n \log_2 n$ | a little more than $\times 2$ |
| $n^2$ | $\times 4$ |
| $n^3$ | $\times 8$ |
| $2^n$ | squared: $2^{2n} = (2^n)^2$ |

## $O$: the idea

Informally, $f = O(g)$ means: $f$ is **"smaller than or equal to"** $g$, that is, $f$ grows at most as fast as $g$.

::: {.incremental}
- $n = O(n^2)$
- $n \log_2 n = O(n^2)$
- $n = O(n \log_2 n)$
- $\log_2 n = O(n)$
- $n^2 = O(n^3)$
- $n^3 \ne O(n^2)$: $n^3$ grows faster than $n^2$.
- $n^2 \ne O(n \log_2 n)$
:::

## $O$: constants do not matter

::: {.incremental}
- $n^2 = O(n^2)$: "smaller than **or equal to**".
- $2n^2 = O(n^2)$ too!
:::

::: {.fragment}
- $2n^2$ counts as "the same as" $n^2$, not worse: they differ only by a **constant** factor.
- To show $2n^2 = O(n^2)$, it is enough that $2n^2 \le 3n^2$: $\;n^2$ times some constant.
- In the same way $100\,n^2 = O(n^2)$, because $100\,n^2 \le 101\,n^2$.
:::

## $O$: lower-order terms do not matter

A surprise: $\;2n^2 + 10n + 20 = O(n^2)$ too.

| $n$ | $2n^2 + 10n + 20$ | $3n^2$ |
|---|---|---|
| 1 | 32 | 3 |
| 5 | 120 | 75 |
| 11 | 372 | 363 |
| 12 | 428 | 432 |
| 20 | 1,020 | 1,200 |
| 100 | 21,020 | 30,000 |

From $n_0 = 12$ on, $\;2n^2 + 10n + 20 \le 3n^2$.

That is enough: we only care about large $n$, so $\;2n^2 + 10n + 20 = O(n^2)$.

## $O$: an upper bound

Definition:

$$
f(n) = O(g(n))
$$

("$f$ is big O of $g$") if there are constants $c > 0$ and $n_0$ such that

$$
f(n) \le c \cdot g(n) \quad \text{for all } n \ge n_0
$$

- From some point on ($n_0$), $f$ is at most a constant times $g$.
- $f$ grows **at most** as fast as $g$.

## $O(n^2)$: a graph

![](media/asymptotic/big_o.svg){height=400px}

We choose $c = 3$ and $n_0 = 5$. Then for all $n \ge 5$: $\;2n^2 + 3n + 10 \le 3n^2$.

So $2n^2 + 3n + 10 = O(n^2)$.

## Example: finding $c$ and $n_0$

Show that $2n^2 + 3n + 10 = O(n^2)$.

For $n \ge 1$: $\;3n \le 3n^2$ and $10 \le 10n^2$. So

$$
2n^2 + 3n + 10 \;\le\; 2n^2 + 3n^2 + 10n^2 \;=\; 15\,n^2 \quad \text{for all } n \ge 1
$$

- $c = 15$, $n_0 = 1$ works.
- The graph used $c = 3$, $n_0 = 5$. Both are correct: we need only **one** pair.

## Example: insertion sort

Worst case: $f(n) = \frac{n(n-1)}{2}$ comparisons.

$$
\frac{n(n-1)}{2} = \frac{n^2 - n}{2} \;\le\; \frac{1}{2}\,n^2 \quad \text{for all } n \ge 1
$$

So $f(n) = O(n^2)$, with $c = \frac{1}{2}$ and $n_0 = 1$.

## $O$ is only an upper bound

- $n = O(n^2)$, and $n^2 = O(n^3)$: $O$ means "at most".
- $f = O(g)$ and $g = O(f)$ can both be true. For example $f(n) = 2n^2$ and $g(n) = n^2 + n$:

$$
\begin{aligned}
2n^2 &\le 2\,(n^2 + n) && \text{for all } n \ge 0, \text{ so } f = O(g) \\
n^2 + n &\le 2\,n^2 && \text{for all } n \ge 1, \text{ so } g = O(f)
\end{aligned}
$$

Then $f$ and $g$ grow at the same rate (see $\Theta$ below).

## Proving that $f$ is not $O(g)$

Claim: $n^3$ is **not** $O(n^2)$.

Suppose it were: there are $c$ and $n_0$ such that

$$
n^3 \le c \cdot n^2 \quad \text{for all } n \ge n_0
$$

Divide by $n^2$ (for $n > 0$): $\;n \le c$ for all $n \ge n_0$.

But $n = \max(n_0, c + 1)$ is $\ge n_0$ and $> c$. A contradiction. ✓

## $\Omega$: the idea

Informally, $f = \Omega(g)$ means: $f$ is **"greater than or equal to"** $g$, that is, $f$ grows at least as fast as $g$.

::: {.incremental}
- $n^2 = \Omega(n)$
- $n^2 = \Omega(n \log_2 n)$
- $n \log_2 n = \Omega(n)$
- $n = \Omega(\log_2 n)$
- $n^3 = \Omega(n^2)$
- $n^2 \ne \Omega(n^3)$: $n^2$ grows slower than $n^3$.
- $n \log_2 n \ne \Omega(n^2)$
:::

::: {.fragment}
The same pairs as for $O$, the other way around: $f = \Omega(g)$ exactly when $g = O(f)$.
:::

## $\Omega$: constants do not matter

::: {.incremental}
- $n^2 = \Omega(n^2)$: "greater than **or equal to**".
- $\frac{1}{2}\,n^2 = \Omega(n^2)$ too!
:::

::: {.fragment}
- $\frac{1}{2}\,n^2$ counts as "the same as" $n^2$: they differ only by a **constant** factor.
- To show $\frac{1}{2}\,n^2 = \Omega(n^2)$, it is enough that $\frac{1}{2}\,n^2 \ge \frac{1}{4}\,n^2$: $\;n^2$ times some constant.
:::

## $\Omega$: lower-order terms do not matter

::: {.incremental}
- $2n^2 + 10n + 20 = \Omega(n^2)$: easy, $\;2n^2 + 10n + 20 \ge n^2$ for all $n$.
- A surprise: $\;n^2 - 10n = \Omega(n^2)$ too.
:::

::: {.fragment}
| $n$ | $n^2 - 10n$ | $\frac{1}{2}\,n^2$ |
|---|---|---|
| 4 | $-24$ | 8 |
| 10 | 0 | 50 |
| 18 | 144 | 162 |
| 20 | 200 | 200 |
| 30 | 600 | 450 |
| 100 | 9,000 | 5,000 |

From $n_0 = 20$ on, $\;n^2 - 10n \ge \frac{1}{2}\,n^2$. So $\;n^2 - 10n = \Omega(n^2)$.
:::

## $\Omega$: a lower bound

Definition:

$$
f(n) = \Omega(g(n))
$$

("$f$ is Omega of $g$") if there are constants $c > 0$ and $n_0$ such that

$$
f(n) \ge c \cdot g(n) \quad \text{for all } n \ge n_0
$$

- $f$ grows **at least** as fast as $g$.
- $f = \Omega(g)$ exactly when $g = O(f)$.
- Insertion sort, worst case: $\frac{n(n-1)}{2} \ge \frac{1}{4}\,n^2$ for all $n \ge 2$, so it is $\Omega(n^2)$.

## $\Theta$: the idea

Informally, $f = \Theta(g)$ means: $f$ is **"equal to"** $g$, that is, $f$ grows at the same rate as $g$.
Both $f = O(g)$ ("$\le$") and $f = \Omega(g)$ ("$\ge$").

::: {.incremental}
- $2n^2 = \Theta(n^2)$: only a constant factor.
- $2n^2 + 10n + 20 = \Theta(n^2)$ and $n^2 - 10n = \Theta(n^2)$: lower-order terms do not matter.
- $\frac{n(n-1)}{2} = \Theta(n^2)$: insertion sort, worst case.
- $3\,n \log_2 n + 5n = \Theta(n \log n)$
- $100\,n = \Theta(n)$
- $n \ne \Theta(n^2)$: $n = O(n^2)$, but not $\Omega(n^2)$.
- $n^3 \ne \Theta(n^2)$: $n^3 = \Omega(n^2)$, but not $O(n^2)$.
:::

## $\Theta$: a tight bound

Definition:

$$
f(n) = \Theta(g(n))
$$

if $f = O(g)$ **and** $f = \Omega(g)$: there are constants $c_1, c_2 > 0$ and $n_0$ such that

$$
c_1 \cdot g(n) \;\le\; f(n) \;\le\; c_2 \cdot g(n) \quad \text{for all } n \ge n_0
$$

- $f$ and $g$ grow at the same rate.
- Insertion sort, worst case: $\frac{n(n-1)}{2} = \Theta(n^2)$, with $c_1 = \frac{1}{4}$, $c_2 = \frac{1}{2}$, $n_0 = 2$.

## $\Theta(n^2)$: a graph

![](media/asymptotic/big_theta.svg){height=360px}

We choose $c_1 = 2$, $c_2 = 3$ and $n_0 = 5$. Then for all $n \ge 5$: $\;2n^2 \le 2n^2 + 3n + 10 \le 3n^2$.

So $2n^2 + 3n + 10 = \Theta(n^2)$.

## Example: merge sort is $\Theta(n \log n)$

**Goal**: show that for every $n$, not only powers of 2, $T(n)$ is bounded from both sides by a constant times $n \log_2 n$.

- We showed: $\;n \lfloor \log_2 n \rfloor \le T(n) \le n \lceil \log_2 n \rceil$.
- For $n \ge 4$: $\;\lfloor \log_2 n \rfloor \ge \log_2 n - 1 \ge \frac{1}{2} \log_2 n\;$ and $\;\lceil \log_2 n \rceil \le \log_2 n + 1 \le 2 \log_2 n$.
- So for all $n \ge 4$: $\;\frac{1}{2}\, n \log_2 n \le T(n) \le 2\, n \log_2 n$, which means $T(n) = \Theta(n \log n)$.

$T(n)$ is not exactly $n \log_2 n$, but it is $\Theta(n \log n)$: for asymptotic analysis, the exact count is not needed.

## The base of the logarithm does not matter

$$
\log_2 n = \frac{\log_{10} n}{\log_{10} 2} \approx 3.32 \cdot \log_{10} n
$$

- Changing the base multiplies by a constant (see exercise 2).
- So $\Theta(\log_2 n) = \Theta(\log_{10} n)$: we write $O(\log n)$ and $\Theta(n \log n)$, without a base.

## Polynomials: keep the highest power

For $n \ge 1$:

$$
5n^4 \;\le\; 5n^4 + 8n^3 + 7 \;\le\; 5n^4 + 8n^4 + 7n^4 = 20\,n^4
$$

So $5n^4 + 8n^3 + 7 = \Theta(n^4)$, with $c_1 = 5$, $c_2 = 20$, $n_0 = 1$.

- A polynomial of degree $k$ (with a positive leading coefficient) is $\Theta(n^k)$.
- For two such polynomials, $f$ of degree $k$ and $g$ of degree $m$: $\;f = O(g)$ exactly when $k \le m$.

## Common growth rates

$$
1 \;<\; \log n \;<\; \sqrt{n} \;<\; n \;<\; n \log n \;<\; n^2 \;<\; n^3 \;<\; 2^n
$$

| | $n = 1{,}000$ | $n = 1{,}000{,}000$ |
|---|---|---|
| $\log_2 n$ | 10 | 20 |
| $\sqrt{n}$ | 32 | 1,000 |
| $n \log_2 n$ | 9,966 | about $2 \cdot 10^7$ |
| $n^2$ | $10^6$ | $10^{12}$ |
| $n^3$ | $10^9$ | $10^{18}$ |
| $2^n$ | a number with 302 digits | a number with 301,030 digits |

Here $f < g$ means $f = O(g)$, but not $f = \Theta(g)$.

## Our algorithms so far

| | best case | worst case | extra memory |
|---|---|---|---|
| linear search | $\Theta(1)$ | $\Theta(n)$ | $\Theta(1)$ |
| binary search | $\Theta(1)$ | $\Theta(\log n)$ | $\Theta(1)$ |
| insertion sort | $\Theta(n)$ | $\Theta(n^2)$ | $\Theta(1)$ |
| `merge` | $\Theta(n)$ | $\Theta(n)$ | $\Theta(n)$ |
| merge sort | $\Theta(n \log n)$ | $\Theta(n \log n)$ | $\Theta(n)$ |

## Careful with the notation

- $O(g)$ is a **set** of functions: $f = O(g)$ really means $f \in O(g)$.
- The "=" goes one way: $n = O(n^2)$, but "$O(n^2) = n$" means nothing.
- Best and worst case are a separate question: insertion sort is $\Theta(n^2)$ in the worst case and $\Theta(n)$ in the best case.
- In practice people often write $O$ when they mean $\Theta$ ("merge sort is $O(n \log n)$").

## Summary

| notation | meaning, for all $n \ge n_0$ | like |
|---|---|---|
| $f = O(g)$ | $f(n) \le c \cdot g(n)$ | $\le$ |
| $f = \Omega(g)$ | $f(n) \ge c \cdot g(n)$ | $\ge$ |
| $f = \Theta(g)$ | $c_1 \cdot g(n) \le f(n) \le c_2 \cdot g(n)$ | $=$ |

In this model, constant factors and lower-order terms do not matter: $3n^2 + 100\,n = \Theta(n^2)$.

## Constants still matter in practice

- Our `merge_sort` and Python's `sorted` are both $\Theta(n \log n)$.
  But `sorted` is **over 20 times faster** (8,000 items: ~18 ms vs ~0.8 ms, see "Merge sort: timing").
- For small $n$, an algorithm with a better growth rate may be slower.
  That is why `sorted` (Timsort) uses insertion sort for short pieces.
- Some algorithms have the best known growth rate, but constants so large that nobody uses them.

Asymptotic analysis tells us how an algorithm **scales**. To choose a program, we also **measure**.

# More recurrences

## Binary search: $T(n) = 1 + T(n/2)$

One step, then the same search in half of the list. $\;T(1) = 1$.

$$
\begin{aligned}
T(n) &= 1 + \bbox[2px,border:1px solid #2e8b57]{\color{#2e8b57}{T(n/2)}} \\
&\class{fragment}{= 1 + \bbox[2px,border:1px solid #2e8b57]{\color{#2e8b57}{1 + T(n/4)}}} \\
&\class{fragment}{= 1 + 1 + 1 + T(n/8)} \\
&\class{fragment}{\;\;\vdots} \\
&\class{fragment}{= k + T(n/2^k)} \\
&\class{fragment}{= \log_2 n + T(1) = \log_2 n + 1} && \class{fragment}{\text{stop when } n/2^k = 1 \text{, that is } k = \log_2 n}
\end{aligned}
$$

::: {.fragment}
$T(n) = \Theta(\log n)$, as in "Binary search: how many steps?".
:::

## `largest`: $T(n) = 2\,T(n/2) + 1$

`largest` (in "Recursion: a reminder") makes two calls on halves, and one comparison (`max` of two). $\;T(1) = 0$.

$$
\begin{aligned}
T(n) &= 1 + 2\,\bbox[2px,border:1px solid #2e8b57]{\color{#2e8b57}{T(n/2)}} \\
&\class{fragment}{= 1 + 2\,\bbox[2px,border:1px solid #2e8b57]{\color{#2e8b57}{(1 + 2\,T(n/4))}} = 1 + 2 + 4\,T(n/4)} \\
&\class{fragment}{= 1 + 2 + 4 + 8\,T(n/8)} \\
&\class{fragment}{\;\;\vdots} \\
&\class{fragment}{= 1 + 2 + \dots + 2^{k-1} + 2^k\,T(n/2^k)} \\
&\class{fragment}{= (2^k - 1) + n \cdot T(1) = n - 1} && \class{fragment}{\text{geometric series, } k = \log_2 n}
\end{aligned}
$$

::: {.fragment}
$T(n) = n - 1 = \Theta(n)$: the same number of comparisons as a simple loop.
:::

## $T(n) = n + T(n/2)$

$n$ steps, then the same problem on half. $\;T(1) = 1$.

$$
T(n) = n + \frac{n}{2} + \frac{n}{4} + \dots + 1 = n \left(1 + \frac{1}{2} + \frac{1}{4} + \dots + \frac{1}{n}\right)
$$

- The series in the parentheses is less than 2 (see "Geometric series: any ratio").
- So $\;n \le T(n) < 2n$. For $n = 2^k$, exactly $T(n) = 2n - 1$.
- $T(n) = \Theta(n)$: the first level does most of the work.

## $T(n) = n + T(3n/4)$

$n$ steps, then the same problem on three quarters (ignoring rounding).

$$
T(n) \le n + \frac{3}{4}\,n + \left(\frac{3}{4}\right)^2 n + \dots = n \sum_{i=0}^{\infty} \left(\frac{3}{4}\right)^i = n \cdot \frac{1}{1 - 3/4} = 4n
$$

- So $\;n \le T(n) \le 4n$, and $T(n) = \Theta(n)$.
- Any fixed fraction less than 1 gives $\Theta(n)$; only the constant changes.
- We will meet this recurrence again in quickselect.

## Recurrences: summary

| recurrence | solution | example |
|---|---|---|
| $T(n) = 1 + T(n/2)$ | $\Theta(\log n)$ | binary search |
| $T(n) = 2\,T(n/2) + 1$ | $\Theta(n)$ | `largest` |
| $T(n) = n + T(n/2)$ | $\Theta(n)$ | |
| $T(n) = n + T(3n/4)$ | $\Theta(n)$ | quickselect (later) |
| $T(n) = 2\,T(n/2) + n$ | $\Theta(n \log n)$ | merge sort |
| $T(n) = n + T(n - 1)$ | $\Theta(n^2)$ | insertion sort, recursive |

- Half the size at each level: only $\log_2 n$ levels.
- One item less at each level: $n$ levels.
- The total is the sum over the levels: substitute, then sum the series.

# Quicksort

## Quicksort: overview {.fast-forward}

1. Choose one item: the **pivot**.
2. **Partition**: move the items smaller than the pivot to the left, and the larger ones to the right.
3. Sort the left part and the right part, recursively.

::: {.r-stack}
![](media/quicksort_idea/qs_idea_00.svg){width=100%}

![](media/quicksort_idea/qs_idea_01.svg){.fragment width=100%}

![](media/quicksort_idea/qs_idea_02.svg){.fragment width=100%}
:::

## Partition: what it does {.fast-forward}

::: {.r-stack}
![](media/partition_example/example_00.svg){height=360px}

![](media/partition_example/example_01.svg){.fragment fragment-index=1 height=360px}
:::

::: {.fragment fragment-index=1}
- The two parts are **not** sorted yet: that is the job of the recursive calls.
:::

## Lomuto partition: the idea {.fast-forward}

::: {.r-stack}
![](media/partition_lomuto_idea/idea_00.svg){width=100%}

![](media/partition_lomuto_idea/idea_01.svg){.fragment width=100%}

![](media/partition_lomuto_idea/idea_02.svg){.fragment width=100%}

![](media/partition_lomuto_idea/idea_03.svg){.fragment width=100%}

![](media/partition_lomuto_idea/idea_04.svg){.fragment width=100%}
:::

- `j` scans the list from left to right:
  - If `a[j]` $>$ pivot: increment `j`.
  - If `a[j]` $\le$ pivot: swap `a[i]` and `a[j]`, then increment `i` and `j`.
- At the end, the pivot is swapped into `a[i]`, between the two sections.

## Lomuto partition: the code

```python
def partition_lomuto(a, lo, hi, key=lambda x: x):
    """Partition a[lo:hi] around the pivot a[hi - 1] (the last item)."""
    pivot = key(a[hi - 1])
    i = lo                          # a[lo:i] holds the items <= pivot
    for j in range(lo, hi - 1):
        if key(a[j]) <= pivot:
            a[i], a[j] = a[j], a[i]
            i += 1
    a[i], a[hi - 1] = a[hi - 1], a[i]   # the pivot goes between the parts
    return i
```

- `a[lo:hi]` does not include `a[hi]`: the pivot, the last item, is `a[hi - 1]`.

## Lomuto partition: step by step {.fast-forward}

::: {.r-stack}
![](media/partition_lomuto/lomuto_00.svg){width=100%}

![](media/partition_lomuto/lomuto_01.svg){.fragment width=100%}

![](media/partition_lomuto/lomuto_02.svg){.fragment width=100%}

![](media/partition_lomuto/lomuto_03.svg){.fragment width=100%}

![](media/partition_lomuto/lomuto_04.svg){.fragment width=100%}

![](media/partition_lomuto/lomuto_05.svg){.fragment width=100%}

![](media/partition_lomuto/lomuto_06.svg){.fragment width=100%}

![](media/partition_lomuto/lomuto_07.svg){.fragment width=100%}

![](media/partition_lomuto/lomuto_08.svg){.fragment width=100%}
:::

## Lomuto partition: how many steps?

For $n$ items (`hi - lo` $= n$):

- Comparisons: exactly $n - 1$ (every item except the pivot, once).
- Swaps: at most $n$.
- So partition is $\Theta(n)$.
- Extra memory: a few variables, $\Theta(1)$.

## Hoare partition: the code

```python
def partition_hoare(a, lo, hi, key=lambda x: x):
    """Partition a[lo:hi] around the pivot a[lo] (the first item)."""
    pivot = key(a[lo])
    i = lo - 1
    j = hi
    while True:
        i += 1
        while key(a[i]) < pivot:    # from the left: an item >= pivot
            i += 1
        j -= 1
        while key(a[j]) > pivot:    # from the right: an item <= pivot
            j -= 1
        if i >= j:                  # the indexes met
            return j
        a[i], a[j] = a[j], a[i]
```

## Hoare partition: step by step {.fast-forward}

::: {.r-stack}
![](media/partition_hoare/hoare_00.svg){width=100%}

![](media/partition_hoare/hoare_01.svg){.fragment width=100%}

![](media/partition_hoare/hoare_02.svg){.fragment width=100%}

![](media/partition_hoare/hoare_03.svg){.fragment width=100%}

![](media/partition_hoare/hoare_04.svg){.fragment width=100%}

![](media/partition_hoare/hoare_05.svg){.fragment width=100%}

![](media/partition_hoare/hoare_06.svg){.fragment width=100%}

![](media/partition_hoare/hoare_07.svg){.fragment width=100%}

![](media/partition_hoare/hoare_08.svg){.fragment width=100%}

![](media/partition_hoare/hoare_09.svg){.fragment width=100%}

![](media/partition_hoare/hoare_10.svg){.fragment width=100%}

![](media/partition_hoare/hoare_11.svg){.fragment width=100%}

![](media/partition_hoare/hoare_12.svg){.fragment width=100%}

![](media/partition_hoare/hoare_13.svg){.fragment width=100%}

![](media/partition_hoare/hoare_14.svg){.fragment width=100%}
:::

## Hoare partition: the result

```text
before:  [5, 6, 1, 8, 3, 7, 2, 4]      pivot 5
after:   [4, 2, 1, 3, 8, 7, 6, 5]      return 3
          ≤ 5         ≥ 5
```

- Every item of `a[lo:p + 1]` is $\le$ every item of `a[p + 1:hi]`.
- But the pivot is **not** necessarily between the two parts: here 5 ended up last.
- So quicksort with Hoare sorts `a[lo:p + 1]` and `a[p + 1:hi]`: the pivot is still inside one of them.

## Lomuto vs Hoare

| | Lomuto | Hoare |
|---|---|---|
| pivot | last item | first item |
| indexes | `i` and `j`, both from the left | `i` from the left, `j` from the right |
| the pivot after partition | in its final place, `a[p]` | somewhere in one of the parts |
| quicksort recurses on | `a[lo:p]` and `a[p + 1:hi]` | `a[lo:p + 1]` and `a[p + 1:hi]` |
| steps | $\Theta(n)$ | $\Theta(n)$, usually fewer swaps |
| extra memory | $\Theta(1)$ | $\Theta(1)$ |

## Quicksort: the calls and the list {.fast-forward}

::: {.r-stack}
![](media/quicksort_stack/stack_00.svg){width=100%}

![](media/quicksort_stack/stack_01.svg){.fragment width=100%}

![](media/quicksort_stack/stack_02.svg){.fragment width=100%}

![](media/quicksort_stack/stack_03.svg){.fragment width=100%}

![](media/quicksort_stack/stack_04.svg){.fragment width=100%}

![](media/quicksort_stack/stack_05.svg){.fragment width=100%}

![](media/quicksort_stack/stack_06.svg){.fragment width=100%}

![](media/quicksort_stack/stack_07.svg){.fragment width=100%}

![](media/quicksort_stack/stack_08.svg){.fragment width=100%}

![](media/quicksort_stack/stack_09.svg){.fragment width=100%}

![](media/quicksort_stack/stack_10.svg){.fragment width=100%}

![](media/quicksort_stack/stack_11.svg){.fragment width=100%}

![](media/quicksort_stack/stack_12.svg){.fragment width=100%}

![](media/quicksort_stack/stack_13.svg){.fragment width=100%}

![](media/quicksort_stack/stack_14.svg){.fragment width=100%}

![](media/quicksort_stack/stack_15.svg){.fragment width=100%}

![](media/quicksort_stack/stack_16.svg){.fragment width=100%}

![](media/quicksort_stack/stack_17.svg){.fragment width=100%}

![](media/quicksort_stack/stack_18.svg){.fragment width=100%}

![](media/quicksort_stack/stack_19.svg){.fragment width=100%}

![](media/quicksort_stack/stack_20.svg){.fragment width=100%}

![](media/quicksort_stack/stack_21.svg){.fragment width=100%}

![](media/quicksort_stack/stack_22.svg){.fragment width=100%}

![](media/quicksort_stack/stack_23.svg){.fragment width=100%}

![](media/quicksort_stack/stack_24.svg){.fragment width=100%}

![](media/quicksort_stack/stack_25.svg){.fragment width=100%}
:::

## Quicksort: the code

```python
def quick_sort(a, lo=0, hi=None, key=lambda x: x):
    """Sort a[lo:hi] in place (Lomuto partition)."""
    if hi is None:
        hi = len(a)
    if hi - lo <= 1:                     # 0 or 1 items: already sorted
        return
    p = partition_lomuto(a, lo, hi, key) # the pivot is now in a[p]
    quick_sort(a, lo, p, key)            # the items before it
    quick_sort(a, p + 1, hi, key)        # the items after it
```

- `hi=None`: the first call is just `quick_sort(a)`; then `hi` becomes `len(a)`.
- Nothing is returned: the list `a` itself is sorted.

## Quicksort: the calls

```text
quick_sort([5, 6, 1, 8, 3, 7, 2, 4]), pivot 4
-> [1, 3, 2] 4 [6, 7, 5, 8]
    quick_sort([1, 3, 2]), pivot 2
    -> [1] 2 [3]
        quick_sort([1])
        quick_sort([3])
    quick_sort([6, 7, 5, 8]), pivot 8
    -> [6, 7, 5] 8 []
        quick_sort([6, 7, 5]), pivot 5
        -> [] 5 [7, 6]
            ...
```

- The parts are not halves: their sizes depend on the pivot.

See `quick_sort_traced` in `code/quick_sort.py`.

## Quicksort: running time

**The best case**: the pivot in the middle.

Every partition splits the items into two halves:

$$
T(n) = \underbrace{n - 1}_{\text{partition}} + \underbrace{2\,T(n/2)}_{\text{the two parts}}
$$

- Partition first, then the recursive calls: the order of the code.
- Each part has $\frac{n - 1}{2}$ items, about $\frac{n}{2}$.
- Almost the same recurrence as merge sort: $T(n) = \Theta(n \log n)$.
- Recursion depth: $\log_2 n$.

## Quicksort: running time {.fast-forward}

**The best case**, level by level:

::: {.r-stack}
![](media/quicksort_best/best_00.svg){width=100%}

![](media/quicksort_best/best_01.svg){.fragment width=100%}

![](media/quicksort_best/best_02.svg){.fragment width=100%}

![](media/quicksort_best/best_03.svg){.fragment width=100%}

![](media/quicksort_best/best_04.svg){.fragment width=100%}

![](media/quicksort_best/best_05.svg){.fragment width=100%}
:::

## Quicksort: running time

**The worst case**: the pivot at an end.

Every partition leaves all the other items on one side: sizes $n - 1$ and $0$.

$$
T(n) = \underbrace{n - 1}_{\text{partition}} + \underbrace{T(n - 1)}_{\text{the other items}}
$$

Open the recurrence, with $T(1) = 0$:

$$
\begin{aligned}
T(n) &= (n - 1) + (n - 2) + \dots + 1 + 0 \\
     &= \sum_{i=1}^{n-1} i = \frac{n(n - 1)}{2} = \Theta(n^2)
\end{aligned}
$$

- With the last item as the pivot, this happens for an input that is **already sorted**!

## Quicksort: running time {.fast-forward}

**The worst case**, level by level:

::: {.r-stack}
![](media/quicksort_worst/worst_00.svg){width=100%}

![](media/quicksort_worst/worst_01.svg){.fragment width=100%}

![](media/quicksort_worst/worst_02.svg){.fragment width=100%}

![](media/quicksort_worst/worst_03.svg){.fragment width=100%}

![](media/quicksort_worst/worst_04.svg){.fragment width=100%}

![](media/quicksort_worst/worst_05.svg){.fragment width=100%}
:::

## Quicksort: running time

**The worst case**: the recursion depth.

- Every call makes one call with one item less: the depth is $n$.
- At the deepest call, all $n$ calls are on the call stack: none of them has returned yet.
- In Python, the default limit is 1000 calls:

```python
>>> quick_sort(list(range(1000)))
RecursionError: maximum recursion depth exceeded
```

- In the best case the depth is $\log_2 n$: about 10 calls for $n = 1000$.

## Quicksort: the average case

**What is the average?**

- All the orders of the $n$ items are equally likely: a random input.
- The pivot is the last item, so it is a random item of the list.
- So its place after partition, $k$, is equally likely to be any of $0, 1, \dots, n - 1$: probability $\frac{1}{n}$ each.
- With the pivot at `a[k]`, the parts have $k$ and $n - 1 - k$ items.
- The items of each part are again in random order, so the same holds in every call.

## Quicksort: the average case {.fast-forward}

**A recurrence**: $C(n)$ is the average number of comparisons on $n$ items. $\;C(0) = C(1) = 0$.

<!-- One copy of the formula per click, each with another part highlighted (\bbox), in the colors of its figure.
     The copies are stacked (.r-stack); .formula-frame (slides.css) gives them a white background, top aligned. -->

:::: {.r-stack}
::: {.formula-frame}
$$
C(n) = (n - 1) + \frac{1}{n} \sum_{k=0}^{n-1} \Big( C(k) + C(n - 1 - k) \Big)
$$
:::

::: {.formula-frame .fragment}
$$
C(n) = \bbox[#fff2a8,6px]{(n - 1)} + \frac{1}{n} \sum_{k=0}^{n-1} \Big( C(k) + C(n - 1 - k) \Big)
$$

**Partition**: compare each of the other $n - 1$ items with the pivot `p`.

![](media/quicksort_recurrence/rec_00.svg){width=100%}
:::

::: {.formula-frame .fragment}
$$
C(n) = (n - 1) + \frac{1}{n} \sum_{k=0}^{n-1} \Big( \bbox[#dbe6f6,6px]{C(k) + C(n - 1 - k)} \Big)
$$

**The two recursive calls**, when the pivot lands at `a[k]`:

![](media/quicksort_recurrence/rec_01.svg){width=100%}
:::

::: {.formula-frame .fragment}
$$
C(n) = (n - 1) + \bbox[#c8ead5,6px]{\frac{1}{n} \sum_{k=0}^{n-1}} \Big( C(k) + C(n - 1 - k) \Big)
$$

**The average** over the $n$ places of the pivot: add up all of them, divide by $n$.

![](media/quicksort_recurrence/rec_02.svg){width=80%}
:::
::::

## Quicksort: the average case {.fast-forward}

**A shorter form**: in the sum, each $C(k)$ appears twice. An example, $n = 5$:

$$
\sum_{k=0}^{n-1} \Big( C(k) + C(n - 1 - k) \Big) = 2 \sum_{k=0}^{n-1} C(k)
$$

::: {.r-stack}
![](media/quicksort_twice/twice_00.svg){height=370px}

![](media/quicksort_twice/twice_01.svg){.fragment height=370px}

![](media/quicksort_twice/twice_02.svg){.fragment height=370px}

![](media/quicksort_twice/twice_03.svg){.fragment height=370px}
:::

## Quicksort: the average case

**A shorter form** of the recurrence:

$$
C(n) = (n - 1) + \frac{2}{n} \sum_{k=0}^{n-1} C(k)
$$

## Quicksort: the average case

**Solving the recurrence** (1): get rid of the sum. Multiply by $n$:

$$
n\,C(n) = n(n - 1) + 2 \sum_{k=0}^{n-1} C(k)
$$

The same for $n - 1$ (for $n \ge 2$):

$$
(n - 1)\,C(n - 1) = (n - 1)(n - 2) + 2 \sum_{k=0}^{n-2} C(k)
$$

Subtract: the two sums differ only in $C(n - 1)$.

$$
\begin{aligned}
n\,C(n) - (n - 1)\,C(n - 1) &= 2(n - 1) + 2\,C(n - 1) \\
n\,C(n) &= (n + 1)\,C(n - 1) + 2(n - 1)
\end{aligned}
$$

## Quicksort: the average case

**Solving the recurrence** (2): divide by $n(n + 1)$, and write $D(n) = \frac{C(n)}{n + 1}$.

$$
\begin{aligned}
\frac{C(n)}{n + 1} &= \frac{C(n - 1)}{n} + \frac{2(n - 1)}{n(n + 1)} \\
D(n) &= D(n - 1) + \frac{2(n - 1)}{n(n + 1)}
\end{aligned}
$$

- $D(1) = \frac{C(1)}{2} = 0$.
- Like $H(n) = H(n - 1) + \frac{1}{n}$: open it into a sum.

$$
D(n) = \sum_{j=2}^{n} \frac{2(j - 1)}{j(j + 1)}
$$

## Quicksort: the average case

**Solving the recurrence** (3): the harmonic numbers, $H(n) = 1 + \frac{1}{2} + \dots + \frac{1}{n}$.

- Split the fraction: $\;\frac{2(j - 1)}{j(j + 1)} = \frac{4}{j + 1} - \frac{2}{j}$.

$$
\begin{aligned}
D(n) &= 4 \sum_{j=2}^{n} \frac{1}{j + 1} - 2 \sum_{j=2}^{n} \frac{1}{j} \\
     &= 4 \Big( H(n) + \frac{1}{n + 1} - 1 - \frac{1}{2} \Big) - 2 \big( H(n) - 1 \big) \\
     &= 2\,H(n) + \frac{4}{n + 1} - 4
\end{aligned}
$$

- And $C(n) = (n + 1)\,D(n) = 2(n + 1)\,H(n) - 4n$.

## Quicksort: the average case

**The solution** of the recurrence:

$$
C(n) = 2(n + 1)\,H(n) - 4n
$$

- Check: $C(2) = 2 \cdot 3 \cdot \frac{3}{2} - 8 = 1$ (two items: one comparison), $\;C(3) = 2 \cdot 4 \cdot \frac{11}{6} - 12 = \frac{8}{3}$.
- $H(n) \approx \ln n$ (see "Recurrence formulas (contd.)"), so for large $n$:

$$
C(n) \approx 2\, n \ln n = 2 \ln 2 \cdot n \log_2 n \approx 1.39\; n \log_2 n
$$

- So the average is $\Theta(n \log n)$, like the best case: only about 39% more comparisons than $n \log_2 n$.
- $C(1000) = 10{,}986$. Measured on random lists: about 11,000.

## Quicksort: the average case

**An intuitive approach**: a question.

- The pivot lands at a random place `a[k]`: every $k$ from $0$ to $n - 1$ is equally likely.
- One part is smaller, and one is bigger (or they are equal).

<br>

What is the **average size of the bigger part**?

## Quicksort: the average case {.fast-forward}

**An intuitive approach**: the bigger part (green), for $n = 8$.

::: {.r-stack}
![](media/quicksort_bigger/bigger_00.svg){height=480px}

![](media/quicksort_bigger/bigger_01.svg){.fragment height=480px}

![](media/quicksort_bigger/bigger_02.svg){.fragment height=480px}

![](media/quicksort_bigger/bigger_03.svg){.fragment height=480px}

![](media/quicksort_bigger/bigger_04.svg){.fragment height=480px}
:::

## Quicksort: the average case

**An intuitive approach**: the bigger part is always $\frac{3}{4}$ of the items.

$$
T(n) = \underbrace{n - 1}_{\text{partition}} + \underbrace{T\big(\tfrac{n}{4}\big) + T\big(\tfrac{3n}{4}\big)}_{\text{the two parts}}
$$

Substitute once, for $T\big(\tfrac{n}{4}\big)$ and for $T\big(\tfrac{3n}{4}\big)$:

$$
\begin{aligned}
T(n) &= (n - 1) + \underbrace{\big(\tfrac{n}{4} - 1\big) + \big(\tfrac{3n}{4} - 1\big)}_{\text{depth 1: } n - 2} \\
     &\quad + \underbrace{T\big(\tfrac{n}{16}\big) + T\big(\tfrac{3n}{16}\big) + T\big(\tfrac{3n}{16}\big) + T\big(\tfrac{9n}{16}\big)}_{\text{depth 2: four calls}}
\end{aligned}
$$

## Quicksort: the average case

**An intuitive approach**: the longest path.

- Every depth: at most $n$ steps.
- The biggest call: $\;n,\; \frac{3}{4}n,\; \left(\frac{3}{4}\right)^2 n,\; \dots$: after $k$ levels, $\left(\frac{3}{4}\right)^k n$ items.

$$
\begin{aligned}
\left(\tfrac{3}{4}\right)^k n = 1 \quad &\Longleftrightarrow\quad \left(\tfrac{4}{3}\right)^k = n \\
&\Longleftrightarrow\quad k = \log_{4/3} n = \frac{\log_2 n}{\log_2 (4/3)} \approx 2.4 \log_2 n
\end{aligned}
$$

$$
T(n) \le \underbrace{n}_{\text{each level}} \cdot \underbrace{\log_{4/3} n}_{\text{levels}} \approx 2.4\; n \log_2 n = O(n \log n)
$$

## Quicksort: memory and stability

- **Memory**: in place, only the recursion: $\Theta(\log n)$ extra memory in the best and average case, $\Theta(n)$ in the worst case.
  Merge sort needs $\Theta(n)$ extra memory for the new lists.
- **Not stable**: partition swaps items over long distances.

```python
a = [(1, "a"), (1, "b"), (0, "c")]
quick_sort(a, key=lambda r: r[0])
print(a)        # [(0, 'c'), (1, 'b'), (1, 'a')]: 'b' is now before 'a'
```

## Exercises

Exercises 27–30 in the exercises file (31 is a bonus).

# Quickselect

## The median {.fast-forward}

The **median**: the item in the middle of the sorted list.

::: {.r-stack}
![](media/median/median_00.svg){width=100%}

![](media/median/median_01.svg){.fragment width=100%}

![](media/median/median_02.svg){.fragment width=100%}
:::

## The median and the average {.fast-forward}

The median is less sensitive to extreme values than the average.

::: {.r-stack}
![](media/median_average/average_00.svg){width=100%}

![](media/median_average/average_01.svg){.fragment width=100%}

![](media/median_average/average_02.svg){.fragment width=100%}
:::

## Finding the median

The simple way: sort, and take the middle item.

`sorted(a)[n // 2]`: $\Theta(n \log n)$.

Can we find it **without sorting**?

## The item at index $k$ {.fast-forward}

The median is one case of the item at index $k$ of the sorted list.

::: {.r-stack}
![](media/kth/kth_00.svg){width=100%}

![](media/kth/kth_01.svg){.fragment width=100%}
:::

Percentiles summarize data: grades, salaries, growth charts, page load times.

## Quickselect: the idea {.fast-forward}

::: {.r-stack}
![](media/quickselect_idea/idea_00.svg){width=100%}

![](media/quickselect_idea/idea_01.svg){.fragment width=100%}

![](media/quickselect_idea/idea_02.svg){.fragment width=100%}
:::

::: {.fragment}
If $k < p$: continue only before the pivot. If $k = p$: the pivot is the answer.

Quicksort continues into **both** parts, quickselect into **one**.
:::

## Quickselect: step by step {.fast-forward}

::: {.r-stack}
![](media/quickselect_20/select_00.svg){width=100%}

![](media/quickselect_20/select_01.svg){.fragment width=100%}

![](media/quickselect_20/select_02.svg){.fragment width=100%}

![](media/quickselect_20/select_03.svg){.fragment width=100%}

![](media/quickselect_20/select_04.svg){.fragment width=100%}

![](media/quickselect_20/select_05.svg){.fragment width=100%}

![](media/quickselect_20/select_06.svg){.fragment width=100%}

![](media/quickselect_20/select_07.svg){.fragment width=100%}

![](media/quickselect_20/select_08.svg){.fragment width=100%}

![](media/quickselect_20/select_09.svg){.fragment width=100%}

![](media/quickselect_20/select_10.svg){.fragment width=100%}

![](media/quickselect_20/select_11.svg){.fragment width=100%}
:::

## Quickselect: the code

```python
def quick_select(a, k, lo=0, hi=None, key=lambda x: x):
    """Return the item that would be at index k if a were sorted."""
    if hi is None:
        hi = len(a)
    if hi - lo == 1:                     # one item left: it is the answer
        return a[lo]
    p = partition_lomuto(a, lo, hi, key) # the pivot is now in a[p]
    if k == p:
        return a[p]
    if k < p:
        return quick_select(a, k, lo, p, key)    # only the items before it
    return quick_select(a, k, p + 1, hi, key)    # only the items after it
```

- `k` is an index of the whole list, so it does not change in the calls.
- It changes the order of `a`: to keep `a`, call `quick_select(a[:], k)`.

## Quickselect: the calls

```text
quick_select([5, 6, 1, 8, 3, 7, 2, 4], k=4), pivot 4
-> [1, 3, 2] 4 [6, 7, 5, 8], pivot at index 3
    quick_select([6, 7, 5, 8], k=4), pivot 8
    -> [6, 7, 5] 8 [], pivot at index 7
        quick_select([6, 7, 5], k=4), pivot 5
        -> [] 5 [7, 6], pivot at index 4
        k = 4: found 5
```

- Compare with "Quicksort: the calls": the same first partition, but `[1, 3, 2]` is never looked at again.

See `quick_select_traced` in `code/quick_select.py`.

## Quickselect: any quantile

```python
# The 90th percentile of the grades
quick_select(grades[:], len(grades) * 9 // 10)
# The scientist in the middle by year: Marie Curie, 1898
quick_select(scientists[:], len(scientists) // 2, key=lambda s: s[2])
```

- Afterwards `a[:k]` holds the $k$ smallest items, and `a[k + 1:]` the larger ones (not sorted).

## Quickselect: running time {.fast-forward}

**The worst case**: the pivot lands at an end every time,
and $k$ is always on the other side.

This happens, for example, when the array is sorted and $k = 0$ (with Lomuto partition).

::: {.r-stack}
![](media/quickselect_worst/worst_00.svg){width=100%}

![](media/quickselect_worst/worst_01.svg){.fragment width=100%}

![](media/quickselect_worst/worst_02.svg){.fragment width=100%}

![](media/quickselect_worst/worst_03.svg){.fragment width=100%}

![](media/quickselect_worst/worst_04.svg){.fragment width=100%}
:::

## Quickselect: running time - worst case

In each recursion step, we call partition with one item less.

The total will be:

$$
(n - 1) + (n - 2) + \dots + 1 = \frac{n(n - 1)}{2} = \Theta(n^2)
$$

Note: the worst case can be expressed as the following recurrence formula:

$$
T(n) = \underbrace{n - 1}_{\text{partition}} + \underbrace{T(n - 1)}_{\text{the items before the pivot}}
$$

## Quickselect: running time {.fast-forward}

**The best case**: the pivot in the middle every time.

::: {.r-stack}
![](media/quickselect_best/best_00.svg){width=100%}

![](media/quickselect_best/best_01.svg){.fragment width=100%}

![](media/quickselect_best/best_02.svg){.fragment width=100%}

![](media/quickselect_best/best_03.svg){.fragment width=100%}
:::

## Quickselect: running time - best case

In each recursion step, we call partition with half of the items.

The total will be (less than):

$$
n + \frac{n}{2} + \frac{n}{4} + \dots + 1 = n \left(1 + \frac{1}{2} + \frac{1}{4} + \dots\right) < 2n = \Theta(n)
$$

[Less than, since partition on an array of length $n$ requires $n - 1$ comparisons.]{.note}

Note: the best case can be expressed as the following recurrence formula:

$$
T(n) = \underbrace{n - 1}_{\text{partition}} + \underbrace{T\big(\tfrac{n}{2}\big)}_{\text{one half}}
$$

## Quickselect: the average case

**An intuitive approach**: two assumptions.

1. The bigger part has about $\frac{3}{4}n$ items. [The average case, as in quicksort.]{.note}
2. The answer is always in the bigger part. [Like the worst case.]{.note}

## Quickselect: the average case

**Assumption 1**: the bigger part (green), for $n = 8$, as in quicksort.

![](media/quicksort_bigger/bigger_04.svg){height=480px}

## Quickselect: the average case {.fast-forward}

**Both assumptions**: the bigger part has about $\frac{3}{4}$ of the items, and the answer is always in it:

::: {.r-stack}
![](media/quickselect_average/average_00.svg){width=100%}

![](media/quickselect_average/average_01.svg){.fragment width=100%}

![](media/quickselect_average/average_02.svg){.fragment width=100%}

![](media/quickselect_average/average_03.svg){.fragment width=100%}

![](media/quickselect_average/average_04.svg){.fragment width=100%}
:::

## Quickselect: running time - average case

In each recursion step, we call partition with about $\frac{3}{4}$ of the items.

A reminder, the geometric series: for $|q| < 1$,

$$
1 + q + q^2 + q^3 + \dots = \frac{1}{1 - q}
$$

With $q = \frac{3}{4}$, the total will be (about):

$$
\begin{aligned}
n + \frac{3}{4}n + \left(\frac{3}{4}\right)^2 n + \dots
&= n \left(1 + \frac{3}{4} + \left(\frac{3}{4}\right)^2 + \dots\right) \\
&= n \cdot \frac{1}{1 - \frac{3}{4}} = 4n = \Theta(n)
\end{aligned}
$$

[Not a proof: we assumed the answer is always in the bigger part.]{.note}

## Quickselect: running time - average case

Note: the average case can be expressed as the following recurrence formula:

$$
T(n) \approx \underbrace{n}_{\text{partition}} + \underbrace{T\big(\tfrac{3}{4}n\big)}_{\text{the bigger part}}
$$

## Why linear on average?

The idea of the proof:

- Call a pivot **good** if it lands in the middle half: between $\frac{n}{4}$ and $\frac{3n}{4}$ in the sorted order.
  Half of the items are good pivots.
- After a good pivot, at most $\frac{3}{4}\,n$ items are left.
- Like tossing a coin until it shows heads: on average **2** partitions until a good pivot, each at most $n$ steps.

$$
T(n) \;\le\; 2n + T\!\left(\tfrac{3}{4}\,n\right) \;\le\; 2n \left(1 + \tfrac{3}{4} + \left(\tfrac{3}{4}\right)^2 + \dots\right) \;=\; 2n \cdot 4 \;=\; 8n
$$

So the average is $\Theta(n)$: the median in **linear time**, without sorting.
Less is impossible: every item has to be looked at.

## Quicksort vs quickselect

| | quicksort | quickselect |
|---|---|---|
| result | the whole list, sorted | one item: index $k$ of the sorted list |
| calls after a partition | two | one |
| average case | $\Theta(n \log n)$ | $\Theta(n)$ |
| worst case | $\Theta(n^2)$ | $\Theta(n^2)$ |

- A linear worst case is possible too (the "median of medians" algorithm, 1973), but it is beyond this course.
- In Python, `sorted(a)[k]` was faster than our `quick_select` in our measurements (up to 1.6 million items),
  because `sorted` is written in C. Constants matter (see "Constants still matter in practice").

# Heaps

## A heap {.fast-forward}

A heap is a regular array, in which we define a "parent-children" relationship between the items as follows:

::: {.r-stack}
![](media/heap_list/list_00.svg){width=100%}

![](media/heap_list/list_01.svg){.fragment fragment-index=1 width=100%}

![](media/heap_list/list_02.svg){.fragment fragment-index=2 width=100%}

![](media/heap_list/list_03.svg){.fragment fragment-index=3 width=100%}

![](media/heap_list/list_04.svg){.fragment fragment-index=4 width=100%}

::: {.fragment .stack-caption fragment-index=4 style="padding-top: 10.5%"}
Another way to look at it: a tree.
:::
:::

## Binary trees: terminology

![](media/heap_words/words_00.svg){width=100%}

A **complete** binary tree: every level is full, except maybe the last, which is filled from the left.

## A tree in a list {.fast-forward}

::: {.r-stack}
![](media/heap_array/array_00.svg){width=100%}

![](media/heap_array/array_01.svg){.fragment width=100%}

![](media/heap_array/array_02.svg){.fragment width=100%}
:::

## Parent and child indexes

```python
def parent(i):
    return (i - 1) // 2

def left(i):
    return 2 * i + 1

def right(i):
    return 2 * i + 2
```

No links between the nodes, no extra memory: the tree is only a way of **looking at** the list.

## Why are these formulas correct? {.fast-forward}

::: {.r-stack}
![](media/heap_children/children_00.svg){width=100%}

![](media/heap_children/children_01.svg){.fragment fragment-index=1 width=100%}

![](media/heap_children/children_02.svg){.fragment fragment-index=2 width=100%}

![](media/heap_children/children_03.svg){.fragment fragment-index=3 width=100%}
:::

::: {.fragment fragment-index=3}
- The $i$ items before `a[i]` have $2i$ children, `a[1]` ... `a[2i]`. Next come the children of `a[i]`: `a[2i + 1]` and `a[2i + 2]`.
- `parent` goes back: `(2i + 1 - 1) // 2` and `(2i + 2 - 1) // 2` are both `i`.
:::

## The height of the tree {.fast-forward}

::: {.r-stack}
![](media/heap_height/height_00.svg){width=95%}

![](media/heap_height/height_01.svg){.fragment width=95%}

![](media/heap_height/height_02.svg){.fragment width=95%}
:::

$$
2^h \;\le\; n \;\le\; 2^{h+1} - 1 \qquad\Longrightarrow\qquad h = \lfloor \log_2 n \rfloor
$$

## Max-heap {.fast-forward}

::: {.r-stack}
![](media/heap_check/check_00.svg){width=100%}

![](media/heap_check/check_01.svg){.fragment width=100%}

![](media/heap_check/check_02.svg){.fragment width=100%}

![](media/heap_check/check_03.svg){.fragment width=100%}
:::

## Is it a max-heap?

```python
def is_max_heap(a, key=lambda x: x):
    """True if every item is <= its parent (by key)."""
    for i in range(1, len(a)):
        if key(a[i]) > key(a[parent(i)]):
            return False
    return True
```

A **min-heap** is the same, upside down: every item is $\le$ its children, and `a[0]` is the smallest.

## Build a heap from any array

Assume for now that we have `sift_down(a, i, n)`: it fixes `a[i]`, if both of its subtrees are max-heaps.

```python
def build_heap(a):
    n = len(a)
    for i in range(n // 2 - 1, -1, -1):   # from the last parent back
        sift_down(a, i, n)
```

![](media/heap_build_order/build_order_00.svg){width=68%}

## Sift down: what it does {.fast-forward}

::: {.r-stack}
![](media/heap_sift_contract/sift_contract_00.svg){width=100%}

![](media/heap_sift_contract/sift_contract_01.svg){.fragment width=100%}
:::

`sift_down(a, i, n)` assumes that both subtrees of `a[i]` are max-heaps, and fixes the root, `a[i]`.

## Same functions, other names

| | moves one item down | builds a heap |
|---|---|---|
| this course | `sift_down` | `build_heap` |
| Cormen et al., *Introduction to Algorithms* | MAX-HEAPIFY | BUILD-MAX-HEAP |
| Wikipedia, "Heapsort" | `siftDown` | `heapify` |
| Python's `heapq` (a min-heap) | `_siftup` (internal) | `heapify` |
| Nadav Aharoni | `fix_heap_root` | `build_heap` |

[Careful: `heapq._siftup` moves the item **down**, toward the leaves.]{.small}

## Sift down: step by step {.fast-forward}

::: {.r-stack}
![](media/heap_sift_down/sift_down_00.svg){width=100%}

![](media/heap_sift_down/sift_down_01.svg){.fragment width=100%}

![](media/heap_sift_down/sift_down_02.svg){.fragment width=100%}

![](media/heap_sift_down/sift_down_03.svg){.fragment width=100%}

![](media/heap_sift_down/sift_down_04.svg){.fragment width=100%}
:::

## Sift down: code

```python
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
```

Why the **larger** child? It becomes the parent of the other child.

## Sift down: how many steps?

![](media/heap_sift_path/sift_path_00.svg){width=100%}

$O(\log n)$. [\* Textbooks call it **heapify**. Python's `heapq.heapify` is something else: it builds a whole heap.]{.small}

## Build a heap \*

![](media/heap_build_order/build_order_00.svg){width=100%}

## Build a heap: code

```python
def build_heap(a, key=lambda x: x):
    """Turn the list a into a max-heap, in place."""
    n = len(a)
    for i in range(n // 2 - 1, -1, -1):   # from the last parent
        sift_down(a, i, n, key)
```

When we reach `a[i]`, both of its subtrees are already max-heaps: just what `sift_down` needs.

## Build a heap: step by step {.fast-forward}

::: {.r-stack}
![](media/heap_build/build_00.svg){width=100%}

![](media/heap_build/build_01.svg){.fragment width=100%}

![](media/heap_build/build_02.svg){.fragment width=100%}

![](media/heap_build/build_03.svg){.fragment width=100%}

![](media/heap_build/build_04.svg){.fragment width=100%}

![](media/heap_build/build_05.svg){.fragment width=100%}

![](media/heap_build/build_06.svg){.fragment width=100%}

![](media/heap_build/build_07.svg){.fragment width=100%}

![](media/heap_build/build_08.svg){.fragment width=100%}

![](media/heap_build/build_09.svg){.fragment width=100%}

![](media/heap_build/build_10.svg){.fragment width=100%}

![](media/heap_build/build_11.svg){.fragment width=100%}

![](media/heap_build/build_12.svg){.fragment width=100%}
:::

## Build a heap: how many steps?

$\frac{n}{2}$ calls to `sift_down`, each $O(\log n)$: $\;O(n \log n)$. But most items are near the bottom:

![](media/heap_build_cost/build_cost_00.svg){width=100%}

## Build a heap: $\Theta(n)$

A full tree of height $h$, $n = 2^{h+1} - 1$: $2^{h-k}$ items can move down $k$ levels.

$$
\text{swaps} \;\le\; \sum_{k=1}^{h} k \cdot 2^{h-k} \;=\; 2^h \sum_{k=1}^{h} \frac{k}{2^k} \;<\; 2^h \cdot 2 \;=\; n + 1
$$

$$
\begin{aligned}
\tfrac{1}{2} + \tfrac{2}{4} + \tfrac{3}{8} + \tfrac{4}{16} + \dots
&= \left(\tfrac{1}{2} + \tfrac{1}{4} + \tfrac{1}{8} + \dots\right) + \left(\tfrac{1}{4} + \tfrac{1}{8} + \dots\right) + \left(\tfrac{1}{8} + \dots\right) + \dots \\
&= 1 + \tfrac{1}{2} + \tfrac{1}{4} + \dots \;=\; 2
\end{aligned}
$$

So `build_heap` makes fewer than $n$ swaps: $\Theta(n)$.

# Heap sort

## Heap sort: idea {.fast-forward}

::: {.r-stack}
![](media/heap_sort_idea/sort_idea_00.svg){width=100%}

![](media/heap_sort_idea/sort_idea_01.svg){.fragment width=100%}

![](media/heap_sort_idea/sort_idea_02.svg){.fragment width=100%}

![](media/heap_sort_idea/sort_idea_03.svg){.fragment width=100%}

![](media/heap_sort_idea/sort_idea_04.svg){.fragment width=100%}

![](media/heap_sort_idea/sort_idea_05.svg){.fragment width=100%}
:::

## Heap sort: step by step {.fast-forward}

::: {.r-stack}
![](media/heap_sort/sort_00.svg){width=100%}

![](media/heap_sort/sort_01.svg){.fragment width=100%}

![](media/heap_sort/sort_02.svg){.fragment width=100%}

![](media/heap_sort/sort_03.svg){.fragment width=100%}

![](media/heap_sort/sort_04.svg){.fragment width=100%}

![](media/heap_sort/sort_05.svg){.fragment width=100%}

![](media/heap_sort/sort_06.svg){.fragment width=100%}

![](media/heap_sort/sort_07.svg){.fragment width=100%}

![](media/heap_sort/sort_08.svg){.fragment width=100%}

![](media/heap_sort/sort_09.svg){.fragment width=100%}

![](media/heap_sort/sort_10.svg){.fragment width=100%}

![](media/heap_sort/sort_11.svg){.fragment width=100%}

![](media/heap_sort/sort_12.svg){.fragment width=100%}

![](media/heap_sort/sort_13.svg){.fragment width=100%}

![](media/heap_sort/sort_14.svg){.fragment width=100%}

![](media/heap_sort/sort_15.svg){.fragment width=100%}

![](media/heap_sort/sort_16.svg){.fragment width=100%}

![](media/heap_sort/sort_17.svg){.fragment width=100%}

![](media/heap_sort/sort_18.svg){.fragment width=100%}

![](media/heap_sort/sort_19.svg){.fragment width=100%}

![](media/heap_sort/sort_20.svg){.fragment width=100%}

![](media/heap_sort/sort_21.svg){.fragment width=100%}

![](media/heap_sort/sort_22.svg){.fragment width=100%}

![](media/heap_sort/sort_23.svg){.fragment width=100%}

![](media/heap_sort/sort_24.svg){.fragment width=100%}

![](media/heap_sort/sort_25.svg){.fragment width=100%}

![](media/heap_sort/sort_26.svg){.fragment width=100%}

![](media/heap_sort/sort_27.svg){.fragment width=100%}

![](media/heap_sort/sort_28.svg){.fragment width=100%}

![](media/heap_sort/sort_29.svg){.fragment width=100%}

![](media/heap_sort/sort_30.svg){.fragment width=100%}

![](media/heap_sort/sort_31.svg){.fragment width=100%}

![](media/heap_sort/sort_32.svg){.fragment width=100%}

![](media/heap_sort/sort_33.svg){.fragment width=100%}

![](media/heap_sort/sort_34.svg){.fragment width=100%}

![](media/heap_sort/sort_35.svg){.fragment width=100%}

![](media/heap_sort/sort_36.svg){.fragment width=100%}

![](media/heap_sort/sort_37.svg){.fragment width=100%}

![](media/heap_sort/sort_38.svg){.fragment width=100%}

![](media/heap_sort/sort_39.svg){.fragment width=100%}

![](media/heap_sort/sort_40.svg){.fragment width=100%}

![](media/heap_sort/sort_41.svg){.fragment width=100%}

![](media/heap_sort/sort_42.svg){.fragment width=100%}

![](media/heap_sort/sort_43.svg){.fragment width=100%}

![](media/heap_sort/sort_44.svg){.fragment width=100%}

![](media/heap_sort/sort_45.svg){.fragment width=100%}

![](media/heap_sort/sort_46.svg){.fragment width=100%}

![](media/heap_sort/sort_47.svg){.fragment width=100%}

![](media/heap_sort/sort_48.svg){.fragment width=100%}
:::

## Heap sort: code

```python
def heap_sort(a, key=lambda x: x):
    """Sort a in place."""
    build_heap(a, key)
    for end in range(len(a) - 1, 0, -1):
        a[0], a[end] = a[end], a[0]   # the largest: to its final place
        sift_down(a, 0, end, key)     # the heap is now a[0:end]
```

`sift_down(a, 0, end, key)`: the heap is `a[0:end]`; the sorted part `a[end:]` is not touched.

## Heap sort: running time

$$
\underbrace{\Theta(n)}_{\texttt{build_heap}} \;+\; \underbrace{(n - 1) \cdot O(\log n)}_{n - 1 \text{ calls to } \texttt{sift_down}} \;=\; O(n \log n)
$$

- In the **worst case** too, unlike quicksort.
- In practice slower than quicksort and merge sort (`code/heap_sort.py`):
  two comparisons per level, and jumps from `a[i]` to `a[2 * i + 1]`, far away in a large list.

## Heap sort: memory and stability

- **Memory**: in place, no recursion: $\Theta(1)$ extra memory.
- **Not stable**: the swaps move items over long distances.

```python
a = [(1, "a"), (1, "b"), (0, "c")]
heap_sort(a, key=lambda r: r[0])
print(a)        # [(0, 'c'), (1, 'b'), (1, 'a')]: 'b' is now before 'a'
```

## Sorting: summary

| | best case | average case | worst case | extra memory | stable |
|---|---|---|---|---|---|
| insertion sort | $\Theta(n)$ | $\Theta(n^2)$ | $\Theta(n^2)$ | $\Theta(1)$ | yes |
| merge sort | $\Theta(n \log n)$ | $\Theta(n \log n)$ | $\Theta(n \log n)$ | $\Theta(n)$ | yes |
| quicksort | $\Theta(n \log n)$ | $\Theta(n \log n)$ | $\Theta(n^2)$ | $\Theta(\log n)$ to $\Theta(n)$ | no |
| heap sort | $\Theta(n \log n)$ | $\Theta(n \log n)$ | $\Theta(n \log n)$ | $\Theta(1)$ | no |

[Heap sort's best case is for distinct keys. If all the keys are equal, `sift_down` never swaps: $\Theta(n)$.]{.small}

# Sorting: a lower bound

## Can we sort faster?

Merge sort and heap sort are both $\Theta(n \log n)$ in the worst case.

Can any sort do better?

**Claim:**\
Every sort that works by comparisons (`key(x) <= key(y)`) is $\Omega(n \log n)$ in the worst case.

All the sorting algorithms we saw use comparisons.

There are also algorithms that sort without comparisons.

They usually make assumptions about the data. For example, counting sort.

## Sorting is finding the right permutation

The input can be in any order. To sort it, we must find out which:

![](media/lower_bound_orders/orders_00.svg){width=100%}

3 items: $3! = 6$ permutations. $\;n$ items: $n!$ permutations.

## How many comparisons? {.fast-forward}

Each comparison splits the permutations that are still possible into two groups.
In the **worst case** we stay with the larger group: at least half.

::: {.r-stack}
![](media/lower_bound_halving/halving_00.svg){width=100%}

![](media/lower_bound_halving/halving_01.svg){.fragment width=100%}

![](media/lower_bound_halving/halving_02.svg){.fragment width=100%}

![](media/lower_bound_halving/halving_03.svg){.fragment width=100%}
:::

::: {.fragment}
After $k$ comparisons, at least $\frac{n!}{2^k}$ are left. We can stop only when one is left:

$$
\frac{n!}{2^k} \le 1 \qquad\Longrightarrow\qquad k \ge \log_2 n!
$$
:::

## A decision tree {.fast-forward}

Every comparison sort has a decision tree. An example for 3 items:

::: {.r-stack}
![](media/decision_tree/tree_3_00.svg){width=95%}

![](media/decision_tree/tree_3_01.svg){.fragment width=95%}

![](media/decision_tree/tree_3_02.svg){.fragment width=95%}

![](media/decision_tree/tree_3_03.svg){.fragment width=95%}
:::

::: {.fragment}
Worst case: $6 \to 3 \to 2 \to 1$ permutations, 3 comparisons. $\;\log_2 6 \approx 2.58$, so 2 are never enough.
:::

## The proof

![](media/lower_bound_leaves/leaves_00.svg){width=85%}

$$
n! \;\le\; \text{leaves} \;\le\; 2^h \qquad\Longrightarrow\qquad h \;\ge\; \log_2 n!
$$

$h$: the comparisons on the longest path, the worst case.

## How big is $\log_2 n!$?

![](media/lower_bound_factors/factors_00.svg){width=70%}

$$
n! \ge \left(\tfrac{n}{2}\right)^{n/2} \;\Longrightarrow\; \log_2 n! \;\ge\; \tfrac{n}{2} \log_2 \tfrac{n}{2} \;=\; \tfrac{n}{2} \left(\log_2 n - 1\right) \;\ge\; \tfrac{n}{4} \log_2 n
$$

(the last step for $n \ge 4$, where $\log_2 n \ge 2$).

And $n! \le n^n$, so $\log_2 n! \le n \log_2 n$. Together: $\log_2 n! = \Theta(n \log n)$.

## What it means

- Merge sort and heap sort are **optimal**: no comparison sort beats $\Theta(n \log n)$ in the worst case.
  (Nor on average, so quicksort is optimal on average; without proof.)
- To sort faster, do more than compare. Grades from 0 to 100: count how many times each grade appears,
  then write them out in order, $\Theta(n)$ (**counting sort**, not in this course).

# Priority queues

## The largest item, again and again

Again and again: take the item with the **highest priority**, while new items keep arriving
(the most urgent patient, the next job of a printer, the earliest event of a simulation).

| | insert | remove the largest |
|---|---|---|
| unsorted list | $\Theta(1)$: `append` | $\Theta(n)$: search all the items |
| sorted list | $\Theta(n)$: shift items to make room | $\Theta(1)$: `pop()` the last item |
| **heap** | $O(\log n)$ | $O(\log n)$ |

## Priority queue

**push** an item, **pop** the largest. With a max-heap in a list, both are $O(\log n)$:
one path between a leaf and the root.

## Push: sift up {.fast-forward}

::: {.r-stack}
![](media/heap_sift_up/sift_up_00.svg){width=100%}

![](media/heap_sift_up/sift_up_01.svg){.fragment width=100%}

![](media/heap_sift_up/sift_up_02.svg){.fragment width=100%}

![](media/heap_sift_up/sift_up_03.svg){.fragment width=100%}

![](media/heap_sift_up/sift_up_04.svg){.fragment width=100%}
:::

## Pop {.fast-forward}

::: {.r-stack}
![](media/heap_pop/pop_00.svg){width=100%}

![](media/heap_pop/pop_01.svg){.fragment width=100%}

![](media/heap_pop/pop_02.svg){.fragment width=100%}

![](media/heap_pop/pop_03.svg){.fragment width=100%}

![](media/heap_pop/pop_04.svg){.fragment width=100%}

![](media/heap_pop/pop_05.svg){.fragment width=100%}
:::

## Push and pop: the code

```python
def sift_up(a, i, key=lambda x: x):
    """a is a max-heap, except that a[i] may be larger than its parent."""
    while i > 0 and key(a[i]) > key(a[parent(i)]):
        a[i], a[parent(i)] = a[parent(i)], a[i]
        i = parent(i)

def heap_push(a, item, key=lambda x: x):
    a.append(item)
    sift_up(a, len(a) - 1, key)

def heap_pop(a, key=lambda x: x):
    a[0], a[-1] = a[-1], a[0]        # the largest goes to the end
    largest = a.pop()
    sift_down(a, 0, len(a), key)
    return largest
```

## Heaps: summary

| operation | running time |
|---|---|
| the largest item, `a[0]` | $\Theta(1)$ |
| push (`sift_up`) | $O(\log n)$ |
| pop (`sift_down`) | $O(\log n)$ |
| `build_heap` | $\Theta(n)$ |
| heap sort | $O(n \log n)$ |
| search for any other item | $\Theta(n)$: a heap is not sorted |

## In Python: `heapq`

`heapq` uses a **min-heap** in a list: `h[0]` is the **smallest** item.

```python
import heapq

h = []
for x in [5, 12, 3, 8, 20, 1]:
    heapq.heappush(h, x)
print(h, h[0])                                # [1, 8, 3, 12, 20, 5] 1
print([heapq.heappop(h) for _ in range(6)])   # [1, 3, 5, 8, 12, 20]

a = [6, 3, 9, 1, 8, 2, 7, 5, 4, 10]
heapq.heapify(a)            # build_heap, in place: Theta(n)
```

For a max-heap, push `-x`, and take the minus back off after the pop.

## `heapq`: priorities

`heapq` has no `key` parameter: push tuples, `(priority, item)`. Tuples compare by their first item, then the next.

```python
tasks = []
heapq.heappush(tasks, (2, "write the report"))
heapq.heappush(tasks, (1, "fix the server"))
heapq.heappush(tasks, (3, "answer emails"))
while tasks:
    priority, name = heapq.heappop(tasks)
    print(priority, name)
```

```
1 fix the server
2 write the report
3 answer emails
```

## `heapq`: the $k$ smallest

```python
heapq.nsmallest(3, scientists, key=lambda s: s[2])   # Galilei, Newton, Faraday
heapq.nlargest(3, scientists, key=lambda s: s[2])    # Sagan, Hawking, Franklin
```

The 3 earliest scientists, without sorting the whole list. These do take a `key`.

## Merging $k$ sorted lists {.fast-forward}

$k$ sorted lists, $n$ items in all: for example, the log files of $k$ servers, each sorted by time.

::: {.r-stack}
![](media/heap_merge/merge_00.svg){width=100%}

![](media/heap_merge/merge_01.svg){.fragment width=100%}

![](media/heap_merge/merge_02.svg){.fragment width=100%}

![](media/heap_merge/merge_03.svg){.fragment width=100%}

![](media/heap_merge/merge_04.svg){.fragment width=100%}

![](media/heap_merge/merge_05.svg){.fragment width=100%}

![](media/heap_merge/merge_06.svg){.fragment width=100%}

![](media/heap_merge/merge_07.svg){.fragment width=100%}

![](media/heap_merge/merge_08.svg){.fragment width=100%}

![](media/heap_merge/merge_09.svg){.fragment width=100%}

![](media/heap_merge/merge_10.svg){.fragment width=100%}
:::

## Merging $k$ sorted lists: the code

```python
def merge_k(lists, key=lambda x: x):
    heap = []                  # (key, list number, index in the list)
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
```

The list number `j` breaks ties, so two items are never compared themselves.

## Merging $k$ lists: the cost

- `merge_k` and `heapq.merge`: each item is pushed once and popped once, on a heap of at most $k$ items: $\Theta(n \log k)$.
- Merging two lists at a time: the result so far is copied again in each of the $k$ merges: $\Theta(n k)$.
- `sorted` on all the items, $O(n \log n)$, is still the fastest in practice: it is written in C, and it finds the sorted runs.
  `heapq.merge` returns the items one at a time, for lists too large for memory.

{{< include ../topics/100-arrays/_slides.md >}}

{{< include ../topics/110-linked-lists/_slides.md >}}

{{< include ../topics/120-stacks-queues/_slides.md >}}

