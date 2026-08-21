"""Solve fractional knapsack using a greedy value-density rule."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Item:
    name: str
    weight: float
    value: float


def fractional_knapsack(items: list[Item], capacity: float) -> tuple[float, list[tuple[str, float]]]:
    """Take whole items or fractions, highest value per weight first."""
    ordered_items = sorted(items, key=lambda item: item.value / item.weight, reverse=True)
    remaining = capacity
    total_value = 0.0
    taken: list[tuple[str, float]] = []

    for item in ordered_items:
        if remaining <= 0:
            break
        amount = min(item.weight, remaining)
        fraction = amount / item.weight
        total_value += fraction * item.value
        taken.append((item.name, fraction))
        remaining -= amount

    return total_value, taken


if __name__ == "__main__":
    available_items = [
        Item("gold", weight=10, value=60),
        Item("silver", weight=20, value=100),
        Item("bronze", weight=30, value=120),
    ]
    value, taken = fractional_knapsack(available_items, capacity=50)
    print(f"Best value: {value:.2f}")
    for name, fraction in taken:
        print(f"Take {fraction:.2%} of {name}.")
