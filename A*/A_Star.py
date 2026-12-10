"""A* pathfinding for graphs with non-negative edge costs."""

from heapq import heappop, heappush
from itertools import count


def a_star(
    graph: dict[str, list[tuple[str, float]]],
    start: str,
    goal: str,
    heuristic: dict[str, float],
) -> tuple[list[str], float] | None:
    """Return (lowest_cost_path, total_cost), or None if no path exists.

    Graph format:
        {"A": [("B", 2), ("C", 5)], ...}

    The heuristic maps each vertex to its estimated remaining cost.
    For an optimality guarantee, it must never overestimate the true
    remaining cost to the goal.
    """
    if start not in graph or goal not in graph:
        raise ValueError("Both start and goal must be graph vertices.")

    for node, edges in graph.items():
        for neighbor, edge_cost in edges:
            if edge_cost < 0:
                raise ValueError(
                    f"Negative edge cost from {node!r} to {neighbor!r}."
                )

    frontier = []
    tie_breaker = count()
    heappush(frontier, (heuristic.get(start, 0), next(tie_breaker), start))

    came_from: dict[str, str | None] = {start: None}
    cost_so_far = {start: 0.0}

    while frontier:
        _, _, current = heappop(frontier)

        if current == goal:
            path = []
            node: str | None = goal

            while node is not None:
                path.append(node)
                node = came_from[node]

            path.reverse()
            return path, cost_so_far[goal]

        for neighbor, edge_cost in graph.get(current, []):
            new_cost = cost_so_far[current] + edge_cost

            if new_cost < cost_so_far.get(neighbor, float("inf")):
                cost_so_far[neighbor] = new_cost
                came_from[neighbor] = current
                priority = new_cost + heuristic.get(neighbor, 0)
                heappush(frontier, (priority, next(tie_breaker), neighbor))

    return None


if __name__ == "__main__":
    example_graph = {
        "A": [("B", 1), ("C", 4)],
        "B": [("C", 2), ("D", 5)],
        "C": [("D", 1)],
        "D": [],
    }
    example_heuristic = {"A": 3, "B": 2, "C": 1, "D": 0}

    result = a_star(example_graph, "A", "D", example_heuristic)

    if result is None:
        print("No path found.")
    else:
        path, total_cost = result
        print("A* path:", " -> ".join(path))
        print("Total cost:", total_cost)
