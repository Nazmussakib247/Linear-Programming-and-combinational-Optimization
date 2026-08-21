# Linear Programming and Combinatorial Optimization

This repository is a notebook-based laboratory course for **Linear Programming**, **Combinatorial Optimization**, **Network Optimization**, and their connection to **Artificial Intelligence and Machine Learning**. Every lab is stored as a numbered `.ipynb` file with explanation, runnable code, sample output, and a practice prompt.

## Course roadmap

| Order | Folder | Main topics |
|---:|---|---|
| 1 | `linear_programming/` | Product-mix modeling, simplex pivoting, and primal-dual values |
| 2 | `integer_programming/` | Continuous relaxation, integer decisions, and integrality gap |
| 3 | `combinatorial_optimization/` | Knapsack, set cover, and assignment |
| 4 | `network_optimization/` | BFS, shortest path, minimum spanning tree, and maximum flow |
| 5 | `ai_optimization/` | Gradient descent, linear regression, K-means, and neural-network training |

## Notebook naming system

Every notebook follows the same course-wide pattern: `00_`, `01_`, `02_`, and so on. The number represents the recommended learning order inside that folder, while the remaining filename explains the lab objective. For example, `ai_optimization/01_kmeans_clustering_objective.ipynb` is the second AI optimization lab and focuses on the clustering objective.

## AI-related labs

The AI module explains that model training is also an optimization process. The gradient-descent notebook minimizes mean squared error for linear regression. The K-means notebook makes the within-cluster distance objective visible. The neural-network notebook implements forward propagation, backpropagation, and gradient descent from scratch with NumPy. These labs deliberately avoid hiding the mathematics behind a high-level framework.

## How to use the notebooks

Open any `.ipynb` file in Jupyter Notebook, JupyterLab, Google Colab, or VS Code. Run the cells from top to bottom, inspect the output, and then change the sample inputs or hyperparameters. The current notebooks use Python's standard library, NumPy, and Matplotlib.

For example:

```bash
jupyter notebook
```

Then open a notebook such as:

```text
ai_optimization/00_gradient_descent_linear_regression.ipynb
```

## Learning style

Each notebook is intentionally self-contained. Markdown cells explain the idea, code cells implement it step by step, and the final practice cell suggests a small experiment. The aim is to understand the model, constraints, objective function, algorithm, and result—not merely to run a black-box solver.

## Planned extensions

Future notebooks can cover transportation and transshipment, branch and bound, cutting planes, matching, scheduling, traveling salesman, approximation algorithms, reinforcement-learning objectives, and solver-based LP/MIP modeling.
