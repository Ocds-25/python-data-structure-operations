"""Array operations: traverse, insert, delete, search, update, sort, reverse."""


def display(arr):
    print("Array:", arr if arr else "(empty)")


def insert(arr):
    value = int(input("Value to insert: "))
    pos = int(input(f"Position (0 to {len(arr)}): "))
    if 0 <= pos <= len(arr):
        arr.insert(pos, value)
        print("Inserted.")
    else:
        print("Invalid position.")


def delete(arr):
    if not arr:
        print("Array is empty.")
        return
    pos = int(input(f"Position to delete (0 to {len(arr) - 1}): "))
    if 0 <= pos < len(arr):
        print("Deleted:", arr.pop(pos))
    else:
        print("Invalid position.")


def search(arr):
    value = int(input("Value to search: "))
    if value in arr:
        print(f"Found at index {arr.index(value)}.")
    else:
        print("Not found.")


def update(arr):
    if not arr:
        print("Array is empty.")
        return
    pos = int(input(f"Position to update (0 to {len(arr) - 1}): "))
    if 0 <= pos < len(arr):
        arr[pos] = int(input("New value: "))
        print("Updated.")
    else:
        print("Invalid position.")


def main():
    arr = []
    menu = """
--- Array Operations ---
1. Display      2. Insert     3. Delete
4. Search       5. Update     6. Sort
7. Reverse      8. Exit"""
    while True:
        print(menu)
        choice = input("Choice: ").strip()
        try:
            if choice == "1":
                display(arr)
            elif choice == "2":
                insert(arr)
            elif choice == "3":
                delete(arr)
            elif choice == "4":
                search(arr)
            elif choice == "5":
                update(arr)
            elif choice == "6":
                arr.sort()
                print("Sorted.")
            elif choice == "7":
                arr.reverse()
                print("Reversed.")
            elif choice == "8":
                print("Bye!")
                break
            else:
                print("Invalid choice.")
        except ValueError:
            print("Please enter a valid number.")


if __name__ == "__main__":
    main()
