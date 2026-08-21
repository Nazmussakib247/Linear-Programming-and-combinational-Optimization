"""Walk through a tiny simplex example using a tableau.

Problem:
    maximize 3x + 2y
    subject to x + y <= 4
               2x + y <= 5
               x, y >= 0

The implementation is intentionally small so the pivot operation is visible.
"""


def pivot(tableau: list[list[float]], pivot_row: int, pivot_column: int) -> None:
    """Perform one Gauss-Jordan pivot in place."""
    pivot_value = tableau[pivot_row][pivot_column]
    tableau[pivot_row] = [value / pivot_value for value in tableau[pivot_row]]

    for row_index, row in enumerate(tableau):
        if row_index == pivot_row:
            continue
        multiplier = row[pivot_column]
        tableau[row_index] = [
            current - multiplier * pivot_value_in_row
            for current, pivot_value_in_row in zip(row, tableau[pivot_row])
        ]


def print_tableau(tableau: list[list[float]]) -> None:
    for row in tableau:
        print("  ".join(f"{value:7.2f}" for value in row))
    print()


def main() -> None:
    # Columns: x, y, slack_1, slack_2, RHS.
    tableau = [
        [1, 1, 1, 0, 4],
        [2, 1, 0, 1, 5],
        [-3, -2, 0, 0, 0],
    ]

    print("Initial tableau:")
    print_tableau(tableau)

    # Enter x because it has the most negative objective coefficient.
    # Ratio test: 4/1 = 4 and 5/2 = 2.5, so row 1 leaves.
    pivot(tableau, pivot_row=1, pivot_column=0)
    print("After pivoting on x in the second constraint:")
    print_tableau(tableau)

    print("This first pivot illustrates how simplex moves toward a better corner.")


if __name__ == "__main__":
    main()
