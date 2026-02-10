"""
Pathfinder - Unified interface for pathfinding algorithms.

Provides a single class that can run BFS, A*, or Bug2 on a grid,
useful for testing and comparing algorithms programmatically.
"""

from collections import deque
import heapq
import math


class Pathfinder:
    """Unified pathfinding interface supporting multiple algorithms."""

    def __init__(self, grid):
        """
        Args:
            grid: 2D list where 0 = open, 1 = wall
        """
        self.grid = grid
        self.rows = len(grid)
        self.cols = len(grid[0])
        self.directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    def bfs(self, start, goal):
        """Run BFS. Returns (path, nodes_explored)."""
        queue = deque([start])
        visited = {start}
        came_from = {start: None}
        explored = []

        while queue:
            current = queue.popleft()
            explored.append(current)

            if current == goal:
                return self._reconstruct(came_from, goal), explored

            for neighbor in self._neighbors(current):
                if neighbor not in visited:
                    visited.add(neighbor)
                    came_from[neighbor] = current
                    queue.append(neighbor)

        return [], explored

    def a_star(self, start, goal):
        """Run A*. Returns (path, nodes_explored)."""
        counter = 0
        h = lambda p: abs(p[0] - goal[0]) + abs(p[1] - goal[1])
        open_set = [(h(start), counter, start)]
        came_from = {start: None}
        g_score = {start: 0}
        explored = []

        while open_set:
            _, _, current = heapq.heappop(open_set)
            explored.append(current)

            if current == goal:
                return self._reconstruct(came_from, goal), explored

            for neighbor in self._neighbors(current):
                tentative_g = g_score[current] + 1
                if neighbor not in g_score or tentative_g < g_score[neighbor]:
                    g_score[neighbor] = tentative_g
                    counter += 1
                    heapq.heappush(open_set, (tentative_g + h(neighbor), counter, neighbor))
                    came_from[neighbor] = current

        return [], explored

    def _neighbors(self, pos):
        """Get walkable neighbors of a position."""
        result = []
        for dr, dc in self.directions:
            r, c = pos[0] + dr, pos[1] + dc
            if 0 <= r < self.rows and 0 <= c < self.cols and self.grid[r][c] == 0:
                result.append((r, c))
        return result

    def _reconstruct(self, came_from, goal):
        """Reconstruct path from came_from dict."""
        path = []
        current = goal
        while current is not None:
            path.append(current)
            current = came_from[current]
        path.reverse()
        return path
