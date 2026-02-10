"""
Breadth-First Search (BFS) Pathfinding Algorithm

BFS explores all neighbors at the current depth before moving to the next level.
It guarantees the shortest path on an unweighted grid.

Usage:
    python bfs.py
"""

from collections import deque


def bfs(grid, start, goal):
    """
    Find the shortest path from start to goal using BFS.

    Args:
        grid: 2D list where 0 = open, 1 = wall
        start: (row, col) tuple for starting position
        goal: (row, col) tuple for goal position

    Returns:
        List of (row, col) tuples representing the path, or empty list if no path.
    """
    rows = len(grid)
    cols = len(grid[0])

    # Directions: up, down, left, right
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    queue = deque([start])
    visited = {start}
    came_from = {start: None}

    while queue:
        current = queue.popleft()

        if current == goal:
            # Reconstruct path
            path = []
            while current is not None:
                path.append(current)
                current = came_from[current]
            path.reverse()
            return path

        for dr, dc in directions:
            neighbor = (current[0] + dr, current[1] + dc)
            r, c = neighbor

            if (0 <= r < rows and 0 <= c < cols
                    and grid[r][c] == 0
                    and neighbor not in visited):
                visited.add(neighbor)
                came_from[neighbor] = current
                queue.append(neighbor)

    return []  # No path found


def print_grid_with_path(grid, path, start, goal):
    """Print the grid with the path marked."""
    path_set = set(path)
    rows = len(grid)
    cols = len(grid[0])

    for r in range(rows):
        row_str = ""
        for c in range(cols):
            if (r, c) == start:
                row_str += " S "
            elif (r, c) == goal:
                row_str += " G "
            elif (r, c) in path_set:
                row_str += " * "
            elif grid[r][c] == 1:
                row_str += " # "
            else:
                row_str += " . "
        print(row_str)


# --- Demo ---
if __name__ == "__main__":
    # 0 = open space, 1 = wall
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

    print("BFS Pathfinding Demo")
    print("=" * 30)
    print(f"Start: {start_pos}")
    print(f"Goal:  {goal_pos}")
    print()

    path = bfs(demo_grid, start_pos, goal_pos)

    if path:
        print(f"Path found! Length: {len(path)} steps")
        print()
        print_grid_with_path(demo_grid, path, start_pos, goal_pos)
    else:
        print("No path found!")
