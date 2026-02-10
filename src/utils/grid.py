"""
Grid utilities for creating, loading, and printing grids.
"""

import random


def create_grid(rows, cols, wall_probability=0.2, seed=None):
    """
    Create a random grid with walls.

    Args:
        rows: Number of rows
        cols: Number of columns
        wall_probability: Chance each cell is a wall (0.0 to 1.0)
        seed: Random seed for reproducibility

    Returns:
        2D list where 0 = open, 1 = wall
    """
    if seed is not None:
        random.seed(seed)

    grid = []
    for r in range(rows):
        row = []
        for c in range(cols):
            row.append(1 if random.random() < wall_probability else 0)
        grid.append(row)

    # Ensure start and goal corners are open
    grid[0][0] = 0
    grid[rows - 1][cols - 1] = 0

    return grid


def print_grid(grid, path=None, start=None, goal=None):
    """
    Print a grid to the console.

    Args:
        grid: 2D list (0=open, 1=wall)
        path: Optional set or list of (row, col) tuples to highlight
        start: Optional (row, col) start position
        goal: Optional (row, col) goal position
    """
    path_set = set(path) if path else set()

    for r in range(len(grid)):
        row_str = ""
        for c in range(len(grid[0])):
            pos = (r, c)
            if pos == start:
                row_str += " S "
            elif pos == goal:
                row_str += " G "
            elif pos in path_set:
                row_str += " * "
            elif grid[r][c] == 1:
                row_str += " # "
            else:
                row_str += " . "
        print(row_str)


def grid_to_string(grid):
    """Convert grid to a string for saving/loading."""
    lines = []
    for row in grid:
        lines.append("".join(str(cell) for cell in row))
    return "\n".join(lines)


def string_to_grid(text):
    """Load a grid from a string."""
    grid = []
    for line in text.strip().split("\n"):
        grid.append([int(ch) for ch in line.strip()])
    return grid
