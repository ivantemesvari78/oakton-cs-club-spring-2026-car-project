# Phase 2: Programming Languages and Pathfinding

## Objective

Learn the pathfinding algorithms we'll use on the car, and practice them in simulation before touching hardware.

## Programming Languages Used

| Language | Where Used | Why |
|----------|-----------|-----|
| **Python 3** | Simulations, high-level logic, Raspberry Pi | Easy to learn, great libraries, club-friendly |
| **MicroPython** | Microcontroller (Pico/ESP32) | Python subset that runs on embedded hardware |
| **C/C++** | Arduino (if chosen) | Required for Arduino platform |

## Pathfinding Algorithms

We implement three algorithms, from simplest to most advanced:

### 1. BFS (Breadth-First Search)
- Explores all neighbors at current depth before moving deeper
- Guarantees shortest path on unweighted grids
- Good starting point for understanding graph search
- File: `algorithms/bfs.py`

### 2. A* (A-Star)
- Uses a heuristic (estimated distance to goal) to search smarter
- Finds the optimal path while exploring fewer nodes than BFS
- Industry standard for grid-based pathfinding
- File: `algorithms/a_star.py`

### 3. Bug Algorithm (for real-world use)
- Simple reactive algorithm: go toward goal, follow walls when blocked
- Does not need a full map -- works with local sensor data only
- Best fit for a real car with limited sensors
- File: `algorithms/bug_algorithm.py`

## Simulations

The `simulations/` folder contains a Pygame-based visual grid simulator:

```bash
python simulations/grid_simulation.py
```

**Controls:**
- Left-click to place/remove walls
- Press `S` to set start point
- Press `G` to set goal point
- Press `1` to run BFS
- Press `2` to run A*
- Press `R` to reset the path
- Press `C` to clear the grid

## Learning Resources

- [Red Blob Games - A* Introduction](https://www.redblobgames.com/pathfinding/a-star/introduction.html) -- excellent visual guide
- [Wikipedia - A* Search Algorithm](https://en.wikipedia.org/wiki/A*_search_algorithm)
- [Wikipedia - Bug Algorithm](https://en.wikipedia.org/wiki/Bug_algorithm)
- [Pygame Getting Started](https://www.pygame.org/wiki/GettingStarted)

## Action Items

- [ ] All members: install Python 3.10+ and Pygame
- [ ] Work through BFS algorithm together
- [ ] Work through A* algorithm together
- [ ] Discuss Bug Algorithm and why it suits real hardware
- [ ] Each member: modify the simulation (add features, new algorithms, etc.)
