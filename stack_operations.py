"""Stack operations (LIFO): push, pop, peek, is_empty, size, display."""


class Stack:
    def __init__(self):
        self.items = []

    def push(self, item):
        self.items.append(item)

    def pop(self):
        if self.is_empty():
            raise IndexError("Stack underflow: stack is empty")
        return self.items.pop()

    def peek(self):
        if self.is_empty():
            raise IndexError("Stack is empty")
        return self.items[-1]

    def is_empty(self):
        return len(self.items) == 0

    def size(self):
        return len(self.items)

    def display(self):
        if self.is_empty():
            print("Stack: (empty)")
        else:
            print("Stack (top -> bottom):", list(reversed(self.items)))


def main():
    stack = Stack()
    menu = """
--- Stack Operations ---
1. Push      2. Pop       3. Peek
4. Is empty  5. Size      6. Display
7. Exit"""
    while True:
        print(menu)
        choice = input("Choice: ").strip()
        try:
            if choice == "1":
                stack.push(input("Value to push: "))
                print("Pushed.")
            elif choice == "2":
                print("Popped:", stack.pop())
            elif choice == "3":
                print("Top:", stack.peek())
            elif choice == "4":
                print("Empty." if stack.is_empty() else "Not empty.")
            elif choice == "5":
                print("Size:", stack.size())
            elif choice == "6":
                stack.display()
            elif choice == "7":
                print("Bye!")
                break
            else:
                print("Invalid choice.")
        except IndexError as e:
            print(e)


if __name__ == "__main__":
    main()
