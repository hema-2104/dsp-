# Linear Queue ADT

class LinearQueue:
    def __init__(self, capacity):
        self.capacity = capacity
        self.queue = [None] * capacity
        self.front = -1
        self.rear = -1

    # Enqueue operation
    def enqueue(self, value):
        if self.rear == self.capacity - 1:
            print("Queue Overflow")
            return

        if self.front == -1:
            self.front = 0

        self.rear += 1
        self.queue[self.rear] = value

        print("Element inserted:", value)

    # Dequeue operation
    def dequeue(self):
        if self.front == -1:
            print("Queue Underflow")
            return

        value = self.queue[self.front]
        self.queue[self.front] = None

        if self.front == self.rear:
            self.front = -1
            self.rear = -1
        else:
            self.front += 1

        print("Deleted element:", value)

    # Peek operation
    def peek(self):
        if self.front == -1:
            print("Queue is empty")
        else:
            print("Front element:", self.queue[self.front])

    # Display operation
    def display(self):
        if self.front == -1:
            print("Queue is empty")
            return

        print("Queue elements:", end=" ")
        for i in range(self.front, self.rear + 1):
            print(self.queue[i], end=" ")
        print()


# Circular Queue ADT

class CircularQueue:
    def __init__(self, capacity):
        self.capacity = capacity
        self.queue = [None] * capacity
        self.front = -1
        self.rear = -1

    # Enqueue operation
    def enqueue(self, value):
        if (self.rear + 1) % self.capacity == self.front:
            print("Queue Overflow")
            return

        if self.front == -1:
            self.front = 0

        self.rear = (self.rear + 1) % self.capacity
        self.queue[self.rear] = value

        print("Element inserted:", value)

    # Dequeue operation
    def dequeue(self):
        if self.front == -1:
            print("Queue Underflow")
            return

        value = self.queue[self.front]
        self.queue[self.front] = None

        if self.front == self.rear:
            self.front = -1
            self.rear = -1
        else:
            self.front = (self.front + 1) % self.capacity

        print("Deleted element:", value)

    # Peek operation
    def peek(self):
        if self.front == -1:
            print("Queue is empty")
        else:
            print("Front element:", self.queue[self.front])

    # Display operation
    def display(self):
        if self.front == -1:
            print("Queue is empty")
            return

        print("Queue elements:", end=" ")

        i = self.front

        while True:
            print(self.queue[i], end=" ")

            if i == self.rear:
                break

            i = (i + 1) % self.capacity

        print()


# Main Program

while True:

    print("\nEnter your choice")
    print("1. Linear Queue")
    print("2. Circular Queue")
    print("3. Exit")

    choice = int(input("Choice: "))

    if choice == 1 or choice == 2:

        capacity = int(input("Enter queue capacity: "))

        if capacity <= 0:
            print("Capacity must be positive")
            continue

        if choice == 1:
            q = LinearQueue(capacity)
        else:
            q = CircularQueue(capacity)

        while True:

            print("\nQueue Operations")
            print("1. Enqueue")
            print("2. Dequeue")
            print("3. Peek")
            print("4. Display")
            print("5. Back to Main Menu")

            ch = int(input("Enter choice: "))

            if ch == 1:
                value = int(input("Enter element: "))
                q.enqueue(value)

            elif ch == 2:
                q.dequeue()

            elif ch == 3:
                q.peek()

            elif ch == 4:
                q.display()

            elif ch == 5:
                break

            else:
                print("Invalid choice")

    elif choice == 3:
        print("Program terminated")
        break

    else:
        print("Invalid choice")