# Linear Programming and Combinatorial Optimization

A human-readable, folder-wise collection of laboratory exercises for learning optimization from the ground up. Every folder contains small, focused Python programs. Files are numbered in learning order so that the repository can be studied sequentially.

## Learning path

| Order | Folder | Main idea |
|---:|---|---|
| 1 | `array` | Input, traversal, searching, and basic array operations |
| 2 | `linkedlist` | Nodes, traversal, insertion, deletion, and reversal |
| 3 | `linear_programming` | Modeling an LP, feasible solutions, and a small simplex example |
| 4 | `graph_algorithms` | Graph representation, shortest path, and minimum spanning tree |
| 5 | `combinatorial_optimization` | Greedy selection, knapsack, and assignment-style thinking |

## Naming convention

Each exercise follows the pattern `number_meaningful_name.py`. For example, `00_array_input.py` introduces input, while `01_array_traversal.py` builds on it. The number indicates the recommended order; the name explains the actual learning objective.

## Running a lab

The exercises use only the Python standard library unless a folder says otherwise. From the repository root, run a file with:

```bash
python3 array/00_array_input.py
```

Read the comments and function names first, then change the sample data and run the file again. The goal is to understand the algorithm rather than copy a final answer.

## Guiding style

The code favors clear names, small functions, explicit control flow, and comments that explain decisions. Each file is intentionally self-contained so that a learner can run and modify it without needing a framework.

## Future modules

The structure is ready for future labs on duality, integer programming, branch and bound, network flow, matching, scheduling, approximation algorithms, and solver-based modeling.
