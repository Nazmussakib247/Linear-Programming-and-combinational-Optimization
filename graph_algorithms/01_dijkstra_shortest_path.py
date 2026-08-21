"""Find shortest paths from one source in a graph with non-negative weights."""

import heapq


def dijkstra(
    graph: dict[str, list[tuple[str, int]]], source: str
) -> tuple[dict[str, int], dict[str, str | None]]:
    distances = {vertex: float("inf") for vertex in graph}
    previous: dict[str, str | None] = {vertex: None for vertex in graph}
    distances[source] = 0
    pending = [(0, source)]

    while pending:
        current_distance, current = heapq.heappop(pending)
        if current_distance != distances[current]:
            continue

        for neighbor, weight in graph[current]:
            new_distance = current_distance + weight
            if new_distance < distances[neighbor]:
                distances[neighbor] = new_distance
                previous[neighbor] = current
                heapq.heappush(pending, (new_distance, neighbor))

    return distances, previous


def build_path(previous: dict[str, str | None], target: str) -> list[str]:
    path: list[str] = []
    current: str | None = target
    while current is not None:
        path.append(current)
        current = previous[current]
    return list(reversed(path))


if __name__ == "__main__":
    roads = {
        "A": [("B", 4), ("C", 2)],
        "B": [("D", 5)],
        "C": [("B", 1), ("D", 8)],
        "D": [],
    }
    distances, previous = dijkstra(roads, "A")
    print("Shortest distance to D:", distances["D"])
    print("Path:", " -> ".join(build_path(previous, "D")))
