# Test Course Layouts

Set up these courses using cardboard boxes, books, or other household items.
Each course tests a different aspect of the car's navigation.

## Course 1: Straight Corridor

```
  ┌──────────────────────────┐
  │                          │
  │  S ──────────────── > G  │
  │                          │
  └──────────────────────────┘
```

**Tests:** Forward driving, stopping at goal
**Setup:** Two parallel walls, ~40cm apart, ~2m long
**Pass criteria:** Car drives from S to G without hitting walls

## Course 2: Single Obstacle

```
  S ─────── ■ ─────── G

  (open space on both sides of the obstacle)
```

**Tests:** Basic obstacle detection and avoidance
**Setup:** Place one box (~20cm) in the direct path, 1m from start
**Pass criteria:** Car detects obstacle, goes around it, continues toward goal area

## Course 3: L-Shaped Turn

```
  ┌──────────┐
  │          │
  │  S ───>  │
  │          │
  │    ┌─────┘
  │    │
  │  G │
  │    │
  └────┘
```

**Tests:** Wall following, turning corners
**Setup:** L-shaped corridor using boxes, ~40cm wide
**Pass criteria:** Car navigates the corner without getting stuck

## Course 4: U-Turn (Dead End)

```
  ┌─────┐
  │     │
  │  S  │
  │  │  │
  │  │  │
  └──┘
  (open behind)
```

**Tests:** Dead-end detection, reversing, recovery
**Setup:** Three-sided enclosure, open on one side
**Pass criteria:** Car enters, detects dead end, backs out

## Course 5: Slalom

```
  S ──── ■ ──── ■ ──── ■ ──── G
             ■ ──── ■
```

**Tests:** Multiple obstacle avoidance in sequence
**Setup:** Staggered boxes, ~50cm spacing
**Pass criteria:** Car weaves through all obstacles

## Course 6: Open Field with Scattered Obstacles

```
  S              ■
       ■
            ■         G
     ■           ■
          ■
```

**Tests:** General navigation in unstructured environment
**Setup:** Random placement of 5-6 boxes in a 2m x 2m area
**Pass criteria:** Car navigates from start area to goal area without collisions

## Materials for Course Building

- Cardboard boxes (various sizes)
- Books stood upright
- Shoe boxes
- Tape to mark start (S) and goal (G) positions on the floor
- Measuring tape for consistent spacing
