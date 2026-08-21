"""Represent an undirected graph with an adjacency list."""


class Graph:
    def __init__(self) -> None:
        self.neighbors: dict[str, set[str]] = {}

    def add_edge(self, first: str, second: str) -> None:
        self.neighbors.setdefault(first, set()).add(second)
        self.neighbors.setdefault(second, set()).add(first)

    def breadth_first_order(self, start: str) -> list[str]:
        if start not in self.neighbors:
            return []

        order: list[str] = []
        queue = [start]
        visited = {start}
        while queue:
            current = queue.pop(0)
            order.append(current)
            for neighbor in sorted(self.neighbors[current]):
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)
        return order


if __name__ == "__main__":
    graph = Graph()
    for left, right in [("A", "B"), ("A", "C"), ("B", "D"), ("C", "E")]:
        graph.add_edge(left, right)
    print("BFS order:", graph.breadth_first_order("A"))
