# Oakton CS Club - Spring 2026 - Remote Control Car Pathfinding Project

## Project Overview

Program a kids' remote control vehicle using Python (and supporting languages as needed) to autonomously navigate around obstacles using pathfinding algorithms.

The car will be equipped with sensors and a microcontroller, programmed to detect obstacles and compute optimal paths in real time.

## Project Phases

| Phase | Description | Status |
|-------|-------------|--------|
| **Phase 1** | Identify equipment, controller, and chipset | Not Started |
| **Phase 2** | Identify programming languages; learn pathfinding with simulations | Not Started |
| **Phase 3** | Integrate code into equipment | Not Started |
| **Phase 4** | Test equipment and pathfinding | Not Started |
| **Phase 5** | Cycle Phase 3 and 4 until completion | Not Started |
| **Phase 6** | Presentation and demonstration | Not Started |

## Repository Structure

```
oakton-cs-club-spring-2026-car-project/
├── README.md
├── requirements.txt
├── setup.py
├── docs/                        # Project documentation
│   └── research-notes.md
├── phase-1-equipment/           # Equipment research and specs
│   ├── README.md
│   ├── equipment-checklist.md
│   └── wiring-diagrams/
├── phase-2-pathfinding/         # Pathfinding learning and simulations
│   ├── README.md
│   ├── simulations/             # Pygame-based visual simulations
│   │   └── grid_simulation.py
│   └── algorithms/              # Standalone algorithm implementations
│       ├── a_star.py
│       ├── bfs.py
│       └── bug_algorithm.py
├── phase-3-integration/         # Hardware integration code
│   ├── README.md
│   ├── controller/              # Microcontroller firmware/scripts
│   │   └── motor_control.py
│   └── vehicle/                 # Vehicle-level control logic
│       └── navigator.py
├── phase-4-testing/             # Testing and validation
│   ├── README.md
│   ├── test-courses/            # Course layouts for testing
│   │   └── course_layouts.md
│   └── logs/                    # Test run logs
├── phase-6-presentation/        # Final presentation materials
│   └── README.md
├── src/                         # Main source code
│   ├── pathfinding/
│   │   ├── __init__.py
│   │   └── pathfinder.py
│   ├── hardware/
│   │   ├── __init__.py
│   │   └── car_controller.py
│   └── utils/
│       ├── __init__.py
│       └── grid.py
└── assets/                      # Images, diagrams, media
```

## Quick Start

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Run the pathfinding simulation

```bash
python phase-2-pathfinding/simulations/grid_simulation.py
```

### 3. Run pathfinding algorithms standalone

```bash
python phase-2-pathfinding/algorithms/a_star.py
```

## Tech Stack

| Component | Technology |
|-----------|-----------|
| Primary Language | Python 3.10+ |
| Microcontroller | Raspberry Pi Pico / Arduino (TBD in Phase 1) |
| Firmware Language | MicroPython or C/C++ (depending on controller) |
| Simulation | Pygame |
| Sensors | Ultrasonic (HC-SR04) / IR sensors (TBD in Phase 1) |
| Communication | USB / Bluetooth / Wi-Fi (TBD in Phase 1) |

## Team

Oakton Computer Science Club - Spring 2026

## License

This project is for educational purposes as part of the Oakton CS Club.
