"""
Interactive Grid Pathfinding Simulation (Pygame)

A visual tool to experiment with pathfinding algorithms on a grid.
Place walls, set start/goal, and watch algorithms find paths in real time.

Controls:
    Left-click      - Toggle wall on/off
    S + click        - Set start position
    G + click        - Set goal position
    1               - Run BFS
    2               - Run A*
    R               - Reset path (keep walls)
    C               - Clear everything

Requirements:
    pip install pygame

Usage:
    python grid_simulation.py
"""

import sys
import os
import time
from collections import deque
import heapq

try:
    import pygame
except ImportError:
    print("Pygame is required. Install it with: pip install pygame")
    sys.exit(1)

# --- Configuration ---
WINDOW_WIDTH = 800
WINDOW_HEIGHT = 650
GRID_ROWS = 20
GRID_COLS = 30
CELL_SIZE = min((WINDOW_WIDTH) // GRID_COLS, (WINDOW_HEIGHT - 50) // GRID_ROWS)
TOOLBAR_HEIGHT = 50

# Colors
WHITE = (255, 255, 255)
BLACK = (40, 40, 40)
GRAY = (200, 200, 200)
DARK_GRAY = (100, 100, 100)
GREEN = (46, 204, 113)
RED = (231, 76, 60)
BLUE = (52, 152, 219)
YELLOW = (241, 196, 15)
LIGHT_BLUE = (174, 214, 241)
PURPLE = (155, 89, 182)

# Cell states
OPEN = 0
WALL = 1


class PathfindingSimulation:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption(
            "Oakton CS Club - Pathfinding Simulator"
        )
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont("consolas", 14)
        self.big_font = pygame.font.SysFont("consolas", 16, bold=True)

        # Grid state
        self.grid = [[OPEN] * GRID_COLS for _ in range(GRID_ROWS)]
        self.start = (1, 1)
        self.goal = (GRID_ROWS - 2, GRID_COLS - 2)
        self.path = []
        self.visited = []
        self.algorithm_name = ""
        self.status = "Click to place walls. Press 1 for BFS, 2 for A*"

        # Interaction state
        self.setting_start = False
        self.setting_goal = False
        self.mouse_down = False
        self.draw_mode = None  # True = drawing walls, False = erasing walls

    def run(self):
        """Main game loop."""
        running = True
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.KEYDOWN:
                    self.handle_key(event.key)
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    if event.button == 1:
                        self.mouse_down = True
                        self.handle_click(event.pos)
                elif event.type == pygame.MOUSEBUTTONUP:
                    if event.button == 1:
                        self.mouse_down = False
                        self.draw_mode = None
                elif event.type == pygame.MOUSEMOTION:
                    if self.mouse_down:
                        self.handle_drag(event.pos)

            self.draw()
            self.clock.tick(60)

        pygame.quit()

    def handle_key(self, key):
        """Handle keyboard input."""
        if key == pygame.K_s:
            self.setting_start = True
            self.setting_goal = False
            self.status = "Click to set START position"
        elif key == pygame.K_g:
            self.setting_start = False
            self.setting_goal = True
            self.status = "Click to set GOAL position"
        elif key == pygame.K_1:
            self.run_bfs()
        elif key == pygame.K_2:
            self.run_a_star()
        elif key == pygame.K_r:
            self.path = []
            self.visited = []
            self.algorithm_name = ""
            self.status = "Path cleared. Press 1 for BFS, 2 for A*"
        elif key == pygame.K_c:
            self.grid = [[OPEN] * GRID_COLS for _ in range(GRID_ROWS)]
            self.path = []
            self.visited = []
            self.algorithm_name = ""
            self.status = "Grid cleared."

    def get_grid_pos(self, screen_pos):
        """Convert screen position to grid (row, col)."""
        x, y = screen_pos
        col = x // CELL_SIZE
        row = (y - TOOLBAR_HEIGHT) // CELL_SIZE
        if 0 <= row < GRID_ROWS and 0 <= col < GRID_COLS:
            return (row, col)
        return None

    def handle_click(self, pos):
        """Handle mouse click."""
        grid_pos = self.get_grid_pos(pos)
        if grid_pos is None:
            return

        if self.setting_start:
            self.start = grid_pos
            self.setting_start = False
            self.status = f"Start set to {grid_pos}"
        elif self.setting_goal:
            self.goal = grid_pos
            self.setting_goal = False
            self.status = f"Goal set to {grid_pos}"
        else:
            r, c = grid_pos
            if grid_pos != self.start and grid_pos != self.goal:
                if self.grid[r][c] == OPEN:
                    self.grid[r][c] = WALL
                    self.draw_mode = True
                else:
                    self.grid[r][c] = OPEN
                    self.draw_mode = False

    def handle_drag(self, pos):
        """Handle mouse drag for painting walls."""
        grid_pos = self.get_grid_pos(pos)
        if grid_pos is None or self.draw_mode is None:
            return
        r, c = grid_pos
        if grid_pos != self.start and grid_pos != self.goal:
            self.grid[r][c] = WALL if self.draw_mode else OPEN

    def run_bfs(self):
        """Execute BFS and store results."""
        self.path = []
        self.visited = []
        self.algorithm_name = "BFS"
        self.status = "Running BFS..."

        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        queue = deque([self.start])
        visited = {self.start}
        came_from = {self.start: None}
        visit_order = []

        while queue:
            current = queue.popleft()
            visit_order.append(current)

            if current == self.goal:
                path = []
                while current is not None:
                    path.append(current)
                    current = came_from[current]
                path.reverse()
                self.path = path
                self.visited = visit_order
                self.status = f"BFS: Path found! {len(path)} steps, {len(visit_order)} explored"
                return

            for dr, dc in directions:
                nr, nc = current[0] + dr, current[1] + dc
                neighbor = (nr, nc)
                if (0 <= nr < GRID_ROWS and 0 <= nc < GRID_COLS
                        and self.grid[nr][nc] == OPEN
                        and neighbor not in visited):
                    visited.add(neighbor)
                    came_from[neighbor] = current
                    queue.append(neighbor)

        self.visited = visit_order
        self.status = f"BFS: No path found! {len(visit_order)} nodes explored"

    def run_a_star(self):
        """Execute A* and store results."""
        self.path = []
        self.visited = []
        self.algorithm_name = "A*"
        self.status = "Running A*..."

        def h(pos):
            return abs(pos[0] - self.goal[0]) + abs(pos[1] - self.goal[1])

        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        counter = 0
        open_set = [(h(self.start), counter, self.start)]
        came_from = {self.start: None}
        g_score = {self.start: 0}
        visit_order = []

        while open_set:
            _, _, current = heapq.heappop(open_set)
            visit_order.append(current)

            if current == self.goal:
                path = []
                while current is not None:
                    path.append(current)
                    current = came_from[current]
                path.reverse()
                self.path = path
                self.visited = visit_order
                self.status = f"A*: Path found! {len(path)} steps, {len(visit_order)} explored"
                return

            for dr, dc in directions:
                nr, nc = current[0] + dr, current[1] + dc
                neighbor = (nr, nc)
                if not (0 <= nr < GRID_ROWS and 0 <= nc < GRID_COLS):
                    continue
                if self.grid[nr][nc] == WALL:
                    continue

                tentative_g = g_score[current] + 1
                if neighbor not in g_score or tentative_g < g_score[neighbor]:
                    g_score[neighbor] = tentative_g
                    counter += 1
                    heapq.heappush(open_set, (tentative_g + h(neighbor), counter, neighbor))
                    came_from[neighbor] = current

        self.visited = visit_order
        self.status = f"A*: No path found! {len(visit_order)} nodes explored"

    def draw(self):
        """Render the simulation."""
        self.screen.fill(DARK_GRAY)

        # Draw toolbar
        pygame.draw.rect(self.screen, BLACK, (0, 0, WINDOW_WIDTH, TOOLBAR_HEIGHT))
        status_text = self.font.render(self.status, True, WHITE)
        self.screen.blit(status_text, (10, 5))
        controls_text = self.font.render(
            "Click=Wall  S=Start  G=Goal  1=BFS  2=A*  R=Reset  C=Clear",
            True, GRAY
        )
        self.screen.blit(controls_text, (10, 28))

        # Draw grid
        path_set = set(self.path)
        visited_set = set(self.visited)

        for r in range(GRID_ROWS):
            for c in range(GRID_COLS):
                x = c * CELL_SIZE
                y = r * CELL_SIZE + TOOLBAR_HEIGHT
                rect = pygame.Rect(x, y, CELL_SIZE, CELL_SIZE)

                # Determine cell color
                pos = (r, c)
                if pos == self.start:
                    color = GREEN
                elif pos == self.goal:
                    color = RED
                elif pos in path_set:
                    color = YELLOW
                elif pos in visited_set:
                    color = LIGHT_BLUE
                elif self.grid[r][c] == WALL:
                    color = BLACK
                else:
                    color = WHITE

                pygame.draw.rect(self.screen, color, rect)
                pygame.draw.rect(self.screen, GRAY, rect, 1)

        # Draw start/goal labels
        s_text = self.big_font.render("S", True, BLACK)
        sx = self.start[1] * CELL_SIZE + CELL_SIZE // 2 - s_text.get_width() // 2
        sy = self.start[0] * CELL_SIZE + TOOLBAR_HEIGHT + CELL_SIZE // 2 - s_text.get_height() // 2
        self.screen.blit(s_text, (sx, sy))

        g_text = self.big_font.render("G", True, WHITE)
        gx = self.goal[1] * CELL_SIZE + CELL_SIZE // 2 - g_text.get_width() // 2
        gy = self.goal[0] * CELL_SIZE + TOOLBAR_HEIGHT + CELL_SIZE // 2 - g_text.get_height() // 2
        self.screen.blit(g_text, (gx, gy))

        pygame.display.flip()


if __name__ == "__main__":
    sim = PathfindingSimulation()
    sim.run()
