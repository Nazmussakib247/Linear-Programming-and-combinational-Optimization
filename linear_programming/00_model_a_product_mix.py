"""Model a simple product-mix problem without using an external solver.

A workshop makes tables and chairs. The goal is to maximize profit while
respecting available wood and labor. This file focuses on modeling first.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Product:
    name: str
    wood_units: int
    labor_hours: int
    profit: int


TABLE = Product("table", wood_units=4, labor_hours=3, profit=40)
CHAIR = Product("chair", wood_units=2, labor_hours=1, profit=25)
AVAILABLE_WOOD = 40
AVAILABLE_LABOR = 20


def is_feasible(tables: int, chairs: int) -> bool:
    """Check non-negativity and both resource constraints."""
    if tables < 0 or chairs < 0:
        return False
    wood_used = tables * TABLE.wood_units + chairs * CHAIR.wood_units
    labor_used = tables * TABLE.labor_hours + chairs * CHAIR.labor_hours
    return wood_used <= AVAILABLE_WOOD and labor_used <= AVAILABLE_LABOR


def profit(tables: int, chairs: int) -> int:
    return tables * TABLE.profit + chairs * CHAIR.profit


def main() -> None:
    best_plan: tuple[int, int, int] | None = None
    for tables in range(AVAILABLE_WOOD // TABLE.wood_units + 1):
        for chairs in range(AVAILABLE_WOOD // CHAIR.wood_units + 1):
            if is_feasible(tables, chairs):
                candidate = (profit(tables, chairs), tables, chairs)
                if best_plan is None or candidate > best_plan:
                    best_plan = candidate

    assert best_plan is not None
    best_profit, tables, chairs = best_plan
    print(f"Make {tables} tables and {chairs} chairs.")
    print(f"Maximum profit: ${best_profit}")


if __name__ == "__main__":
    main()
