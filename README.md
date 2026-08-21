# Linear Programming and Combinatorial Optimization

This repository is a notebook-based laboratory course for **Linear Programming**, **Integer Programming**, **Combinatorial Optimization**, **Network Optimization**, and their connection to **Artificial Intelligence and Machine Learning**. Every lab is stored as a numbered `.ipynb` file with explanation, runnable code, sample output, and a practice prompt.

## Course roadmap

| Folder | Topics |
|---|---|
| `linear_programming/` | Product mix, simplex pivot, primal-dual values, transportation model, sensitivity analysis |
| `integer_programming/` | Continuous relaxation, integrality gap, branch and bound |
| `combinatorial_optimization/` | Fractional and 0–1 knapsack, set cover, assignment, TSP, deadline scheduling |
| `network_optimization/` | BFS, Dijkstra, minimum spanning tree, maximum flow, bipartite matching, topological ordering |
| `ai_optimization/` | Linear regression, K-means, neural networks, logistic regression, L2 regularization, PCA |

The repository now contains **25 notebooks**. The numbering inside each folder shows the recommended learning order. For example, `combinatorial_optimization/04_traveling_salesperson.ipynb` is the fifth combinatorial-optimization lab.

## New optimization labs

The Linear Programming module now includes transportation modeling and sensitivity analysis. The Integer Programming module includes a branch-and-bound knapsack search. The Combinatorial Optimization module includes exact Traveling Salesperson search and greedy single-machine scheduling. The Network Optimization module includes bipartite matching and topological ordering.

## New AI-related labs

The AI module makes the optimization behind machine learning visible. Gradient descent minimizes regression error, logistic regression minimizes log loss, K-means reduces within-cluster distance, L2 regularization changes the training objective, PCA evaluates reconstruction error, and the neural-network notebook implements forward propagation and backpropagation from scratch with NumPy.

## How to use the notebooks

Open any `.ipynb` file in Jupyter Notebook, JupyterLab, Google Colab, or VS Code. Run the cells from top to bottom, inspect the output, and then change the sample inputs or parameters. The notebooks use Python, NumPy, and Matplotlib.

```bash
jupyter notebook
```

Every notebook is self-contained. Markdown cells explain the concept, code cells implement the algorithm step by step, and the final practice cell suggests a small experiment. The goal is to understand the objective function, constraints, algorithm, and result rather than merely calling a black-box solver.

## Commit convention

Each new notebook is committed separately with a meaningful message that describes the lab. This keeps the Git history aligned with the learning path and makes it easy to review or revert one exercise at a time.

## Planned extensions

Future notebooks can cover transshipment, cutting planes, matching algorithms such as Hungarian method, vehicle routing, approximation algorithms, reinforcement-learning objectives, and solver-based LP/MIP modeling.
