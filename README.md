# Linear Programming and Combinatorial Optimization

This repository contains a folder-wise, human-readable laboratory course for **Linear Programming (LP)** and **Combinatorial Optimization**. The files are intentionally small and self-contained so that each concept can be studied, modified, and executed independently.

## Course roadmap

| Order | Folder | Topics covered |
|---:|---|---|
| 1 | `linear_programming/` | Mathematical modeling, product-mix decisions, simplex pivoting, and primal-dual values |
| 2 | `integer_programming/` | Integer decisions, continuous relaxation, and integrality gap |
| 3 | `combinatorial_optimization/` | Fractional knapsack, 0-1 knapsack, greedy set cover, and assignment |
| 4 | `network_optimization/` | Graph representation, BFS, shortest path, minimum spanning tree, and maximum flow |

## File naming system

The example naming pattern is used consistently throughout the course folders: `00_`, `01_`, `02_`, and so on. The number indicates the recommended learning order, while the rest of the filename describes the lab objective. For example, `linear_programming/02_primal_dual_values.py` is the third LP lab and focuses on primal-dual comparison.

## Folder contents

### `linear_programming/`

The labs begin with a product-mix model, then introduce a simplex tableau pivot, and finally compare a primal problem with its dual. The examples emphasize decision variables, constraints, objective functions, feasibility, and optimality.

### `integer_programming/`

The integer-programming lab compares a continuous relaxation with an integral solution. This highlights why a fractional answer may not be usable when decisions represent whole projects, machines, vehicles, or people.

### `combinatorial_optimization/`

This folder contains discrete optimization examples: fractional knapsack, exact 0-1 knapsack using dynamic programming, greedy set cover, and one-to-one assignment.

### `network_optimization/`

Network-oriented labs cover adjacency-list representation with BFS, Dijkstra shortest path, Kruskal minimum spanning tree, and Edmonds-Karp maximum flow.

## How to run a lab

The current labs use only the Python standard library. From the repository root, run for example:

```bash
python3 linear_programming/00_model_a_product_mix.py
python3 integer_programming/00_continuous_relaxation_vs_integer.py
python3 combinatorial_optimization/03_assignment_problem.py
python3 network_optimization/03_max_flow.py
```

Every file includes comments, descriptive function names, sample data, and a runnable `main` block. The intended workflow is to read the model, change the sample input, run it again, and compare the result with the optimization objective.

## Planned extensions

The structure is ready for further course labs on transportation and transshipment, branch and bound, cutting planes, matching, scheduling, traveling salesman, approximation algorithms, and solver-based LP/MIP modeling.
