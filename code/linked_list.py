# A singly linked list with head and tail.


class Node:
    def __init__(self, value, next_node=None):
        self.value = value
        self.next = next_node


class LinkedList:
    def __init__(self):
        self.head = None    # the first node
        self.tail = None    # the last node

    def add_first(self, value):
        node = Node(value)
        node.next = self.head
        self.head = node
        if self.tail is None:       # the list was empty
            self.tail = node

    def add_last(self, value):
        node = Node(value)
        if self.head is None:       # the list is empty
            self.head = node
            self.tail = node
        else:
            self.tail.next = node
            self.tail = node

    def insert_after(self, node, value):
        new_node = Node(value)
        new_node.next = node.next
        node.next = new_node
        if node == self.tail:
            self.tail = new_node

    def delete_first(self):
        if self.head is None:
            return                  # nothing to delete
        self.head = self.head.next
        if self.head is None:       # the list became empty
            self.tail = None

    def delete_after(self, node):
        removed = node.next
        if removed is None:
            return                  # there is no node after this one
        node.next = removed.next
        if removed == self.tail:
            self.tail = node

    def find(self, value):
        current = self.head
        while current is not None:
            if current.value == value:
                return current
            current = current.next
        return None

    def count(self):
        total = 0
        current = self.head
        while current is not None:
            total = total + 1
            current = current.next
        return total

    def add_one_to_all(self):
        current = self.head
        while current is not None:
            current.value = current.value + 1
            current = current.next

    def print_all(self):
        current = self.head
        while current is not None:
            print(current.value)
            current = current.next


if __name__ == "__main__":
    numbers = LinkedList()
    numbers.add_last(4)
    numbers.add_last(25)
    numbers.add_first(17)
    numbers.insert_after(numbers.find(4), 9)
    numbers.print_all()
    print("count:", numbers.count())
