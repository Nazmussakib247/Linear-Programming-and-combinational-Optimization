"""Solve a small assignment problem by enumerating one-to-one assignments."""

from itertools import permutations


def minimum_assignment(costs: list[list[int]]) -> tuple[int, tuple[int, ...]]:
    worker_count = len(costs)
    task_indices = range(worker_count)
    best_cost = float("inf")
    best_assignment: tuple[int, ...] = ()

    for assignment in permutations(task_indices):
        total_cost = sum(costs[worker][task] for worker, task in enumerate(assignment))
        if total_cost < best_cost:
            best_cost = total_cost
            best_assignment = assignment

    return int(best_cost), best_assignment


if __name__ == "__main__":
    # Rows are workers; columns are tasks.
    costs = [
        [9, 2, 7],
        [6, 4, 3],
        [5, 8, 1],
    ]
    total_cost, assignment = minimum_assignment(costs)
    print("Minimum total cost:", total_cost)
    for worker, task in enumerate(assignment, start=1):
        print(f"Worker {worker} -> Task {task + 1}")
