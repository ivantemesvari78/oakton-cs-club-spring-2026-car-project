"""
Bug Algorithm (Bug2 variant) for Reactive Pathfinding

Unlike A* and BFS, the Bug Algorithm does NOT need a complete map.
It only uses local sensor data (what's directly around the robot),
making it ideal for a real car with ultrasonic sensors.

How Bug2 works:
1. Draw an imaginary line from start to goal (the "M-line")
2. Move toward the goal along the M-line
3. When you hit an obstacle, follow the wall
4. When you return to the M-line AND are closer to the goal, leave the wall
5. Repeat until you reach the goal

Usage:
    python bug_algorithm.py
"""

import math


def distance(a, b):
    """Euclidean distance between two points."""
    return math.sqrt((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2)


def on_m_line(pos, start, goal, tolerance=0.5):
    """Check if a position is on the line from start to goal."""
    if start[0] == goal[0] and start[1] == goal[1]:
        return True

    dx = goal[1] - start[1]
    dy = goal[0] - start[0]
    length = math.sqrt(dx * dx + dy * dy)

    # Distance from point to line
    dist_to_line = abs(dy * pos[1] - dx * pos[0]
                       + goal[1] * start[0] - goal[0] * start[1]) / length

    return dist_to_line < tolerance


def get_neighbors(pos, grid):
    """Get walkable neighbor cells."""
    rows, cols = len(grid), len(grid[0])
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    neighbors = []
    for dr, dc in directions:
        r, c = pos[0] + dr, pos[1] + dc
        if 0 <= r < rows and 0 <= c < cols:
            neighbors.append(((r, c), grid[r][c] == 1))
    return neighbors


def bug2(grid, start, goal, max_steps=1000):
    """
    Bug2 pathfinding algorithm simulation.

    Args:
        grid: 2D list where 0 = open, 1 = wall
        start: (row, col) starting position
        goal: (row, col) goal position
        max_steps: safety limit to prevent infinite loops

    Returns:
        List of (row, col) positions visited (the path taken).
    """
    pos = start
    path = [pos]
    mode = "go_to_goal"  # or "follow_wall"
    wall_follow_start = None
    steps = 0

    directions = [(-1, 0), (0, 1), (1, 0), (0, -1)]  # N, E, S, W

    while pos != goal and steps < max_steps:
        steps += 1

        if mode == "go_to_goal":
            # Move toward goal: pick the open neighbor closest to goal
            best = None
            best_dist = float("inf")

            for (nr, nc), is_wall in get_neighbors(pos, grid):
                if not is_wall:
                    d = distance((nr, nc), goal)
                    if d < best_dist:
                        best_dist = d
                        best = (nr, nc)

            if best is None:
                break  # Stuck with no open neighbors

            # Check if the direct path toward goal is blocked
            dr = 0 if goal[0] == pos[0] else (1 if goal[0] > pos[0] else -1)
            dc = 0 if goal[1] == pos[1] else (1 if goal[1] > pos[1] else -1)
            direct = (pos[0] + dr, pos[1] + dc)

            rows, cols = len(grid), len(grid[0])
            if (0 <= direct[0] < rows and 0 <= direct[1] < cols
                    and grid[direct[0]][direct[1]] == 0):
                # Direct path is open
                pos = direct
            elif best_dist < distance(pos, goal):
                pos = best
            else:
                # Hit a wall, switch to wall following
                mode = "follow_wall"
                wall_follow_start = pos
                continue

            path.append(pos)

        elif mode == "follow_wall":
            # Simple right-hand wall following
            moved = False
            for dr, dc in directions:
                nr, nc = pos[0] + dr, pos[1] + dc
                if (0 <= nr < rows and 0 <= nc < cols
                        and grid[nr][nc] == 0
                        and (nr, nc) not in set(path[-5:])):
                    pos = (nr, nc)
                    path.append(pos)
                    moved = True
                    break

            if not moved:
                # Backtrack: allow revisiting recent cells
                for dr, dc in directions:
                    nr, nc = pos[0] + dr, pos[1] + dc
                    if (0 <= nr < rows and 0 <= nc < cols
                            and grid[nr][nc] == 0):
                        pos = (nr, nc)
                        path.append(pos)
                        moved = True
                        break

            if not moved:
                break  # Completely stuck

            # Check if we should leave the wall
            if (on_m_line(pos, start, goal)
                    and distance(pos, goal) < distance(wall_follow_start, goal)
                    and pos != wall_follow_start):
                mode = "go_to_goal"
                wall_follow_start = None

    return path


def print_grid_with_path(grid, path, start, goal):
    """Print grid with Bug2 path."""
    path_set = set(path)
    for r in range(len(grid)):
        row_str = ""
        for c in range(len(grid[0])):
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

    print("Bug2 Algorithm Demo")
    print("=" * 30)
    print(f"Start: {start_pos}")
    print(f"Goal:  {goal_pos}")
    print()
    print("Note: Bug2 does NOT use a map. It only uses local sensor data.")
    print("The path may not be optimal, but it works without a full map.")
    print()

    path = bug2(demo_grid, start_pos, goal_pos)

    if path and path[-1] == goal_pos:
        print(f"Goal reached! Steps taken: {len(path)}")
    else:
        print(f"Stopped after {len(path)} steps (may not have reached goal)")

    print()
    print_grid_with_path(demo_grid, path, start_pos, goal_pos)
