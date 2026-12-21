
import csv


# STEP 1: Validation function
def validate_record(row):

    errors = []

    required_fields = [
        "sample_id",
        "timestamp",
        "sensor",
        "value",
        "threshold",
        "status"
    ]

    # Check missing fields
    for field in required_fields:
        if str(row.get(field, "")).strip() == "":
            errors.append(field + " is missing")

    # Check numeric value
    try:
        float(row.get("value", ""))
    except (ValueError, TypeError):
        errors.append("value is not numeric")

    # Check numeric threshold
    try:
        float(row.get("threshold", ""))
    except (ValueError, TypeError):
        errors.append("threshold is not numeric")

    if errors:
        return "INVALID", "; ".join(errors)

    return "VALID", "No errors"


# STEP 2: Read original data
with open("practicedata.csv", "r") as file:
    reader = csv.DictReader(file, delimiter="\t")
    original_records = list(reader)


# STEP 3: Validate all original records
valid_count = 0
invalid_count = 0
output_results = []

for row in original_records:

    result, reason = validate_record(row)

    if result == "VALID":
        valid_count += 1
    else:
        invalid_count += 1

    output_results.append({
        "sample_id": row["sample_id"],
        "result": result,
        "reason": reason
    })


# STEP 4: Prepare three test cases
normal_record = original_records[0].copy()

missing_record = original_records[0].copy()
missing_record["sample_id"] = ""

invalid_record = original_records[0].copy()
invalid_record["value"] = "abc"


test_cases = [
    {
        "test_id": "T01",
        "test_case": "Normal input",
        "expected": "VALID",
        "record": normal_record
    },
    {
        "test_id": "T02",
        "test_case": "Missing or empty input",
        "expected": "INVALID",
        "record": missing_record
    },
    {
        "test_id": "T03",
        "test_case": "Constraint violation - nonnumeric value",
        "expected": "INVALID",
        "record": invalid_record
    }
]


# STEP 5: Execute test cases
test_results = []

print("SWYNEX VALIDATION TESTING")
print("--------------------------------")

for test in test_cases:

    observed, reason = validate_record(test["record"])

    if observed == test["expected"]:
        pass_fail = "PASS"
    else:
        pass_fail = "FAIL"

    evidence = "Observed: " + observed + ". Reason: " + reason

    test_results.append({
        "test_id": test["test_id"],
        "test_case": test["test_case"],
        "expected": test["expected"],
        "observed": observed,
        "pass_fail": pass_fail,
        "evidence": evidence
    })

    print(test["test_id"], pass_fail, evidence)


# STEP 6: Save original data validation output
with open("validation-output.csv", "w", newline="") as file:

    fields = ["sample_id", "result", "reason"]
    writer = csv.DictWriter(file, fieldnames=fields)

    writer.writeheader()
    writer.writerows(output_results)


# STEP 7: Save test evidence
with open("validation-results.csv", "w", newline="") as file:

    fields = [
        "test_id",
        "test_case",
        "expected",
        "observed",
        "pass_fail",
        "evidence"
    ]

    writer = csv.DictWriter(file, fieldnames=fields)

    writer.writeheader()
    writer.writerows(test_results)


# STEP 8: Display summary
print("--------------------------------")
print("Original data valid records:", valid_count)
print("Original data invalid records:", invalid_count)
print("Test evidence saved successfully!")
