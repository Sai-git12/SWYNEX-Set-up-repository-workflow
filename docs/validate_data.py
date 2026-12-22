import csv

required_fields = [
    "run_id", "stage", "status",
    "duration_seconds", "version"
]

def validate_record(row):
    errors = []

    for field in required_fields:
        if not row.get(field, "").strip():
            errors.append(f"Missing {field}")

    try:
        if int(row.get("duration_seconds", "0")) <= 0:
            errors.append("Invalid duration")
    except ValueError:
        errors.append("Duration must be numeric")

    return errors


# T01: Normal input
with open("practice-data.csv", newline="") as file:
    records = list(csv.DictReader(file))

assert len(records) == 24
assert all(not validate_record(row) for row in records)

print("T01 PASS: All 24 records validated")


# T02: Empty status
test_record = {
    "run_id": "TEST-001",
    "stage": "processing",
    "status": "",
    "duration_seconds": "10",
    "version": "1"
}

assert validate_record(test_record)
print("T02 PASS: Empty status rejected")


# T03: Negative duration
test_record["status"] = "pending"
test_record["duration_seconds"] = "-10"

assert validate_record(test_record)
print("T03 PASS: Negative duration rejected")
