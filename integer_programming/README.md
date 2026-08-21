# Integer Programming

This folder studies optimization problems where some or all decisions must be whole numbers. The notebooks show why a continuous relaxation can produce an unusable fractional plan and how branch and bound searches the discrete solution space.

## Notebook sequence

| Order | Notebook | Focus |
|---:|---|---|
| 00 | `00_continuous_relaxation_vs_integer.ipynb` | Compare relaxed and integral solutions |
| 01 | `01_branch_and_bound_knapsack.ipynb` | Prune an integer knapsack search with upper bounds |

Pay attention to the difference between a mathematically attractive relaxation and a decision that is actually implementable.
