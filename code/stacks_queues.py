# A stack and a queue (two logical data structures), each with its implementation.
from linked_list import LinkedList


class ArrayStack:
    """A stack in an array (Python list). The top is the end."""

    def __init__(self):
        self.items = []

    def push(self, value):
        self.items.append(value)

    def pop(self):
        return self.items.pop()

    def top(self):
        return self.items[-1]

    def is_empty(self):
        return len(self.items) == 0


class LinkedStack:
    """A stack in a linked list. The top is the head."""

    def __init__(self):
        self.items = LinkedList()

    def push(self, value):
        self.items.add_first(value)

    def pop(self):
        value = self.items.head.value
        self.items.delete_first()
        return value

    def top(self):
        return self.items.head.value

    def is_empty(self):
        return self.items.head is None


class LinkedQueue:
    """A queue in a linked list. Items enter at the tail and leave at the head."""

    def __init__(self):
        self.items = LinkedList()

    def enqueue(self, value):
        self.items.add_last(value)

    def dequeue(self):
        value = self.items.head.value
        self.items.delete_first()
        return value

    def front(self):
        return self.items.head.value

    def is_empty(self):
        return self.items.head is None


class CircularQueue:
    """A queue with a fixed capacity, in an array used as a circular buffer."""

    def __init__(self, capacity):
        self.items = [None] * capacity
        self.first = 0      # the index of the oldest item
        self.size = 0       # how many items are in the queue

    def enqueue(self, value):
        if self.size == len(self.items):
            raise OverflowError("the queue is full")
        index = (self.first + self.size) % len(self.items)
        self.items[index] = value
        self.size = self.size + 1

    def grow(self):
        """Double the capacity. The items are copied in queue order."""
        bigger = [None] * (2 * len(self.items))
        for i in range(self.size):
            bigger[i] = self.items[(self.first + i) % len(self.items)]
        self.items = bigger
        self.first = 0

    def dequeue(self):
        if self.size == 0:
            raise IndexError("the queue is empty")
        value = self.items[self.first]
        self.items[self.first] = None
        self.first = (self.first + 1) % len(self.items)
        self.size = self.size - 1
        return value

    def front(self):
        if self.size == 0:
            raise IndexError("the queue is empty")
        return self.items[self.first]

    def is_empty(self):
        return self.size == 0


def is_balanced(text):
    """Return True if every bracket in text is closed, in the right order."""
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


if __name__ == "__main__":
    for text in ["(a[0] + b) * {c}", "([)]", "((", "())"]:
        print(text, is_balanced(text))
