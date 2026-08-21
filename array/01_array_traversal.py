"""Traverse an array and report each value with its position."""


def show_elements(numbers: list[int]) -> None:
    """Print every element in a learner-friendly format."""
    for index, number in enumerate(numbers):
        print(f"Index {index}: {number}")


def average(numbers: list[int]) -> float:
    """Return the arithmetic mean of a non-empty list."""
    if not numbers:
        raise ValueError("The array must contain at least one number.")
    return sum(numbers) / len(numbers)


def main() -> None:
    numbers = [12, 5, 19, 7, 3]
    show_elements(numbers)
    print(f"Average: {average(numbers):.2f}")


if __name__ == "__main__":
    main()
