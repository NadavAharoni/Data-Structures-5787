# Data structures: two kinds

## Physical and logical

**Physical data structure**: how the data is laid out in memory.

. . .

**Logical data structure**: which operations we can do with the data.

. . .

A logical data structure is **implemented** using a physical one.

## Today

| Physical | Logical |
|---|---|
| array | stack |
| linked list | queue |
| | deque |

## A word about names

In Python, what is called a `list` is really an **array**.

. . .

A **linked list** is a different data structure.

. . .

Today we say **array (Python `list`)** or **linked list**, never just "list".

# Arrays

## Memory

Memory is a long row of numbered bytes. The number of a byte is its **address**.

![](/topics/100-arrays/media/memory.svg){width=100%}

## Array

An **array** is **one contiguous block** of memory, divided into **slots of equal size**.

![](/topics/100-arrays/media/array.svg){width=100%}

The number of a slot is its **index**: $0, 1, \ldots, n-1$.

## Finding item $i$

![](/topics/100-arrays/media/address.svg){width=100%}

If every slot takes $s$ bytes:

$$\text{address}(a[i]) = \text{start} + i \cdot s$$

## Access takes $O(1)$ time

Here $\text{start} = 1000$ and $s = 8$:

$$\text{address}(a[3]) = 1000 + 3 \cdot 8 = 1024$$

. . .

One multiplication and one addition, for **any** $i$ and any length $n$.

## What is in a slot?

Two possibilities:

1. **The data itself**: an array of structs.

2. **A reference** to the data (its address): an array of references.

## Array of structs

The data is **inside** the array.

![](/topics/100-arrays/media/structs.svg){width=100%}

This is the basic array in C: every slot holds a whole record.

## Array of references

The array holds only **addresses**. The data is somewhere else.

![](/topics/100-arrays/media/references.svg){width=100%}

## A Python `list` is an array of references

```python
a = ["Noether", 1915, 3.5]
```

![](/topics/100-arrays/media/mixed.svg){width=100%}

## Different types, different sizes

![](/topics/100-arrays/media/mixed.svg){width=100%}

To hold objects of different types and sizes, the array **must** hold references.

Moving an item moves only its reference, 8 bytes.

## Two slots, one object

```python
x = [1, 2]
a = [x, x]
```

![](/topics/100-arrays/media/shared_1.svg){width=100%}

## Two slots, one object: a change

```python
x.append(3)
print(a)        # [[1, 2, 3], [1, 2, 3]]
```

![](/topics/100-arrays/media/shared_2.svg){width=100%}

## An array that holds the numbers themselves

The `array` module of Python:

```python
from array import array

numbers = array("q", [10, 20, 30])   # "q": integers of 8 bytes
a = [10, 20, 30]                     # a Python list
```

All the items of an `array` must have the same type.

## `array` and `list`

![](/topics/100-arrays/media/ints.svg){width=85%}

## One million integers

```python
import sys
from array import array

a = []
numbers = array("q")
for i in range(1_000_000):
    a.append(i)
    numbers.append(i)

print(sys.getsizeof(a))         # the array of references
print(sys.getsizeof(numbers))   # the array of integers
```

`sys.getsizeof(a)` does **not** count the objects that `a` refers to.

## One million integers: memory

| | Array (Python `list`) | `array("q")` |
|---|---:|---:|
| the block | 8.4 MB | 8.2 MB |
| integer objects | 28 MB | none |
| **total** | **about 36 MB** | **about 8 MB** |

# Growing an array

## The array is full

We want to append 12. The memory right after the array is used by other data.

::: {.r-stack}
![](/topics/100-arrays/media/grow_0.svg){width=100%}

![](/topics/100-arrays/media/grow_1.svg){.fragment width=100%}

![](/topics/100-arrays/media/grow_2.svg){.fragment width=100%}

![](/topics/100-arrays/media/grow_3.svg){.fragment width=100%}

![](/topics/100-arrays/media/grow_4.svg){.fragment width=100%}

![](/topics/100-arrays/media/grow_5.svg){.fragment width=100%}

![](/topics/100-arrays/media/grow_6.svg){.fragment width=100%}

![](/topics/100-arrays/media/grow_7.svg){.fragment width=100%}
:::

## Growing: the steps

1. Allocate a **new, bigger** block.

2. **Copy** all the items.

3. Write the new item.

4. Free the old block.

## The cost of one `append`

If there is a free slot, it takes $O(1)$ time.

. . .

If the array is full, we copy $n$ items, so it takes $O(n)$ time.

. . .

**How much bigger** should the new block be?

## Idea 1: one more slot each time

Every `append` copies all the items that are already there:

$$0 + 1 + 2 + \cdots + (n-1)$$

. . .

$$= \frac{n(n-1)}{2} = \Theta(n^2)$$

## Idea 2: $k$ more slots each time

We copy only once in every $k$ appends. With $n = mk$:

$$k + 2k + 3k + \cdots + (m-1)k$$

. . .

$$= k \cdot \frac{(m-1)m}{2} = \frac{n(n-k)}{2k}$$

. . .

For a constant $k$ this is still $\Theta(n^2)$.

## Idea 3: double the size

![](/topics/100-arrays/media/doubling.svg){width=100%}

[Yellow: copied from the previous block.]{.note}

## Doubling: how many copies?

The array is copied when its size is $1, 2, 4, \ldots, 2^k$, where $2^k < n$.

. . .

$$\text{copies} = 1 + 2 + 4 + \cdots + 2^k = 2^{k+1} - 1$$

. . .

$$2^{k+1} - 1 < 2 \cdot 2^k < 2n$$

## Amortized running time

$n$ appends make $n$ writes and fewer than $2n$ copies. That is fewer than $3n$ steps in total.

. . .

So **on average over the $n$ operations**, one `append` takes fewer than $3$ steps. That is $O(1)$.

. . .

This is called **$O(1)$ amortized time**.

## Amortized: what it does and does not say

It **does** say: any $n$ appends take $O(n)$ time **in total**.

. . .

It **does not** say that every `append` is fast: a single one can take $O(n)$ time.

. . .

No randomness and no "typical input": it is true for **every** run.

## Any factor $r > 1$ works

Each block is $r$ times bigger than the previous one. The last copy has $m < n$ items:

$$\text{copies} \le m + \frac{m}{r} + \frac{m}{r^2} + \cdots$$

. . .

$$< m \cdot \frac{1}{1 - \frac{1}{r}} = m \cdot \frac{r}{r-1} < \frac{r}{r-1} \cdot n$$

## Time against memory

| factor $r$ | copies, at most about | size of the block after growing |
|---:|---:|---:|
| $2$ | $2n$ | $2 \times$ the items |
| $1.5$ | $3n$ | $1.5 \times$ the items |
| $1.125$ | $9n$ | $1.125 \times$ the items |

A small factor wastes less memory and copies more.

## Length and capacity

![](/topics/100-arrays/media/capacity.svg){width=100%}

**Length**: how many items there are. This is `len(a)`.

**Capacity**: how many slots the block has.

## And Python?

Python does grow the block by a factor, but not by $2$.

The factor is about $1.125$ (CPython, the usual Python).

Let's see it.

## How many slots does `a` have?

```python
bytes_for_slots = sys.getsizeof(a) - sys.getsizeof([])
capacity = bytes_for_slots // 8
```

`sys.getsizeof(a)`: the bytes of the array object of `a`.

`sys.getsizeof([])`: the same for an empty array, the part that is not slots.

Every reference takes 8 bytes, so we divide by 8.

## The function

```python
import sys


def capacity(a):
    bytes_for_slots = sys.getsizeof(a) - sys.getsizeof([])
    return bytes_for_slots // 8     # one reference takes 8 bytes
```

## Print the capacity when it changes

```python
a = []
old_capacity = 0
for i in range(100):
    a.append(i)
    new_capacity = capacity(a)
    if new_capacity != old_capacity:
        print("length:", len(a), " capacity:", new_capacity)
        old_capacity = new_capacity
```

[code/list_capacity.py]{.small}

## The output

```
length: 1  capacity: 4
length: 5  capacity: 8
length: 9  capacity: 16
length: 17  capacity: 24
length: 25  capacity: 32
length: 33  capacity: 40
length: 41  capacity: 52
length: 53  capacity: 64
length: 65  capacity: 76
length: 77  capacity: 92
length: 93  capacity: 108
```

[Python 3.14. Other versions may differ.]{.note}

# Structs or references?

## Growing an array of structs

The **whole structs** are copied: $n \cdot s$ bytes.

![](/topics/100-arrays/media/copy_structs.svg){width=100%}

## Growing an array of references

Only the **references** are copied: $n \cdot 8$ bytes. The objects do not move.

![](/topics/100-arrays/media/copy_references.svg){width=90%}

## Swapping two items

Array of structs: move $s$ bytes for each item.

Array of references: swap two references, 8 bytes each, however big the objects are.

. . .

This matters when we sort.

## A pointer into an array of structs

`p` holds the address of an item (as in C). Then the array grows:

![](/topics/100-arrays/media/dangling.svg){width=100%}

The items moved. `p` still points to the old, freed block.

## Going over all the items: structs

The processor reads memory in blocks of 64 bytes, and keeps them in a fast memory, the **cache**.

![](/topics/100-arrays/media/cache_structs.svg){width=100%}

One read brings several neighboring items.

## Going over all the items: references

The references are neighbors. The objects may be anywhere.

![](/topics/100-arrays/media/cache_references.svg){width=100%}

## Comparison

| | Array of structs | Array of references |
|---|---|---|
| Access `a[i]` | direct | one more step |
| Memory | compact | references and objects |
| Going over all items | usually faster | usually slower |
| Growing, swapping | moves whole structs | moves references |
| Pointer to an item, after growing | not valid | still valid |

Both: access by index in $O(1)$, `append` in $O(1)$ amortized.

# What is expensive in an array?

## Insert at front

We want to put 99 before the first item. First, every item must move:

::: {.r-stack}
![](/topics/100-arrays/media/insert_front_0.svg){width=100%}

![](/topics/100-arrays/media/insert_front_1.svg){.fragment width=100%}

![](/topics/100-arrays/media/insert_front_2.svg){.fragment width=100%}

![](/topics/100-arrays/media/insert_front_3.svg){.fragment width=100%}

![](/topics/100-arrays/media/insert_front_4.svg){.fragment width=100%}

![](/topics/100-arrays/media/insert_front_5.svg){.fragment width=100%}
:::

## Running times of an array

| Operation | Time |
|---|---|
| read or write `a[i]` | $O(1)$ |
| `append` (insert at the end) | $O(1)$ amortized |
| delete the last item | $O(1)$ amortized |
| insert at the front | $O(n)$ |
| delete the first item | $O(n)$ |
| search for a value (unsorted) | $O(n)$ |

. . .

Can we insert at the front **without moving** the other items?
