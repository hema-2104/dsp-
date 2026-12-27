# Node for Doubly Linked List
class DNode:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


# Doubly Linked List
class DoublyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    # Insert at beginning
    def insert_begin(self, data):
        node = DNode(data)

        if self.head is None:
            self.head = self.tail = node
        else:
            node.next = self.head
            self.head.prev = node
            self.head = node

        self.size += 1

    # Insert at end
    def insert_end(self, data):
        node = DNode(data)

        if self.head is None:
            self.head = self.tail = node
        else:
            node.prev = self.tail
            self.tail.next = node
            self.tail = node

        self.size += 1

    # Insert at specified position
    def insert_pos(self, data, pos):
        if pos < 1 or pos > self.size + 1:
            print("Invalid position")
            return

        if pos == 1:
            self.insert_begin(data)
        elif pos == self.size + 1:
            self.insert_end(data)
        else:
            temp = self.head

            for i in range(pos - 1):
                temp = temp.next

            node = DNode(data)
            node.prev = temp.prev
            node.next = temp
            temp.prev.next = node
            temp.prev = node
            self.size += 1

    # Delete at specified position
    def delete_pos(self, pos):
        if self.head is None:
            print("List is empty")
            return

        if pos < 1 or pos > self.size:
            print("Invalid position")
            return

        temp = self.head

        for i in range(pos - 1):
            temp = temp.next

        if temp.prev is None:
            self.head = temp.next
        else:
            temp.prev.next = temp.next

        if temp.next is None:
            self.tail = temp.prev
        else:
            temp.next.prev = temp.prev

        self.size -= 1
        print("Deleted:", temp.data)

    # Forward traversal
    def forward(self):
        temp = self.head
        print("Forward:", end=" ")

        while temp is not None:
            print(temp.data, end=" <-> ")
            temp = temp.next

        print("None")

    # Backward traversal
    def backward(self):
        temp = self.tail
        print("Backward:", end=" ")

        while temp is not None:
            print(temp.data, end=" <-> ")
            temp = temp.prev

        print("None")


# Node for Circular Linked List
class CNode:
    def __init__(self, data):
        self.data = data
        self.next = None


# Circular Linked List
class CircularLinkedList:
    def __init__(self):
        self.last = None
        self.size = 0

    # Insert at beginning
    def insert_begin(self, data):
        node = CNode(data)

        if self.last is None:
            self.last = node
            node.next = node
        else:
            node.next = self.last.next
            self.last.next = node

        self.size += 1

    # Insert at end
    def insert_end(self, data):
        self.insert_begin(data)
        self.last = self.last.next

    # Delete first node
    def delete_begin(self):
        if self.last is None:
            print("List is empty")
            return

        first = self.last.next

        if first == self.last:
            self.last = None
        else:
            self.last.next = first.next

        self.size -= 1
        print("Deleted:", first.data)

    # Search for a node
    def find(self, data):
        if self.last is None:
            return None

        temp = self.last.next

        for i in range(self.size):
            if temp.data == data:
                return temp

            temp = temp.next

        return None

    # Delete by value
    def delete_value(self, data):
        if self.last is None:
            print("List is empty")
            return

        prev = self.last
        temp = self.last.next

        for i in range(self.size):
            if temp.data == data:

                if temp == prev:
                    self.last = None
                else:
                    prev.next = temp.next

                    if temp == self.last:
                        self.last = prev

                self.size -= 1
                print("Deleted:", data)
                return

            prev = temp
            temp = temp.next

        print("Element not found")

    # Traverse from a given node
    def traverse_from(self, data):
        start = self.find(data)

        if start is None:
            print("Element not found")
            return

        temp = start
        print("Circular List:", end=" ")

        for i in range(self.size):
            print(temp.data, end=" -> ")
            temp = temp.next

        print("(Start)")


# Main Program
dll = DoublyLinkedList()
cll = CircularLinkedList()

while True:
    print("\n--- MAIN MENU ---")
    print("1. Doubly Linked List")
    print("2. Circular Linked List")
    print("3. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        while True:
            print("\n--- DOUBLY LINKED LIST ---")
            print("1. Insert Beginning")
            print("2. Insert End")
            print("3. Insert Position")
            print("4. Delete Beginning")
            print("5. Delete End")
            print("6. Delete Position")
            print("7. Forward Traversal")
            print("8. Backward Traversal")
            print("9. Back")

            ch = int(input("Enter choice: "))

            if ch == 1:
                dll.insert_begin(int(input("Enter data: ")))
            elif ch == 2:
                dll.insert_end(int(input("Enter data: ")))
            elif ch == 3:
                data = int(input("Enter data: "))
                pos = int(input("Enter position: "))
                dll.insert_pos(data, pos)
            elif ch == 4:
                dll.delete_pos(1)
            elif ch == 5:
                dll.delete_pos(dll.size)
            elif ch == 6:
                dll.delete_pos(int(input("Enter position: ")))
            elif ch == 7:
                dll.forward()
            elif ch == 8:
                dll.backward()
            elif ch == 9:
                break
            else:
                print("Invalid choice")

    elif choice == 2:
        while True:
            print("\n--- CIRCULAR LINKED LIST ---")
            print("1. Insert Beginning")
            print("2. Insert End")
            print("3. Delete Beginning")
            print("4. Delete Value")
            print("5. Search")
            print("6. Display")
            print("7. Traverse from Value")
            print("8. Back")

            ch = int(input("Enter choice: "))

            if ch == 1:
                cll.insert_begin(int(input("Enter data: ")))
            elif ch == 2:
                cll.insert_end(int(input("Enter data: ")))
            elif ch == 3:
                cll.delete_begin()
            elif ch == 4:
                cll.delete_value(int(input("Enter data: ")))
            elif ch == 5:
                data = int(input("Enter data: "))
                if cll.find(data) is not None:
                    print("Element found")
                else:
                    print("Element not found")
            elif ch == 6:
                if cll.last is None:
                    print("List is empty")
                else:
                    cll.traverse_from(cll.last.next.data)
            elif ch == 7:
                cll.traverse_from(int(input("Enter data: ")))
            elif ch == 8:
                break
            else:
                print("Invalid choice")

    elif choice == 3:
        print("Program terminated")
        break
    else:
        print("Invalid choice")