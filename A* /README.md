[README.md](https://github.com/user-attachments/files/36134381/README.md)

# Search Algorithms

A beginner-friendly collection of graph search and traversal algorithms implemented in **Python**.

Each algorithm has its own folder containing a readable implementation and an explanation of how it works, when to use it, and its complexity.

## Algorithms

| Algorithm | Folder | Main idea | Typical use |
|---|---|---|---|
| Breadth-First Search (BFS) | [Breadth First Search](./Breadth%20First%20Search/) | Explores level by level using a queue | Shortest path in an unweighted graph |
| Depth-First Search (DFS) | [Depth First Search](./Depth%20First%20Search/) | Explores deeply before backtracking | Traversal, connectivity, backtracking |
| A* Search | [A*](./A*%20/) | Uses path cost plus a heuristic | Cost-aware pathfinding |

## Project structure

```text
Search_Algorithms/
├── README.md
├── A* /
│   ├── A_Star.py
│   └── README.md
├── Breadth First Search/
│   ├── BFS_Algo.py
│   └── README.md
└── Depth First Search/
    ├── DFS_Algo.py
    └── README.md
```

## Requirements

- Python 3.10 or newer
- No third-party packages are required.

## Run the programs

Run these commands from the repository's root directory:

```bash
python "Breadth First Search/BFS_Algo.py"
python "Depth First Search/DFS_Algo.py"
python "A* /A_Star.py"
```

If your system uses `python3`, replace `python` with `python3`.

## Complexity overview

For a graph with V vertices and E edges:

| Algorithm | Time complexity | Extra space |
|---|---:|---:|
| BFS | O(V + E) | O(V) |
| DFS | O(V + E) | O(V) |
| A* | Can be exponential in the worst case; depends strongly on the heuristic | Can be exponential in the worst case |

BFS and DFS use adjacency lists. A* uses non-negative edge costs. For A* to guarantee an optimal path, its heuristic must be admissible: it must never overestimate the remaining cost.

## Suggested learning order

1. **BFS:** understand queues and level-by-level traversal.
2. **DFS:** understand stacks and backtracking.
3. **A*:** understand priority queues, path costs, and heuristics.

## Contributing

Keep each implementation easy to read, include a runnable example, and update the relevant README when changing an algorithm.

## Author

**Atish Yadav**
