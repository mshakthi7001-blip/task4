
import csv
from firmware_simulator import simulate_firmware

# Create test input records
test_cases = [
    {
        "test_id": "T01",
        "test_case": "Normal sensor reading",
        "sample_id": "TEST-001",
        "timestamp": "2026-12-21 10:00:00",
        "sensor": "voltage",
        "value": "25",
        "threshold": "30",
        "status": "active",
        "expected": "NORMAL"
    },
    {
        "test_id": "T02",
        "test_case": "Missing sensor value",
        "sample_id": "TEST-002",
        "timestamp": "2026-12-21 10:01:00",
        "sensor": "voltage",
        "value": "",
        "threshold": "30",
        "status": "active",
        "expected": "INVALID"
    },
    {
        "test_id": "T03",
        "test_case": "Out-of-range reading",
        "sample_id": "TEST-003",
        "timestamp": "2026-12-21 10:02:00",
        "sensor": "temperature",
        "value": "50",
        "threshold": "30",
        "status": "active",
        "expected": "ALERT"
    },
    {
        "test_id": "T04",
        "test_case": "Negative sensor reading",
        "sample_id": "TEST-004",
        "timestamp": "2026-12-21 10:03:00",
        "sensor": "current",
        "value": "-5",
        "threshold": "30",
        "status": "active",
        "expected": "INVALID"
    },
    {
        "test_id": "T05",
        "test_case": "Non-numeric sensor reading",
        "sample_id": "TEST-005",
        "timestamp": "2026-12-21 10:04:00",
        "sensor": "voltage",
        "value": "abc",
        "threshold": "30",
        "status": "active",
        "expected": "INVALID"
    }
]

results = []

for test in test_cases:

    read_result, observed, message = simulate_firmware(test)

    test_result = "PASS" if observed == test["expected"] else "FAIL"

    results.append({
        "test_id": test["test_id"],
        "test_case": test["test_case"],
        "input_value": test["value"],
        "threshold": test["threshold"],
        "expected_result": test["expected"],
        "observed_result": observed,
        "read_result": read_result,
        "message": message,
        "test_result": test_result
    })

    print(
        test["test_id"],
        "| Expected:", test["expected"],
        "| Observed:", observed,
        "|", test_result
    )

# Save test results
with open("test-results.csv", "w", newline="") as file:

    writer = csv.DictWriter(
        file,
        fieldnames=results[0].keys()
    )

    writer.writeheader()
    writer.writerows(results)

print("\nSensor logic testing completed!")

print("Total tests:", len(results))
print("Passed:", sum(r["test_result"] == "PASS" for r in results))
print("Failed:", sum(r["test_result"] == "FAIL" for r in results))
print("Results saved to test-results.csv")
