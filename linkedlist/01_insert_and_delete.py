"""Insert at the front and delete the first matching value."""

from __future__ import annotations


class Node:
    def __init__(self, value: int, next_node: Node | None = None) -> None:
        self.value = value
        self.next = next_node


class LinkedList:
    def __init__(self) -> None:
        self.head: Node | None = None

    def prepend(self, value: int) -> None:
        """Put a new node before the current head."""
        self.head = Node(value, self.head)

    def append(self, value: int) -> None:
        if self.head is None:
            self.head = Node(value)
            return
        current = self.head
        while current.next is not None:
            current = current.next
        current.next = Node(value)

    def delete_first(self, target: int) -> bool:
        """Delete the first target and report whether deletion occurred."""
        previous: Node | None = None
        current = self.head
        while current is not None:
            if current.value == target:
                if previous is None:
                    self.head = current.next
                else:
                    previous.next = current.next
                return True
            previous, current = current, current.next
        return False

    def values(self) -> list[int]:
        result: list[int] = []
        current = self.head
        while current is not None:
            result.append(current.value)
            current = current.next
        return result


if __name__ == "__main__":
    numbers = LinkedList()
    for value in [20, 30, 40]:
        numbers.append(value)
    numbers.prepend(10)
    print("Before deletion:", numbers.values())
    print("Deleted 30:", numbers.delete_first(30))
    print("After deletion:", numbers.values())
