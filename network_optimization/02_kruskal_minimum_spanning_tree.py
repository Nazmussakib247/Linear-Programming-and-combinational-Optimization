"""Build a minimum spanning tree with Kruskal's greedy algorithm."""


class DisjointSet:
    def __init__(self, vertices: list[str]) -> None:
        self.parent = {vertex: vertex for vertex in vertices}

    def find(self, vertex: str) -> str:
        if self.parent[vertex] != vertex:
            self.parent[vertex] = self.find(self.parent[vertex])
        return self.parent[vertex]

    def union(self, first: str, second: str) -> bool:
        first_root = self.find(first)
        second_root = self.find(second)
        if first_root == second_root:
            return False
        self.parent[second_root] = first_root
        return True


def kruskal(
    vertices: list[str], edges: list[tuple[int, str, str]]
) -> tuple[int, list[tuple[int, str, str]]]:
    sets = DisjointSet(vertices)
    chosen: list[tuple[int, str, str]] = []

    for edge in sorted(edges):
        weight, first, second = edge
        if sets.union(first, second):
            chosen.append(edge)
            if len(chosen) == len(vertices) - 1:
                break

    if len(chosen) != len(vertices) - 1:
        raise ValueError("The graph is disconnected.")
    return sum(weight for weight, _, _ in chosen), chosen


if __name__ == "__main__":
    vertices = ["A", "B", "C", "D"]
    edges = [(1, "A", "B"), (3, "A", "C"), (2, "B", "C"), (4, "B", "D"), (5, "C", "D")]
    total_cost, chosen_edges = kruskal(vertices, edges)
    print("Minimum network cost:", total_cost)
    print("Chosen connections:", chosen_edges)
