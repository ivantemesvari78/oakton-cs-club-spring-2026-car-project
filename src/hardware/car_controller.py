"""
Car Controller - Desktop-side interface for communicating with the car.

If the car's microcontroller is connected via USB serial, this module
sends movement commands from a desktop Python script.

This is useful for:
- Running A* on a more powerful computer and sending commands to the car
- Remote-controlling the car from a laptop
- Logging sensor data on the desktop for analysis
"""

import time

try:
    import serial
    SERIAL_AVAILABLE = True
except ImportError:
    SERIAL_AVAILABLE = False


class CarController:
    """Send commands to the car over USB serial."""

    # Command protocol (simple text-based)
    CMD_FORWARD = "FWD"
    CMD_BACKWARD = "BWD"
    CMD_LEFT = "LFT"
    CMD_RIGHT = "RGT"
    CMD_STOP = "STP"
    CMD_READ_SENSORS = "SNS"

    def __init__(self, port="COM3", baudrate=115200):
        """
        Args:
            port: Serial port (COM3 on Windows, /dev/ttyUSB0 on Linux)
            baudrate: Communication speed
        """
        self.port = port
        self.baudrate = baudrate
        self.connection = None

    def connect(self):
        """Open serial connection to the car."""
        if not SERIAL_AVAILABLE:
            print("[CarController] pyserial not installed. Run: pip install pyserial")
            return False

        try:
            self.connection = serial.Serial(self.port, self.baudrate, timeout=1)
            time.sleep(2)  # Wait for microcontroller to reset
            print(f"[CarController] Connected on {self.port}")
            return True
        except serial.SerialException as e:
            print(f"[CarController] Connection failed: {e}")
            return False

    def disconnect(self):
        """Close serial connection."""
        if self.connection and self.connection.is_open:
            self.send_command(self.CMD_STOP)
            self.connection.close()
            print("[CarController] Disconnected")

    def send_command(self, command):
        """Send a command string to the car."""
        if self.connection and self.connection.is_open:
            self.connection.write(f"{command}\n".encode())
            self.connection.flush()
        else:
            print(f"[CarController] Not connected. Command: {command}")

    def read_response(self):
        """Read a line of response from the car."""
        if self.connection and self.connection.is_open:
            line = self.connection.readline().decode().strip()
            return line
        return ""

    def forward(self):
        self.send_command(self.CMD_FORWARD)

    def backward(self):
        self.send_command(self.CMD_BACKWARD)

    def left(self):
        self.send_command(self.CMD_LEFT)

    def right(self):
        self.send_command(self.CMD_RIGHT)

    def stop(self):
        self.send_command(self.CMD_STOP)

    def read_sensors(self):
        """Request sensor readings from the car.

        Returns dict with front, left, right distances in cm,
        or None if not connected.
        """
        self.send_command(self.CMD_READ_SENSORS)
        response = self.read_response()

        if response:
            try:
                # Expected format: "F:25.3,L:40.1,R:35.7"
                parts = response.split(",")
                readings = {}
                for part in parts:
                    key, value = part.split(":")
                    readings[key.strip()] = float(value)
                return readings
            except (ValueError, IndexError):
                print(f"[CarController] Bad sensor response: {response}")

        return None


if __name__ == "__main__":
    print("Car Controller - Connection Test")
    print("=" * 35)
    print()

    car = CarController(port="COM3")

    if car.connect():
        print("Sending test commands...")
        car.forward()
        time.sleep(1)
        car.stop()

        sensors = car.read_sensors()
        if sensors:
            print(f"Sensor readings: {sensors}")

        car.disconnect()
    else:
        print("Could not connect. Check port and cable.")
