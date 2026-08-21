"""Compare the optimal values of a small primal and its dual.

Primal:
    maximize 3x + 2y
    subject to x + y <= 4
               2x + y <= 5
               x, y >= 0

Dual:
    minimize 4u + 5v
    subject to u + 2v >= 3
               u + v >= 2
               u, v >= 0

For this small example, enumeration keeps the idea visible without requiring
an external solver. The matching objective values illustrate strong duality.
"""


def best_primal() -> tuple[int, int, int]:
    best = (-1, 0, 0)
    for x in range(6):
        for y in range(6):
            if x + y <= 4 and 2 * x + y <= 5:
                value = 3 * x + 2 * y
                best = max(best, (value, x, y))
    return best


def best_dual() -> tuple[int, int, int]:
    best = (10**9, 0, 0)
    for u in range(6):
        for v in range(6):
            if u + 2 * v >= 3 and u + v >= 2:
                value = 4 * u + 5 * v
                best = min(best, (value, u, v))
    return best


def main() -> None:
    primal_value, x, y = best_primal()
    dual_value, u, v = best_dual()
    print(f"Primal optimum: {primal_value} at x={x}, y={y}")
    print(f"Dual optimum:   {dual_value} at u={u}, v={v}")
    print("Values match:", primal_value == dual_value)


if __name__ == "__main__":
    main()
