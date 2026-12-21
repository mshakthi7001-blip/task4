
## Task 3: Test Sensor Logic

### Objective
To test the simulated sensor firmware for missing samples,
out-of-range readings and invalid inputs.

### Test Cases
- T01: Normal sensor reading
- T02: Missing sensor value
- T03: Out-of-range sensor reading
- T04: Negative sensor reading
- T05: Non-numeric sensor reading

### Validation
The test program imports the simulate_firmware()
function from firmware_simulator.py.

It compares expected results with observed results.

### Output
Test results are saved in test-results.csv.

### Limitations
- Uses fictional practice data and synthetic test cases.
- Does not connect to physical sensors.
- Uses a simplified threshold-based simulation.
