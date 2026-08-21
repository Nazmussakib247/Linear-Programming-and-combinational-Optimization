"""Solve 0-1 knapsack with dynamic programming.

Unlike fractional knapsack, every item is either selected completely or skipped.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Item:
    name: str
    weight: int
    value: int


def solve_knapsack(items: list[Item], capacity: int) -> tuple[int, list[str]]:
    item_count = len(items)
    best = [[0] * (capacity + 1) for _ in range(item_count + 1)]

    for index in range(1, item_count + 1):
        item = items[index - 1]
        for current_capacity in range(capacity + 1):
            skip_item = best[index - 1][current_capacity]
            take_item = 0
            if item.weight <= current_capacity:
                take_item = item.value + best[index - 1][current_capacity - item.weight]
            best[index][current_capacity] = max(skip_item, take_item)

    selected: list[str] = []
    current_capacity = capacity
    for index in range(item_count, 0, -1):
        if best[index][current_capacity] != best[index - 1][current_capacity]:
            item = items[index - 1]
            selected.append(item.name)
            current_capacity -= item.weight

    selected.reverse()
    return best[item_count][capacity], selected


if __name__ == "__main__":
    items = [
        Item("laptop", weight=3, value=2_000),
        Item("camera", weight=2, value=1_500),
        Item("book", weight=1, value=400),
    ]
    value, selected = solve_knapsack(items, capacity=3)
    print("Best value:", value)
    print("Selected items:", ", ".join(selected))
