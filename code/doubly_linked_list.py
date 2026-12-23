# A doubly linked list with head and tail.


class Node:
    def __init__(self, value):
        self.value = value
        self.prev = None
        self.next = None


class DoublyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def add_last(self, value):
        node = Node(value)
        if self.head is None:       # the list is empty
            self.head = node
            self.tail = node
        else:
            node.prev = self.tail
            self.tail.next = node
            self.tail = node
        return node

    def delete(self, node):
        if node.prev is None:       # node is the first
            self.head = node.next
        else:
            node.prev.next = node.next

        if node.next is None:       # node is the last
            self.tail = node.prev
        else:
            node.next.prev = node.prev

    def print_all(self):
        current = self.head
        while current is not None:
            print(current.value)
            current = current.next


if __name__ == "__main__":
    numbers = DoublyLinkedList()
    numbers.add_last(17)
    node = numbers.add_last(4)
    numbers.add_last(25)
    numbers.delete(node)
    numbers.print_all()
