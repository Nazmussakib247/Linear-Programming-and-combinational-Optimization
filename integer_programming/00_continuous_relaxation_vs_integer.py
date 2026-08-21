"""Compare a relaxed production plan with an integer production plan.

The continuous relaxation permits fractional quantities. The integer model
requires whole products, which is common when decisions represent machines,
vehicles, projects, or people.
"""


def feasible(x: float, y: float) -> bool:
    return x >= 0 and y >= 0 and 2 * x + y <= 7 and x + 2 * y <= 7


def objective(x: float, y: float) -> float:
    return 5 * x + 4 * y


def solve_integer_model() -> tuple[int, int, int]:
    best = (-1, 0, 0)
    for x in range(9):
        for y in range(9):
            if feasible(x, y):
                candidate = (int(objective(x, y)), x, y)
                best = max(best, candidate)
    return best


def solve_relaxation_on_grid() -> tuple[float, float, float]:
    """Use a fine grid to make the relaxation idea observable without a solver."""
    best = (-1.0, 0.0, 0.0)
    step = 0.01
    for x_step in range(701):
        x = x_step * step
        for y_step in range(701):
            y = y_step * step
            if feasible(x, y) and objective(x, y) > best[0]:
                best = (objective(x, y), x, y)
    return best


def main() -> None:
    integer_value, integer_x, integer_y = solve_integer_model()
    relaxed_value, relaxed_x, relaxed_y = solve_relaxation_on_grid()
    print(f"Integer solution: x={integer_x}, y={integer_y}, value={integer_value}")
    print(f"Relaxed solution: x={relaxed_x:.2f}, y={relaxed_y:.2f}, value={relaxed_value:.2f}")
    print(f"Integrality gap: {relaxed_value - integer_value:.2f}")


if __name__ == "__main__":
    main()
