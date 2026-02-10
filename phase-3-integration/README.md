# Phase 3: Integrate Code into Equipment

## Objective

Connect the pathfinding algorithms to the actual RC car hardware. The car should be able to:
1. Read sensor data (distances to obstacles)
2. Make pathfinding decisions based on sensor input
3. Control motors to execute movement commands

## Architecture

```
┌─────────────┐     ┌──────────────────┐     ┌──────────────┐
│   Sensors    │────>│  Microcontroller │────>│    Motors     │
│ (HC-SR04 x3) │     │  (Pico/ESP32)    │     │ (via L298N)  │
└─────────────┘     └──────────────────┘     └──────────────┘
                           │
                    Bug Algorithm /
                    Decision Logic
```

## Files

### `controller/motor_control.py`
Low-level motor control. Handles:
- Forward, backward, left, right, stop
- Speed control via PWM
- Written for MicroPython (runs on the microcontroller)

### `vehicle/navigator.py`
High-level navigation logic. Handles:
- Reading sensor data
- Making movement decisions using the Bug Algorithm
- Main control loop

## Integration Steps

1. **Flash MicroPython** onto the microcontroller
2. **Wire the motor driver** (L298N) to the microcontroller and motors
3. **Wire the sensors** (HC-SR04) to the microcontroller
4. **Upload `motor_control.py`** and test basic movement
5. **Upload `navigator.py`** and test autonomous navigation

## Wiring Reference (Raspberry Pi Pico + L298N + HC-SR04)

### Motor Driver (L298N)
| L298N Pin | Pico Pin | Description |
|-----------|----------|-------------|
| IN1 | GP2 | Motor A direction 1 |
| IN2 | GP3 | Motor A direction 2 |
| IN3 | GP4 | Motor B direction 1 |
| IN4 | GP5 | Motor B direction 2 |
| ENA | GP6 | Motor A speed (PWM) |
| ENB | GP7 | Motor B speed (PWM) |

### Ultrasonic Sensors (HC-SR04)
| Sensor | Trigger Pin | Echo Pin | Position |
|--------|------------|----------|----------|
| Front | GP8 | GP9 | Front center |
| Left | GP10 | GP11 | Left side |
| Right | GP12 | GP13 | Right side |

## Action Items

- [ ] Flash MicroPython onto microcontroller
- [ ] Wire motor driver and test motor_control.py
- [ ] Wire sensors and test readings
- [ ] Upload navigator.py and test basic obstacle avoidance
- [ ] Tune sensor thresholds and motor speeds
