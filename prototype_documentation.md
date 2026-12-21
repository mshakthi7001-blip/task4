# SIMULATED SENSOR MONITOR – PROTOTYPE DOCUMENTATION

## 1. Project Overview

This project demonstrates a simulated sensor monitoring system designed to represent the monitoring of voltage, current, and temperature values.

The prototype uses fictional practice data and Python-based simulation instead of physical hardware deployment.

The purpose is to document the proposed virtual hardware connections, data flow, system operation, and limitations.

## 2. Hardware Components

The proposed prototype consists of the following components:

| Component | Purpose |
|---|---|
| Arduino Uno | Represents the main microcontroller |
| Voltage Sensor | Represents voltage measurement |
| Current Sensor | Represents current measurement |
| Temperature Sensor | Represents temperature measurement |
| USB Connection | Represents communication with a computer |
| Computer | Processes and displays sensor readings |

**Note:** These components are proposed for a conceptual prototype. No physical hardware was connected or deployed.

## 3. Virtual Wiring Description

The following connections describe the proposed virtual wiring:

| Component | Proposed Connection | Purpose |
|---|---|---|
| Voltage Sensor | Arduino Analog Pin A0 | Voltage signal input |
| Current Sensor | Arduino Analog Pin A1 | Current signal input |
| Temperature Sensor | Arduino Analog Pin A2 | Temperature signal input |
| Sensor VCC | Arduino 5V | Power supply |
| Sensor GND | Arduino GND | Common ground |
| Arduino USB | Computer USB Port | Data communication |

These connections are conceptual and have not been physically tested.

## 4. System Architecture

The prototype follows this workflow:

1. Sensors represent voltage, current, and temperature measurements.
2. The microcontroller represents the unit collecting sensor readings.
3. Sensor readings are represented as input data.
4. Python processes the supplied practice-data.csv file.
5. The program checks missing values, sensor types, and threshold conditions.
6. Validated results are saved in firmware-output.csv.

## 5. Data Flow

Original Input: practice-data.csv

↓

Python-based Firmware Simulation

↓

Input Validation and Threshold Checking

↓

Processed Output: firmware-output.csv

## 6. Assumptions

- All input data is fictional and supplied for practice purposes.
- The prototype is a software simulation.
- Arduino Uno is used only as a conceptual microcontroller reference.
- Sensor values are assumed to be available in the input CSV file.
- Threshold values are supplied through the input data.
- Invalid or missing data is handled according to the validation rules.

## 7. Limitations

- No physical sensors or microcontroller were connected.
- No real-time sensor readings were collected.
- No physical wiring or electrical testing was performed.
- Sensor calibration and accuracy were not evaluated.
- Actual hardware communication was not implemented.
- The prototype does not demonstrate real-world electrical safety or reliability.

## 8. Conclusion

The proposed virtual prototype documents how a sensor monitoring system could be structured using a microcontroller, sensors, and a computer.

The Python simulation demonstrates the processing and validation of fictional sensor data without requiring physical hardware.

This prototype provides a foundation for future physical implementation and testing.