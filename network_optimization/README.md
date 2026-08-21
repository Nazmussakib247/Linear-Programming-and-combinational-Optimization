# Network Optimization

This folder models optimization and decision problems on graphs and networks. The notebooks progress from graph representation and traversal to shortest paths, low-cost connectivity, flow, matching, and dependency ordering.

## Notebook sequence

| Order | Notebook | Focus |
|---:|---|---|
| 00 | `00_graph_representation.ipynb` | Represent a graph and traverse it with BFS |
| 01 | `01_dijkstra_shortest_path.ipynb` | Find shortest paths with non-negative weights |
| 02 | `02_kruskal_minimum_spanning_tree.ipynb` | Connect all vertices at minimum total cost |
| 03 | `03_max_flow.ipynb` | Compute the maximum flow through a capacity network |
| 04 | `04_bipartite_matching.ipynb` | Assign compatible workers and tasks without duplication |
| 05 | `05_topological_ordering.ipynb` | Respect prerequisites in a directed acyclic graph |

These patterns appear in routing, communication networks, project planning, resource assignment, and supply-chain systems.
