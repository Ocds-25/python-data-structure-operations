"""Queue operations (FIFO): enqueue, dequeue, front, rear, is_empty, size, display."""

from collections import deque


class Queue:
    def __init__(self):
        self.items = deque()

    def enqueue(self, item):
        self.items.append(item)

    def dequeue(self):
        if self.is_empty():
            raise IndexError("Queue underflow: queue is empty")
        return self.items.popleft()

    def front(self):
        if self.is_empty():
            raise IndexError("Queue is empty")
        return self.items[0]

    def rear(self):
        if self.is_empty():
            raise IndexError("Queue is empty")
        return self.items[-1]

    def is_empty(self):
        return len(self.items) == 0

    def size(self):
        return len(self.items)

    def display(self):
        if self.is_empty():
            print("Queue: (empty)")
        else:
            print("Queue (front -> rear):", list(self.items))


def main():
    queue = Queue()
    menu = """
--- Queue Operations ---
1. Enqueue   2. Dequeue   3. Front
4. Rear      5. Is empty  6. Size
7. Display   8. Exit"""
    while True:
        print(menu)
        choice = input("Choice: ").strip()
        try:
            if choice == "1":
                queue.enqueue(input("Value to enqueue: "))
                print("Enqueued.")
            elif choice == "2":
                print("Dequeued:", queue.dequeue())
            elif choice == "3":
                print("Front:", queue.front())
            elif choice == "4":
                print("Rear:", queue.rear())
            elif choice == "5":
                print("Empty." if queue.is_empty() else "Not empty.")
            elif choice == "6":
                print("Size:", queue.size())
            elif choice == "7":
                queue.display()
            elif choice == "8":
                print("Bye!")
                break
            else:
                print("Invalid choice.")
        except IndexError as e:
            print(e)


if __name__ == "__main__":
    main()
