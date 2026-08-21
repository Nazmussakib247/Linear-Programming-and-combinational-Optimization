"""Build a singly linked list and traverse it from head to tail."""


class Node:
    """One item in a singly linked list."""

    def __init__(self, value: int, next_node: "Node | None" = None) -> None:
        self.value = value
        self.next = next_node


class LinkedList:
    """A small linked-list implementation for learning purposes."""

    def __init__(self) -> None:
        self.head: Node | None = None

    def append(self, value: int) -> None:
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            return

        current = self.head
        while current.next is not None:
            current = current.next
        current.next = new_node

    def values(self) -> list[int]:
        result: list[int] = []
        current = self.head
        while current is not None:
            result.append(current.value)
            current = current.next
        return result


if __name__ == "__main__":
    numbers = LinkedList()
    for value in [10, 20, 30]:
        numbers.append(value)
    print(" -> ".join(map(str, numbers.values())))
