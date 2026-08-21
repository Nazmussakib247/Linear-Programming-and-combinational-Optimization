"""Compute maximum flow with the Edmonds-Karp augmenting-path method."""

from collections import deque


def max_flow(capacity: list[list[int]], source: int, sink: int) -> int:
    residual = [row[:] for row in capacity]
    total = 0
    vertex_count = len(capacity)

    while True:
        parent = [-1] * vertex_count
        parent[source] = source
        queue = deque([source])

        while queue and parent[sink] == -1:
            current = queue.popleft()
            for neighbor, remaining in enumerate(residual[current]):
                if remaining > 0 and parent[neighbor] == -1:
                    parent[neighbor] = current
                    queue.append(neighbor)

        if parent[sink] == -1:
            return total

        path_flow = float("inf")
        current = sink
        while current != source:
            previous = parent[current]
            path_flow = min(path_flow, residual[previous][current])
            current = previous

        current = sink
        while current != source:
            previous = parent[current]
            residual[previous][current] -= int(path_flow)
            residual[current][previous] += int(path_flow)
            current = previous
        total += int(path_flow)


if __name__ == "__main__":
    # Vertices: source, A, B, C, sink.
    capacity = [
        [0, 10, 8, 0, 0],
        [0, 0, 2, 4, 0],
        [0, 0, 0, 0, 10],
        [0, 0, 0, 0, 10],
        [0, 0, 0, 0, 0],
    ]
    print("Maximum flow:", max_flow(capacity, source=0, sink=4))
