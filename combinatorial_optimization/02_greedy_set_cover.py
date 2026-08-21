"""Choose a small collection of sets that covers every required element."""


def greedy_set_cover(
    universe: set[str], sets_by_name: dict[str, set[str]]
) -> list[str]:
    uncovered = set(universe)
    selected: list[str] = []

    while uncovered:
        best_name, best_set = max(
            sets_by_name.items(),
            key=lambda pair: len(pair[1] & uncovered),
        )
        newly_covered = best_set & uncovered
        if not newly_covered:
            raise ValueError("The available sets cannot cover the full universe.")
        selected.append(best_name)
        uncovered -= newly_covered

    return selected


if __name__ == "__main__":
    cities = {"Dhaka", "Chattogram", "Rajshahi", "Khulna", "Sylhet"}
    service_zones = {
        "Zone-A": {"Dhaka", "Rajshahi"},
        "Zone-B": {"Chattogram", "Sylhet"},
        "Zone-C": {"Dhaka", "Khulna", "Sylhet"},
        "Zone-D": {"Rajshahi", "Khulna"},
    }
    selected = greedy_set_cover(cities, service_zones)
    print("Selected zones:", ", ".join(selected))
