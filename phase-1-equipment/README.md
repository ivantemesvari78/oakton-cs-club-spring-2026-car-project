# Phase 1: Identify Equipment, Controller, and Chipset

## Objective

Research and select the hardware components needed to convert a kids' remote control car into a programmable autonomous vehicle.

## Key Decisions

### 1. Base Vehicle

Select a kids' RC car to modify. Look for:
- Large enough chassis to mount a microcontroller and sensors
- Simple motor setup (typically 2 DC motors: one for drive, one for steering)
- Easy to open and access internal wiring
- Runs on standard batteries (AA or rechargeable pack)

**Recommended starting points:**
- Any basic 1:16 or 1:18 scale RC car from a toy store
- Avoid cars with complex multi-channel remotes (keep it simple)

### 2. Microcontroller (Brain)

| Option | Language | Pros | Cons |
|--------|----------|------|------|
| **Raspberry Pi Pico W** | MicroPython | Wi-Fi built in, Python-friendly, cheap (~$6) | Limited processing power |
| **Raspberry Pi Zero 2 W** | Python | Full Linux OS, powerful, Wi-Fi/BT | More expensive (~$15), needs SD card |
| **Arduino Uno R4 WiFi** | C/C++ | Huge community, robust I/O | Requires C/C++, no native Python |
| **ESP32** | MicroPython/C | Wi-Fi + BT, very cheap (~$5), fast | Smaller community than RPi |

### 3. Motor Driver

The microcontroller cannot drive motors directly. A motor driver board is required.

| Option | Motors Supported | Notes |
|--------|-----------------|-------|
| **L298N** | 2 DC motors | Common, cheap, easy to wire |
| **L293D** | 2 DC motors | Smaller, available as shield for Arduino |
| **DRV8833** | 2 DC motors | Compact, efficient |

### 4. Sensors (for obstacle detection)

| Sensor | Type | Range | Notes |
|--------|------|-------|-------|
| **HC-SR04** | Ultrasonic | 2cm - 400cm | Most common, cheap, needs 2 pins |
| **VL53L0X** | Laser ToF | up to 200cm | More accurate, I2C interface |
| **IR Obstacle Sensor** | Infrared | 2cm - 30cm | Very simple, digital output |
| **Sharp GP2Y0A21** | Analog IR | 10cm - 80cm | Analog output, good range |

**Recommendation:** Start with 3x HC-SR04 (front, left, right) for basic obstacle detection.

### 5. Power

- Vehicle motors: Keep original battery pack from RC car
- Microcontroller: USB power bank or separate battery pack
- Keep motor power and logic power separate to avoid noise

## Equipment Checklist

See [equipment-checklist.md](equipment-checklist.md) for the full shopping list.

## Wiring

Wiring diagrams will be added to the `wiring-diagrams/` folder as hardware decisions are finalized.

## Action Items

- [ ] Acquire a base RC car and open it up to inspect internals
- [ ] Decide on microcontroller
- [ ] Order microcontroller, motor driver, and sensors
- [ ] Document the car's existing wiring (photos + notes)
- [ ] Create wiring diagram for new components
