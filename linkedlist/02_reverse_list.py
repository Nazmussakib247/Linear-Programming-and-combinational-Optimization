"""Reverse a singly linked list in place."""

from __future__ import annotations


class Node:
    def __init__(self, value: int, next_node: Node | None = None) -> None:
        self.value = value
        self.next = next_node


class LinkedList:
    def __init__(self, values: list[int]) -> None:
        self.head: Node | None = None
        for value in values:
            self.append(value)

    def append(self, value: int) -> None:
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            return
        current = self.head
        while current.next is not None:
            current = current.next
        current.next = new_node

    def reverse(self) -> None:
        previous: Node | None = None
        current = self.head
        while current is not None:
            next_node = current.next
            current.next = previous
            previous, current = current, next_node
        self.head = previous

    def values(self) -> list[int]:
        result: list[int] = []
        current = self.head
        while current is not None:
            result.append(current.value)
            current = current.next
        return result


if __name__ == "__main__":
    numbers = LinkedList([1, 2, 3, 4])
    print("Original:", numbers.values())
    numbers.reverse()
    print("Reversed:", numbers.values())
