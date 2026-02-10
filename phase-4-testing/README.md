# Phase 4: Test Equipment and Pathfinding

## Objective

Systematically test the car's hardware and pathfinding behavior. Document results and identify what needs tuning.

## Testing Stages

### Stage 1: Component Tests (Individual)
- [ ] Motors respond to forward/backward/left/right commands
- [ ] Each ultrasonic sensor returns reasonable distance readings
- [ ] Motor speed control (PWM) works at different levels
- [ ] Power supply is stable during motor operation

### Stage 2: Basic Movement Tests
- [ ] Car drives forward in a straight line for 2 meters
- [ ] Car can turn left 90 degrees and stop
- [ ] Car can turn right 90 degrees and stop
- [ ] Car can reverse in a straight line

### Stage 3: Sensor Integration Tests
- [ ] Front sensor detects a wall and car stops before hitting it
- [ ] Left sensor detects an obstacle on the left
- [ ] Right sensor detects an obstacle on the right
- [ ] Sensor readings are consistent (take 10 readings, check variance)

### Stage 4: Obstacle Avoidance Tests
- [ ] Single obstacle in front: car navigates around it
- [ ] Wall on one side: car follows the wall
- [ ] Dead end (U-shaped obstacle): car backs up and finds alternate route
- [ ] Open space: car drives forward without unnecessary turns

### Stage 5: Course Tests
Use the course layouts in `test-courses/course_layouts.md` to run structured tests.

## Test Log Format

Record each test run in `logs/` using this format:

```
Date: YYYY-MM-DD
Test: [test name]
Course: [course name or "open"]
Settings: speed=XX%, thresholds: close=XXcm, medium=XXcm, clear=XXcm
Result: PASS / FAIL / PARTIAL
Notes: [what happened, what to fix]
Duration: [how long the run took]
```

## Tuning Parameters

These values in `navigator.py` will need tuning through testing:

| Parameter | Default | Description | Tuning Notes |
|-----------|---------|-------------|--------------|
| `OBSTACLE_CLOSE` | 20cm | Emergency stop/turn distance | Decrease if too cautious |
| `OBSTACLE_MEDIUM` | 40cm | Start slowing down | Adjust based on car speed |
| `CLEAR_AHEAD` | 50cm | Safe to go full speed | Adjust based on stopping distance |
| `TURN_DURATION` | 0.3s | How long to turn | Adjust for 90-degree turns |
| `BACKUP_DURATION` | 0.5s | How long to reverse | Adjust based on needed clearance |
| `default_speed` | 50% | Base motor speed | Start low, increase gradually |

## Action Items

- [ ] Run Stage 1 component tests
- [ ] Run Stage 2 basic movement tests and calibrate turn duration
- [ ] Run Stage 3 sensor tests and calibrate thresholds
- [ ] Run Stage 4 obstacle avoidance tests
- [ ] Run Stage 5 course tests
- [ ] Document all results in logs/
