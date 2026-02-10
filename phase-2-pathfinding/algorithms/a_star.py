"""
A* (A-Star) Pathfinding Algorithm

A* uses a heuristic to guide the search toward the goal, making it much more
efficient than BFS while still finding the optimal path.

f(n) = g(n) + h(n)
  - g(n): actual cost from start to current node
  - h(n): estimated cost from current node to goal (heuristic)

Usage:
    python a_star.py
"""

import heapq


def heuristic(a, b):
    """Manhattan distance heuristic."""
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def a_star(grid, start, goal):
    """
    Find the shortest path from start to goal using A*.

    Args:
        grid: 2D list where 0 = open, 1 = wall
        start: (row, col) tuple for starting position
        goal: (row, col) tuple for goal position

    Returns:
        Tuple of (path, visited_order):
            path: list of (row, col) tuples, or empty list if no path
            visited_order: list of nodes in the order they were explored
    """
    rows = len(grid)
    cols = len(grid[0])
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    # Priority queue: (f_score, counter, position)
    # counter breaks ties so heapq doesn't compare tuples
    counter = 0
    open_set = [(heuristic(start, goal), counter, start)]
    came_from = {start: None}
    g_score = {start: 0}
    visited_order = []

    while open_set:
        f, _, current = heapq.heappop(open_set)

        if current == goal:
            path = []
            while current is not None:
                path.append(current)
                current = came_from[current]
            path.reverse()
            return path, visited_order

        visited_order.append(current)

        for dr, dc in directions:
            neighbor = (current[0] + dr, current[1] + dc)
            r, c = neighbor

            if not (0 <= r < rows and 0 <= c < cols) or grid[r][c] == 1:
                continue

            tentative_g = g_score[current] + 1

            if neighbor not in g_score or tentative_g < g_score[neighbor]:
                g_score[neighbor] = tentative_g
                f_score = tentative_g + heuristic(neighbor, goal)
                counter += 1
                heapq.heappush(open_set, (f_score, counter, neighbor))
                came_from[neighbor] = current

    return [], visited_order  # No path found


def print_grid_with_path(grid, path, visited, start, goal):
    """Print grid showing the path and explored nodes."""
    path_set = set(path)
    visited_set = set(visited)

    for r in range(len(grid)):
        row_str = ""
        for c in range(len(grid[0])):
            if (r, c) == start:
                row_str += " S "
            elif (r, c) == goal:
                row_str += " G "
            elif (r, c) in path_set:
                row_str += " * "
            elif (r, c) in visited_set:
                row_str += " ~ "
            elif grid[r][c] == 1:
                row_str += " # "
            else:
                row_str += " . "
        print(row_str)


# --- Demo ---
if __name__ == "__main__":
    demo_grid = [
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 1, 1, 1, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 1, 0, 0, 0, 0],
        [0, 1, 1, 1, 0, 1, 0, 0, 0, 0],
        [0, 0, 0, 1, 0, 0, 0, 1, 1, 0],
        [0, 0, 0, 1, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 1, 1, 1, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    ]

    start_pos = (0, 0)
    goal_pos = (7, 9)

    print("A* Pathfinding Demo")
    print("=" * 30)
    print(f"Start: {start_pos}")
    print(f"Goal:  {goal_pos}")
    print()

    path, visited = a_star(demo_grid, start_pos, goal_pos)

    if path:
        print(f"Path found! Length: {len(path)} steps")
        print(f"Nodes explored: {len(visited)}")
        print()
        print("Legend: S=Start, G=Goal, *=Path, ~=Explored, #=Wall, .=Open")
        print()
        print_grid_with_path(demo_grid, path, visited, start_pos, goal_pos)
    else:
        print("No path found!")
        print(f"Nodes explored: {len(visited)}")
