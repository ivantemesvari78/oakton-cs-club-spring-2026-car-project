"""
Motor Control Module (MicroPython)

Controls two DC motors via an L298N motor driver.
Designed to run on Raspberry Pi Pico or ESP32 with MicroPython.

Wiring (L298N -> Pico):
    IN1 -> GP2, IN2 -> GP3  (Motor A: drive)
    IN3 -> GP4, IN4 -> GP5  (Motor B: steering)
    ENA -> GP6, ENB -> GP7  (PWM speed control)

NOTE: This file uses MicroPython's `machine` module.
      It will NOT run on standard desktop Python.
      To test on desktop, use the simulator instead.
"""

try:
    from machine import Pin, PWM
    import utime as time
    MICROPYTHON = True
except ImportError:
    MICROPYTHON = False
    import time
    print("[motor_control] Not running on MicroPython - using stub mode")


class MotorController:
    """Controls two DC motors for drive and steering."""

    # Default pin assignments (Raspberry Pi Pico)
    DEFAULT_PINS = {
        "motor_a_in1": 2,
        "motor_a_in2": 3,
        "motor_b_in1": 4,
        "motor_b_in2": 5,
        "motor_a_pwm": 6,
        "motor_b_pwm": 7,
    }

    def __init__(self, pins=None, default_speed=60):
        """
        Initialize motor controller.

        Args:
            pins: Dict of pin assignments (uses defaults if None)
            default_speed: Default speed 0-100 (percentage)
        """
        self.pins = pins or self.DEFAULT_PINS
        self.default_speed = default_speed

        if MICROPYTHON:
            self._setup_pins()
        else:
            print(f"[STUB] Motor controller initialized (speed={default_speed}%)")

    def _setup_pins(self):
        """Initialize GPIO pins for motor control."""
        self.in1 = Pin(self.pins["motor_a_in1"], Pin.OUT)
        self.in2 = Pin(self.pins["motor_a_in2"], Pin.OUT)
        self.in3 = Pin(self.pins["motor_b_in1"], Pin.OUT)
        self.in4 = Pin(self.pins["motor_b_in2"], Pin.OUT)

        self.pwm_a = PWM(Pin(self.pins["motor_a_pwm"]))
        self.pwm_b = PWM(Pin(self.pins["motor_b_pwm"]))
        self.pwm_a.freq(1000)
        self.pwm_b.freq(1000)

        self.stop()

    def _set_speed(self, speed_percent):
        """Convert speed percentage (0-100) to PWM duty cycle (0-65535)."""
        duty = int(speed_percent / 100 * 65535)
        if MICROPYTHON:
            self.pwm_a.duty_u16(duty)
            self.pwm_b.duty_u16(duty)

    def forward(self, speed=None, duration=None):
        """Drive forward."""
        speed = speed or self.default_speed
        if MICROPYTHON:
            self.in1.value(1)
            self.in2.value(0)
            self._set_speed(speed)
        else:
            print(f"[STUB] Forward at {speed}%")

        if duration:
            time.sleep(duration)
            self.stop()

    def backward(self, speed=None, duration=None):
        """Drive backward."""
        speed = speed or self.default_speed
        if MICROPYTHON:
            self.in1.value(0)
            self.in2.value(1)
            self._set_speed(speed)
        else:
            print(f"[STUB] Backward at {speed}%")

        if duration:
            time.sleep(duration)
            self.stop()

    def turn_left(self, speed=None, duration=None):
        """Turn left (activate steering motor)."""
        speed = speed or self.default_speed
        if MICROPYTHON:
            self.in3.value(1)
            self.in4.value(0)
            self.pwm_b.duty_u16(int(speed / 100 * 65535))
        else:
            print(f"[STUB] Turn left at {speed}%")

        if duration:
            time.sleep(duration)
            self.stop_steering()

    def turn_right(self, speed=None, duration=None):
        """Turn right (activate steering motor)."""
        speed = speed or self.default_speed
        if MICROPYTHON:
            self.in3.value(0)
            self.in4.value(1)
            self.pwm_b.duty_u16(int(speed / 100 * 65535))
        else:
            print(f"[STUB] Turn right at {speed}%")

        if duration:
            time.sleep(duration)
            self.stop_steering()

    def stop(self):
        """Stop all motors."""
        if MICROPYTHON:
            self.in1.value(0)
            self.in2.value(0)
            self.in3.value(0)
            self.in4.value(0)
            self.pwm_a.duty_u16(0)
            self.pwm_b.duty_u16(0)
        else:
            print("[STUB] Stop all motors")

    def stop_steering(self):
        """Stop only the steering motor."""
        if MICROPYTHON:
            self.in3.value(0)
            self.in4.value(0)
            self.pwm_b.duty_u16(0)
        else:
            print("[STUB] Stop steering")


# --- Quick test on hardware ---
if __name__ == "__main__":
    print("Motor Control Test")
    print("=" * 30)

    motors = MotorController(default_speed=50)

    print("Testing: Forward 1s")
    motors.forward(duration=1)
    time.sleep(0.5)

    print("Testing: Backward 1s")
    motors.backward(duration=1)
    time.sleep(0.5)

    print("Testing: Turn left 0.5s")
    motors.turn_left(duration=0.5)
    time.sleep(0.5)

    print("Testing: Turn right 0.5s")
    motors.turn_right(duration=0.5)
    time.sleep(0.5)

    motors.stop()
    print("Test complete.")
