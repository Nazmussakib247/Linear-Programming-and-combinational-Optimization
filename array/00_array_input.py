"""Read a list of numbers and display a small summary.

This first lab focuses on input handling and turning text into a Python list.
"""


def read_numbers() -> list[int]:
    """Read space-separated integers from the user."""
    raw_values = input("Enter integers separated by spaces: ").split()
    return [int(value) for value in raw_values]


def main() -> None:
    numbers = read_numbers()
    print(f"Numbers: {numbers}")
    print(f"Count: {len(numbers)}")
    print(f"Total: {sum(numbers)}")


if __name__ == "__main__":
    main()
