"""Find the first occurrence of a target value using linear search."""


def linear_search(numbers: list[int], target: int) -> int:
    """Return the target index, or -1 when the target is absent."""
    for index, number in enumerate(numbers):
        if number == target:
            return index
    return -1


def main() -> None:
    numbers = [8, 4, 11, 6, 15]
    target = 6
    position = linear_search(numbers, target)

    if position == -1:
        print(f"{target} was not found.")
    else:
        print(f"{target} was found at index {position}.")


if __name__ == "__main__":
    main()
