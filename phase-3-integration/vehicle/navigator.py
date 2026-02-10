"""
Vehicle Navigator (MicroPython)

High-level navigation logic for the RC car. Reads ultrasonic sensors
and uses a reactive Bug-style algorithm to navigate around obstacles.

This is the main script that runs on the microcontroller.

NOTE: This file uses MicroPython modules.
      It will NOT run on standard desktop Python.
"""

try:
    from machine import Pin, time_pulse_us
    import utime as time
    MICROPYTHON = True
except ImportError:
    MICROPYTHON = False
    import time
    print("[navigator] Not running on MicroPython - using stub mode")

# Import motor controller (when running on device, both files are uploaded)
try:
    from motor_control import MotorController
except ImportError:
    MotorController = None


class UltrasonicSensor:
    """HC-SR04 ultrasonic distance sensor."""

    def __init__(self, trigger_pin, echo_pin, name="sensor"):
        self.name = name
        if MICROPYTHON:
            self.trigger = Pin(trigger_pin, Pin.OUT)
            self.echo = Pin(echo_pin, Pin.IN)
            self.trigger.value(0)
        else:
            print(f"[STUB] Sensor '{name}' on pins {trigger_pin}/{echo_pin}")

    def read_distance_cm(self):
        """
        Read distance in centimeters.
        Returns -1 if no echo received (out of range or error).
        """
        if not MICROPYTHON:
            return 100.0  # Stub: return "far away"

        self.trigger.value(0)
        time.sleep_us(2)
        self.trigger.value(1)
        time.sleep_us(10)
        self.trigger.value(0)

        try:
            pulse_duration = time_pulse_us(self.echo, 1, 30000)  # 30ms timeout
            if pulse_duration < 0:
                return -1
            distance = (pulse_duration / 2) / 29.1
            return round(distance, 1)
        except OSError:
            return -1


class Navigator:
    """
    Reactive navigator using sensor data to avoid obstacles.

    Strategy (Bug-style reactive):
    1. If path ahead is clear -> go forward
    2. If obstacle ahead -> check left and right
    3. Turn toward the more open side
    4. If blocked on all sides -> back up and turn
    """

    # Distance thresholds in centimeters
    OBSTACLE_CLOSE = 20    # Too close, must react
    OBSTACLE_MEDIUM = 40   # Getting close, slow down
    CLEAR_AHEAD = 50       # Safe to go forward

    # Timing (seconds)
    TURN_DURATION = 0.3
    BACKUP_DURATION = 0.5
    FORWARD_STEP = 0.2
    LOOP_DELAY = 0.1

    def __init__(self):
        """Initialize sensors and motors."""
        # Sensors
        self.front_sensor = UltrasonicSensor(8, 9, "front")
        self.left_sensor = UltrasonicSensor(10, 11, "left")
        self.right_sensor = UltrasonicSensor(12, 13, "right")

        # Motors
        if MotorController:
            self.motors = MotorController(default_speed=50)
        else:
            self.motors = None
            print("[navigator] No motor controller available")

        self.running = False

    def read_sensors(self):
        """Read all three sensors and return distances."""
        front = self.front_sensor.read_distance_cm()
        left = self.left_sensor.read_distance_cm()
        right = self.right_sensor.read_distance_cm()
        return front, left, right

    def decide_action(self, front, left, right):
        """
        Decide what to do based on sensor readings.

        Returns: string action name
        """
        if front > self.CLEAR_AHEAD:
            return "forward"

        if front < self.OBSTACLE_CLOSE:
            if left < self.OBSTACLE_CLOSE and right < self.OBSTACLE_CLOSE:
                return "backup_and_turn"
            elif left > right:
                return "turn_left"
            else:
                return "turn_right"

        # Medium distance: prefer the more open side
        if front < self.OBSTACLE_MEDIUM:
            if left > right:
                return "turn_left"
            else:
                return "turn_right"

        return "forward_slow"

    def execute_action(self, action):
        """Execute a movement action."""
        if self.motors is None:
            print(f"[NAV] Action: {action}")
            return

        if action == "forward":
            self.motors.forward(speed=60, duration=self.FORWARD_STEP)
        elif action == "forward_slow":
            self.motors.forward(speed=35, duration=self.FORWARD_STEP)
        elif action == "turn_left":
            self.motors.turn_left(duration=self.TURN_DURATION)
            self.motors.stop_steering()
        elif action == "turn_right":
            self.motors.turn_right(duration=self.TURN_DURATION)
            self.motors.stop_steering()
        elif action == "backup_and_turn":
            self.motors.backward(speed=40, duration=self.BACKUP_DURATION)
            self.motors.turn_right(duration=self.TURN_DURATION * 2)
            self.motors.stop()

    def run(self, max_iterations=None):
        """
        Main navigation loop.

        Args:
            max_iterations: Stop after N iterations (None = run forever)
        """
        self.running = True
        iteration = 0
        print("[NAV] Starting autonomous navigation...")
        print("[NAV] Press Ctrl+C to stop")

        try:
            while self.running:
                if max_iterations and iteration >= max_iterations:
                    break

                front, left, right = self.read_sensors()
                action = self.decide_action(front, left, right)

                print(
                    f"[{iteration:04d}] F={front:5.1f}cm  "
                    f"L={left:5.1f}cm  R={right:5.1f}cm  -> {action}"
                )

                self.execute_action(action)
                time.sleep(self.LOOP_DELAY)
                iteration += 1

        except KeyboardInterrupt:
            print("\n[NAV] Interrupted by user")
        finally:
            if self.motors:
                self.motors.stop()
            self.running = False
            print("[NAV] Navigation stopped.")


# --- Main entry point (runs on microcontroller) ---
if __name__ == "__main__":
    print("=" * 40)
    print("  Oakton CS Club - Car Navigator")
    print("=" * 40)
    print()

    nav = Navigator()

    if not MICROPYTHON:
        print("Running in stub mode (desktop). Doing 10 iterations.")
        nav.run(max_iterations=10)
    else:
        nav.run()
