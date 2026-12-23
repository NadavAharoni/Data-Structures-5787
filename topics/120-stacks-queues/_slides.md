# Stacks, queues, deques

## Logical data structures

A **logical** data structure says **which operations** we can do, and what they return.

. . .

It does not say how the data is laid out in memory.

. . .

For each one we will ask: **array or linked list**, and what does each operation cost?

# Stack

## Stack

:::: {.columns}
::: {.column width="55%"}
The last item that went in is the first to come out.

**LIFO**: last in, first out.

In a pile of plates, too, we add and take only at the **top**.
:::

::: {.column width="45%"}
![](/topics/120-stacks-queues/media/stack_vertical.svg){width=100%}
:::
::::

## Operations

| Operation | What it does |
|---|---|
| `push(value)` | add an item at the top |
| `pop()` | remove the top item and return it |
| `top()` | return the top item, without removing it |
| `is_empty()` | is there no item? |

## `push` and `pop`

`push("A")`, `push("B")`, `push("C")`, `pop()`, `push("D")`

::: {.r-stack}
![](/topics/120-stacks-queues/media/stack_0.svg){width=100%}

![](/topics/120-stacks-queues/media/stack_1.svg){.fragment width=100%}

![](/topics/120-stacks-queues/media/stack_2.svg){.fragment width=100%}

![](/topics/120-stacks-queues/media/stack_3.svg){.fragment width=100%}

![](/topics/120-stacks-queues/media/stack_4.svg){.fragment width=100%}

![](/topics/120-stacks-queues/media/stack_5.svg){.fragment width=100%}
:::

## Where is there a stack?

- **Function calls**: the function called last returns first (recursion).
- **Undo**: the last action is undone first.
- **Back** in a browser.

## A stack in an array

```python
class ArrayStack:
    def __init__(self):
        self.items = []

    def push(self, value):
        self.items.append(value)

    def pop(self):
        return self.items.pop()
```

The **top** is the **end** of the array.

## `top` and `is_empty`

```python
class ArrayStack:
    # ...
    def top(self):
        return self.items[-1]

    def is_empty(self):
        return len(self.items) == 0
```

`self.items[-1]` is the last item of the array.

## Cost: stack in an array

`push` and `pop`: $O(1)$ amortized. `top` and `is_empty`: $O(1)$.

. . .

What if the top were at index $0$?

. . .

Every `push` and `pop` would move all the items, so it would take $O(n)$ time.

## A stack in a linked list

The **top** is the **head**.

![](/topics/120-stacks-queues/media/linked_stack.svg){width=100%}

`push`: insert at the front. `pop`: delete the first.

## A stack in a linked list: `LinkedStack`

```python
class LinkedStack:
    def __init__(self):
        self.items = LinkedList()

    def push(self, value):
        self.items.add_first(value)

    def pop(self):
        value = self.items.head.value
        self.items.delete_first()
        return value
```

Every operation is $O(1)$ (worst case, not only amortized).

## Exercise: balanced brackets

Every bracket must be closed, by the same kind, in the right order.

| text | balanced? |
|---|---|
| `(a[0] + b) * {c}` | yes |
| `([)]` | no |
| `((` | no |
| `())` | no |

. . .

```python
def is_balanced(text):
```

## Counting is not enough

```
([)]
```

There are two opening brackets and two closing ones, one of each kind. It is still **not** balanced.

. . .

When we see `)`, the last open bracket is `[`, and they do not match.

. . .

So for every closing bracket we check **which** opening bracket it closes.

## Idea

A closing bracket must match the **last** bracket that is still open.

. . .

The last one in is the first one out, so we use a **stack**.

- We `push` every opening bracket.
- For a closing bracket, we `pop` and check that the two match.
- At the end, the stack must be empty.

## Balanced brackets: checking using a stack

::: {.r-stack}
![](/topics/120-stacks-queues/media/brackets_0.svg){width=100%}

![](/topics/120-stacks-queues/media/brackets_1.svg){.fragment width=100%}

![](/topics/120-stacks-queues/media/brackets_2.svg){.fragment width=100%}

![](/topics/120-stacks-queues/media/brackets_3.svg){.fragment width=100%}

![](/topics/120-stacks-queues/media/brackets_4.svg){.fragment width=100%}

![](/topics/120-stacks-queues/media/brackets_5.svg){.fragment width=100%}

![](/topics/120-stacks-queues/media/brackets_6.svg){.fragment width=100%}
:::

## Not balanced: checking using a stack

::: {.r-stack}
![](/topics/120-stacks-queues/media/mismatch_0.svg){width=100%}

![](/topics/120-stacks-queues/media/mismatch_1.svg){.fragment width=100%}

![](/topics/120-stacks-queues/media/mismatch_2.svg){.fragment width=100%}

![](/topics/120-stacks-queues/media/mismatch_3.svg){.fragment width=100%}

![](/topics/120-stacks-queues/media/mismatch_4.svg){.fragment width=100%}
:::

::: {.fragment}
`)` closes `(`, but the top of the stack is `[`. The text is **not** balanced.
:::

## Matching pairs: a dictionary

```python
opening_of = {
    ")": "(",
    "]": "[",
    "}": "{",
}
```

Each line is one pair. On the left is a closing bracket (the **key**), and on the right is its opening bracket (the **value**).

## Using the dictionary

```python
opening_of[")"]      # "("
opening_of["]"]      # "["

"]" in opening_of    # True:  a closing bracket
"[" in opening_of    # False: not a key
```

. . .

In the solution, we compare what we popped with what should be there.

```python
stack.pop() != opening_of[char]
```

## Balanced brackets: solution {.smaller}

```python
def is_balanced(text):
    opening_of = {
        ")": "(",
        "]": "[",
        "}": "{",
    }
    stack = ArrayStack()
    for char in text:
        if char in "([{":
            stack.push(char)
        elif char in opening_of:
            if stack.is_empty():
                return False            # nothing to close
            if stack.pop() != opening_of[char]:
                return False            # the wrong kind of bracket
    return stack.is_empty()             # nothing is left open
```

There are $n$ characters and each takes $O(1)$ time, so the total is $O(n)$.

# Queue

## Queue

The first item that went in is the first to come out.

**FIFO**: first in, first out.

Like a line at a shop: we join at the **back** and leave from the **front**.

## Operations

| Operation | What it does |
|---|---|
| `enqueue(value)` | add an item at the back |
| `dequeue()` | remove the front item and return it |
| `front()` | return the front item, without removing it |
| `is_empty()` | is there no item? |

## `enqueue` and `dequeue` {.fast-forward}

::: {.r-stack}
![](/topics/120-stacks-queues/media/queue_0.svg){width=100%}

![](/topics/120-stacks-queues/media/queue_1.svg){.fragment width=100%}

![](/topics/120-stacks-queues/media/queue_2.svg){.fragment width=100%}

![](/topics/120-stacks-queues/media/queue_3.svg){.fragment width=100%}

![](/topics/120-stacks-queues/media/queue_4.svg){.fragment width=100%}

![](/topics/120-stacks-queues/media/queue_5.svg){.fragment width=100%}
:::

## Where is there a queue?

- Jobs waiting for a printer.
- Messages waiting to be handled.
- Going over a graph or a tree level by level (semester B).

## A queue in an array: the problem

Add with `append`, remove with `pop(0)`:

::: {.r-stack}
![](/topics/120-stacks-queues/media/pop_front_0.svg){width=100%}

![](/topics/120-stacks-queues/media/pop_front_1.svg){.fragment width=100%}

![](/topics/120-stacks-queues/media/pop_front_2.svg){.fragment width=100%}

![](/topics/120-stacks-queues/media/pop_front_3.svg){.fragment width=100%}

![](/topics/120-stacks-queues/media/pop_front_4.svg){.fragment width=100%}
:::

All the other items move, so `dequeue` takes $O(n)$ time.

## A queue in a linked list

![](/topics/120-stacks-queues/media/linked_queue.svg){width=100%}

Leave from the `head`, join at the `tail`.

## Why not the other way?

Join at the `head` and leave from the `tail`?

. . .

Deleting the last node of a singly linked list takes $O(n)$.

## A queue in a linked list: `LinkedQueue`

```python
class LinkedQueue:
    def __init__(self):
        self.items = LinkedList()

    def enqueue(self, value):
        self.items.add_last(value)

    def dequeue(self):
        value = self.items.head.value
        self.items.delete_first()
        return value
```

Every operation is $O(1)$.

# Circular buffer

## Can an array work after all?

The problem was moving the items.

. . .

**Do not move them.** Move the index of the front instead.

. . .

And when we reach the end of the array, continue at index $0$.

This way of using an array is called a **circular buffer**.

## Two numbers

![](/topics/120-stacks-queues/media/circ_1.svg){width=100%}

`first`: the index of the oldest item. `size`: how many items.

## Modulo

`%` is the remainder of a division. With capacity $6$:

$$4 \bmod 6 = 4, \qquad 6 \bmod 6 = 0, \qquad 7 \bmod 6 = 1$$

. . .

So after index $5$ comes index $0$.

## Where do we write?

The next free slot is `size` places after `first`:

$$\text{index} = (\text{first} + \text{size}) \bmod \text{capacity}$$

## Step by step

Enqueue `A B C D`, dequeue twice, then enqueue `E F G H`.

::: {.r-stack}
![](/topics/120-stacks-queues/media/circ_0.svg){width=100%}

![](/topics/120-stacks-queues/media/circ_1.svg){.fragment width=100%}

![](/topics/120-stacks-queues/media/circ_2.svg){.fragment width=100%}

![](/topics/120-stacks-queues/media/circ_3.svg){.fragment width=100%}

![](/topics/120-stacks-queues/media/circ_4.svg){.fragment width=100%}

![](/topics/120-stacks-queues/media/circ_5.svg){.fragment width=100%}

![](/topics/120-stacks-queues/media/circ_6.svg){.fragment width=100%}

![](/topics/120-stacks-queues/media/circ_7.svg){.fragment width=100%}
:::

## The same array, as a ring

![](/topics/120-stacks-queues/media/ring.svg){width=75%}

The memory is a straight array. "Circular" is how we move over the indexes.

## A circular queue: `CircularQueue`

```python
class CircularQueue:
    def __init__(self, capacity):
        self.items = [None] * capacity
        self.first = 0      # the index of the oldest item
        self.size = 0       # how many items are in the queue
```

`[None] * capacity` is an array with `capacity` slots.

## `enqueue`

```python
class CircularQueue:
    # ...
    def enqueue(self, value):
        if self.size == len(self.items):
            raise OverflowError("the queue is full")
        index = (self.first + self.size) % len(self.items)
        self.items[index] = value
        self.size = self.size + 1
```

## One line in `dequeue`

```python
self.first = (self.first + 1) % len(self.items)
```

The front moves one slot forward. After the last slot it returns to $0$.

## `dequeue`

```python
class CircularQueue:
    # ...
    def dequeue(self):
        if self.size == 0:
            raise IndexError("the queue is empty")
        value = self.items[self.first]
        self.items[self.first] = None
        self.first = (self.first + 1) % len(self.items)
        self.size = self.size - 1
        return value
```

No item moves, so it takes $O(1)$ time.

## The buffer is full

![](/topics/120-stacks-queues/media/circ_7.svg){width=100%}

What should `enqueue("I")` do? There are three choices.

. . .

1. **Reject** the new item.
2. **Overwrite** the oldest item.
3. **Grow** the array.

## Choice 1: reject

Raise an error (or return `False`). The queue keeps its items.

## Choice 2: overwrite the oldest

![](/topics/120-stacks-queues/media/circ_over.svg){width=100%}

`I` replaces `C`, and `first` moves on. The queue keeps the **newest** items.

## Choice 3: grow {.fast-forward}

::: {.r-stack}
![](/topics/120-stacks-queues/media/grow_0.svg){width=100%}

![](/topics/120-stacks-queues/media/grow_1.svg){.fragment width=100%}

![](/topics/120-stacks-queues/media/grow_2.svg){.fragment width=100%}

![](/topics/120-stacks-queues/media/grow_3.svg){.fragment width=100%}

![](/topics/120-stacks-queues/media/grow_4.svg){.fragment width=100%}
:::

We copy the items in **queue order**, starting from `first`, and then set `first` to $0$.

## Choice 3: `grow`

```python
class CircularQueue:
    # ...
    def grow(self):
        bigger = [None] * (2 * len(self.items))
        for i in range(self.size):
            bigger[i] = self.items[(self.first + i) % len(self.items)]
        self.items = bigger
        self.first = 0
```

In `enqueue`, when the array is full, we call `self.grow()` instead of raising an error.

One call takes $O(n)$ time. The size doubles, so `enqueue` is still $O(1)$ **amortized**, like `append`.

# Deque

## Deque

**Double-ended queue** (say "deck"): add and remove at **both** ends.

![](/topics/120-stacks-queues/media/deque.svg){width=100%}

## Stack and queue from a deque

If we add and remove at the **same** end, we get a **stack**.

. . .

If we add at one end and remove from the other, we get a **queue**.

## In Python: `collections.deque`

```python
from collections import deque

d = deque()
d.append("B")        # add at the back
d.appendleft("A")    # add at the front
d.pop()              # remove from the back
d.popleft()          # remove from the front
```

All four take $O(1)$. It is built as a doubly linked list of small arrays.

## How to implement a deque

| Implementation | cost of each operation |
|---|---|
| doubly linked list | $O(1)$ |
| circular buffer | $O(1)$ amortized |
| singly linked list | removing at the tail: $O(n)$ |
| array | adding or removing at the front: $O(n)$ |

# Summary

## Logical and physical

| Logical | Implementation | cost |
|---|---|---|
| stack | array, top at the end | $O(1)$ amortized |
| stack | linked list, top at the head | $O(1)$ |
| queue | array with `pop(0)` | dequeue $O(n)$ |
| queue | linked list, head and tail | $O(1)$ |
| queue | circular buffer | $O(1)$ |
| deque | doubly linked list | $O(1)$ |

The **operations** define the structure. The **implementation** decides the cost.
