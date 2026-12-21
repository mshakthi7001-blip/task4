
import csv
import math

INPUT_FILE = "practicedata.csv"
OUTPUT_FILE = "firmware-output.csv"

REQUIRED_FIELDS = [
    "sample_id",
    "timestamp",
    "sensor",
    "value",
    "threshold",
    "status"
]

VALID_SENSORS = ["voltage", "current", "temperature"]


def simulate_firmware(row):

    # Check for missing fields
    missing = [
        field for field in REQUIRED_FIELDS
        if not row.get(field, "").strip()
    ]

    if missing:
        return "READ_FAILED", "INVALID", (
            "Missing fields: " + ", ".join(missing)
        )

    # Check supported sensor type
    if row["sensor"].strip().lower() not in VALID_SENSORS:
        return "READ_FAILED", "INVALID", "Unsupported sensor type"

    # Check numeric readings
    try:
        value = float(row["value"])
        threshold = float(row["threshold"])
    except (ValueError, TypeError):
        return "READ_FAILED", "INVALID", "Non-numeric input"

    # Check finite values
    if not math.isfinite(value) or not math.isfinite(threshold):
        return "READ_FAILED", "INVALID", "Non-finite numeric input"

    # Documented simulation constraint
    if value < 0 or threshold < 0:
        return "READ_FAILED", "INVALID", "Negative reading or threshold"

    # Simulate firmware reading and threshold logic
    if value > threshold:
        return "READ_OK", "ALERT", "Threshold exceeded"

    return "READ_OK", "NORMAL", "Reading within threshold"


def main():

    results = []

    with open(INPUT_FILE, "r", newline="") as file:

        sample = file.read(2048)
        file.seek(0)

        try:
            dialect = csv.Sniffer().sniff(
                sample, delimiters=",\t;"
            )
        except csv.Error:
            dialect = csv.excel

        reader = csv.DictReader(file, dialect=dialect)

        if not reader.fieldnames:
            raise ValueError("Input CSV is empty or has no header")

        missing_columns = [
            field for field in REQUIRED_FIELDS
            if field not in reader.fieldnames
        ]

        if missing_columns:
            raise ValueError(
                "Missing columns: " + ", ".join(missing_columns)
            )

        for row in reader:

            read_result, state, message = simulate_firmware(row)

            row["simulated_read"] = read_result
            row["firmware_state"] = state
            row["firmware_message"] = message

            results.append(row)

            print(
                row["sample_id"],
                "->",
                state,
                "|",
                message
            )

    if not results:
        raise ValueError("No sensor records found in input")

    with open(OUTPUT_FILE, "w", newline="") as file:

        writer = csv.DictWriter(
            file,
            fieldnames=list(results[0].keys())
        )

        writer.writeheader()
        writer.writerows(results)

    print("\nFirmware simulation completed!")
    print("Records processed:", len(results))
    print("Output saved:", OUTPUT_FILE)


if __name__ == "__main__":
    main()
