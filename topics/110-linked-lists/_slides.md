# Linked lists

## The problem

In an array, inserting at the front moves **every** item, so it takes $O(n)$ time.

. . .

The reason: the items must be **next to each other** in memory.

. . .

Idea: let every item say **where the next one is**.

## A node

![](/topics/110-linked-lists/media/node.svg){width=100%}

A **node** holds two things:

- a **value**,
- **next**: a reference to the next node.

## A linked list

![](/topics/110-linked-lists/media/chain.svg){width=100%}

**head**: the first node. **tail**: the last node.

The `next` of the last node is `None`.

## In memory

The nodes can be **anywhere**. Only the references give the order.

![](/topics/110-linked-lists/media/scattered.svg){width=100%}

## A node in Python

```python
class Node:
    def __init__(self, value, next_node=None):
        self.value = value
        self.next = next_node
```

## What does this do?

```python
node = Node(17)
```

Python creates a new object and calls `__init__`:

- `node.value` is `17`,
- `node.next` is `None`, since we gave no `next_node`.

## Building a list by hand

```python
first = Node(17)
```

![](/topics/110-linked-lists/media/build_0.svg){width=100%}

## One more node

```python
first.next = Node(4)
```

![](/topics/110-linked-lists/media/build_1.svg){width=100%}

## And one more

```python
first.next.next = Node(25)
```

![](/topics/110-linked-lists/media/build_2.svg){width=100%}

`first.next` is the second node; its `next` gets the third one.

## The list object

```python
class LinkedList:
    def __init__(self):
        self.head = None    # the first node
        self.tail = None    # the last node
```

An empty list: both are `None`.

# Walking over the list

## One step

```python
current = current.next
```

`current` refers to a node. After this line, it refers to the **next** node.

## Walking

::: {.r-stack}
![](/topics/110-linked-lists/media/walk_0.svg){width=100%}

![](/topics/110-linked-lists/media/walk_1.svg){.fragment width=100%}

![](/topics/110-linked-lists/media/walk_2.svg){.fragment width=100%}

![](/topics/110-linked-lists/media/walk_3.svg){.fragment width=100%}

![](/topics/110-linked-lists/media/walk_4.svg){.fragment width=100%}
:::

At the end `current` is `None`.

## Print all the values

```python
class LinkedList:
    # ...
    def print_all(self):
        current = self.head
        while current is not None:
            print(current.value)
            current = current.next
```

The loop visits all $n$ nodes, so it takes $O(n)$ time.

## Exercise: count the items

Write a method of `LinkedList`:

```python
class LinkedList:
    # ...
    def count(self):
        """Return the number of items in the list."""
```

For the list $17, 4, 25, 8$ it returns `4`.

## Count the items: solution

```python
class LinkedList:
    # ...
    def count(self):
        total = 0
        current = self.head
        while current is not None:
            total = total + 1
            current = current.next
        return total
```

$O(n)$. (A list can also keep its length in a variable, and update it in every operation.)

## Search for a value

```python
class LinkedList:
    # ...
    def find(self, value):
        current = self.head
        while current is not None:
            if current.value == value:
                return current
            current = current.next
        return None
```

It returns the **node**. In the worst case it takes $O(n)$ time.

## Item number $i$

There is no formula for the address of item $i$.

. . .

We start at `head` and follow `next` $i$ times. This takes $O(i)$ time.

. . .

**No access by index**, so no efficient binary search.

# Inserting

## Insert at front

We want to add 17.

![](/topics/110-linked-lists/media/add_first_0.svg){width=100%}

## Insert at front: steps

```python
node = Node(value)
node.next = self.head
self.head = node
```

::: {.r-stack}
![](/topics/110-linked-lists/media/add_first_1.svg){width=100%}

![](/topics/110-linked-lists/media/add_first_2.svg){.fragment width=100%}

![](/topics/110-linked-lists/media/add_first_3.svg){.fragment width=100%}
:::

## The order matters

What if we write `self.head = node` **first**?

![](/topics/110-linked-lists/media/lost.svg){width=100%}

. . .

No reference to the old nodes is left, so the list is lost.

## Insert at front: `add_first`

```python
class LinkedList:
    # ...
    def add_first(self, value):
        node = Node(value)
        node.next = self.head
        self.head = node
        if self.tail is None:       # the list was empty
            self.tail = node
```

There is no loop, so it takes $O(1)$ time, for any $n$.

## Insert at end

::: {.r-stack}
![](/topics/110-linked-lists/media/add_last_0.svg){width=100%}

![](/topics/110-linked-lists/media/add_last_1.svg){.fragment width=100%}

![](/topics/110-linked-lists/media/add_last_2.svg){.fragment width=100%}

![](/topics/110-linked-lists/media/add_last_3.svg){.fragment width=100%}
:::

```python
self.tail.next = node
self.tail = node
```

## Insert at end: `add_last`

```python
class LinkedList:
    # ...
    def add_last(self, value):
        node = Node(value)
        if self.head is None:       # the list is empty
            self.head = node
            self.tail = node
        else:
            self.tail.next = node
            self.tail = node
```

It takes $O(1)$ time, thanks to `tail`. Without it we would walk to the end, which takes $O(n)$ time.

## Insert after a given node

We have a reference `node`, and want to insert 9 after it.

::: {.r-stack}
![](/topics/110-linked-lists/media/insert_0.svg){width=100%}

![](/topics/110-linked-lists/media/insert_1.svg){.fragment width=100%}

![](/topics/110-linked-lists/media/insert_2.svg){.fragment width=100%}

![](/topics/110-linked-lists/media/insert_3.svg){.fragment width=100%}
:::

## Insert after a given node: `insert_after`

```python
class LinkedList:
    # ...
    def insert_after(self, node, value):
        new_node = Node(value)
        new_node.next = node.next
        node.next = new_node
        if node == self.tail:
            self.tail = new_node
```

No item moves, so it takes $O(1)$ time.

## The main point

Inserting **at a known place** takes $O(1)$.

. . .

**Getting** to the place may take $O(n)$.

## Exercise: add 1 to every item

Write a method of `LinkedList`:

```python
class LinkedList:
    # ...
    def add_one_to_all(self):
        """Add 1 to the value of every node."""
```

$17, 4, 25$ becomes $18, 5, 26$.

## Add 1 to every item: solution

```python
class LinkedList:
    # ...
    def add_one_to_all(self):
        current = self.head
        while current is not None:
            current.value = current.value + 1
            current = current.next
```

We change the values. The nodes and the references stay.

# Deleting

## Delete first

::: {.r-stack}
![](/topics/110-linked-lists/media/delete_first_0.svg){width=100%}

![](/topics/110-linked-lists/media/delete_first_1.svg){.fragment width=100%}

![](/topics/110-linked-lists/media/delete_first_2.svg){.fragment width=100%}
:::

Python frees a node when nothing refers to it.

## Delete first: `delete_first`

```python
class LinkedList:
    # ...
    def delete_first(self):
        if self.head is None:
            return                  # nothing to delete
        self.head = self.head.next
        if self.head is None:       # the list became empty
            self.tail = None
```

$O(1)$.

## Delete the node after `node`

::: {.r-stack}
![](/topics/110-linked-lists/media/delete_after_0.svg){width=100%}

![](/topics/110-linked-lists/media/delete_after_1.svg){.fragment width=100%}

![](/topics/110-linked-lists/media/delete_after_2.svg){.fragment width=100%}
:::

```python
node.next = node.next.next
```

## Delete the node after `node`: `delete_after`

```python
class LinkedList:
    # ...
    def delete_after(self, node):
        removed = node.next
        if removed is None:
            return                  # there is no node after this one
        node.next = removed.next
        if removed == self.tail:
            self.tail = node
```

$O(1)$.

## Delete the last

![](/topics/110-linked-lists/media/delete_last.svg){width=100%}

The new `tail` is the node **before** the last one.

. . .

We cannot go back, so we must walk from `head`. This takes $O(n)$ time, even with `tail`.

# Doubly linked lists

## Two references in every node

![](/topics/110-linked-lists/media/double.svg){width=100%}

`prev`: the previous node. `next`: the next node.

A list with only `next` is **singly linked**.

## A node with `prev`

```python
class Node:
    def __init__(self, value):
        self.value = value
        self.prev = None
        self.next = None
```

## Delete a given node

::: {.r-stack}
![](/topics/110-linked-lists/media/double_delete_0.svg){width=100%}

![](/topics/110-linked-lists/media/double_delete_1.svg){.fragment width=100%}

![](/topics/110-linked-lists/media/double_delete_2.svg){.fragment width=100%}

![](/topics/110-linked-lists/media/double_delete_3.svg){.fragment width=100%}
:::

```python
node.prev.next = node.next
node.next.prev = node.prev
```

## Delete a given node: `delete`

```python
class DoublyLinkedList:
    # ...
    def delete(self, node):
        if node.prev is None:       # node is the first
            self.head = node.next
        else:
            node.prev.next = node.next

        if node.next is None:       # node is the last
            self.tail = node.prev
        else:
            node.next.prev = node.prev
```

$O(1)$, and also for the last node.

## The price of `prev`

- One more reference in every node takes more memory.
- More references to update in every insertion and deletion leave more places for bugs.

## More references in a node

A node may hold **any number** of references.

. . .

With two "next" references, `left` and `right`, we get a **binary tree**. In a few weeks.

# Array or linked list?

## Running times

| Operation | Array | Singly linked | Doubly linked |
|---|---|---|---|
| item number $i$ | $O(1)$ | $O(i)$ | $O(i)$ |
| search for a value | $O(n)$ | $O(n)$ | $O(n)$ |
| insert at the front | $O(n)$ | $O(1)$ | $O(1)$ |
| insert at the end | $O(1)$ amortized | $O(1)$ | $O(1)$ |
| delete the first | $O(n)$ | $O(1)$ | $O(1)$ |
| delete the last | $O(1)$ amortized | $O(n)$ | $O(1)$ |

[Linked lists with `head` and `tail`.]{.note}

## At a place we already have

| Operation | Array | Singly linked | Doubly linked |
|---|---|---|---|
| insert after it | $O(n)$ | $O(1)$ | $O(1)$ |
| delete it | $O(n)$ | $O(n)$ | $O(1)$ |

In an array the place is an index; in a linked list, a reference to a node.

In a singly linked list, deleting a node needs the node **before** it.

## Which one?

**Array**: access by index, compact memory, fast to go over.

**Linked list**: insert and delete without moving items, never copies the whole structure.

. . .

In practice an array is often faster, even when both are $O(n)$, because its items are neighbors in memory.
