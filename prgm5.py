class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class SinglyLinkedList:
    def __init__(self):
        self.head = None

    def insert_beginning(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def insert_end(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return

        temp = self.head

        while temp.next is not None:
            temp = temp.next

        temp.next = new_node

    def insert_position(self, data, position):
        if position < 0:
            print("Invalid position")
            return

        if position == 0:
            self.insert_beginning(data)
            return

        new_node = Node(data)
        temp = self.head

        for i in range(position - 1):
            if temp is None:
                print("Invalid position")
                return
            temp = temp.next

        if temp is None:
            print("Invalid position")
            return

        new_node.next = temp.next
        temp.next = new_node

    def delete_position(self, position):
        if self.head is None:
            print("List is empty")
            return

        if position < 0:
            print("Invalid position")
            return

        if position == 0:
            self.head = self.head.next
            return

        temp = self.head

        for i in range(position - 1):
            if temp is None:
                print("Invalid position")
                return
            temp = temp.next

        if temp is None or temp.next is None:
            print("Invalid position")
            return

        temp.next = temp.next.next

    def search(self, key):
        temp = self.head
        position = 0

        while temp is not None:
            if temp.data == key:
                print("Element found at position", position)
                return

            temp = temp.next
            position += 1

        print("Element not found")

    def display(self):
        if self.head is None:
            print("List is empty")
            return

        temp = self.head

        while temp is not None:
            print(temp.data, end=" -> ")
            temp = temp.next

        print("NULL")

    def reverse(self):
        previous = None
        current = self.head

        while current is not None:
            next_node = current.next
            current.next = previous
            previous = current
            current = next_node

        self.head = previous


sll = SinglyLinkedList()

sll.insert_end(10)
sll.insert_end(20)
sll.insert_end(30)

print("Original Linked List:")
sll.display()

sll.insert_beginning(5)
print("After inserting at beginning:")
sll.display()

sll.insert_position(15, 2)
print("After inserting at position 2:")
sll.display()

sll.delete_position(2)
print("After deletion:")
sll.display()

print("Searching for 20:")
sll.search(20)

sll.reverse()
print("After reversing:")
sll.display()