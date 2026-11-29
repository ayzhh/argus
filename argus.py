import csv
import json
import sys
from datetime import datetime, timezone


def load_csv(filename):
    with open(filename, mode="r", newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def index_rows(rows, key="id"):
    indexed = {}
    duplicates = []

    for row in rows:
        if key not in row:
            raise ValueError(f"Key column '{key}' not found in CSV headers: {list(row.keys())}")
        record_id = row[key]
        if record_id in indexed:
            duplicates.append(record_id)
        else:
            indexed[record_id] = row

    return indexed, duplicates


def compare_data(old_rows, new_rows, key="id"):
    old_index, old_dups = index_rows(old_rows, key)
    new_index, new_dups = index_rows(new_rows, key)

    old_ids = set(old_index.keys())
    new_ids = set(new_index.keys())

    added = [new_index[i] for i in sorted(new_ids - old_ids)]
    removed = [old_index[i] for i in sorted(old_ids - new_ids)]
    modified = []

    for record_id in sorted(old_ids & new_ids):
        old_row = old_index[record_id]
        new_row = new_index[record_id]
        changes = {}

        for col in old_row:
            if old_row[col] != new_row.get(col):
                changes[col] = {
                    "old": old_row[col],
                    "new": new_row.get(col),
                }

        if changes:
            modified.append({key: record_id, "changes": changes})

    return {
        "generated_utc": datetime.now(timezone.utc).isoformat(),
        "key_column": key,
        "summary": {
            "old_duplicates": len(old_dups),
            "new_duplicates": len(new_dups),
            "added_count": len(added),
            "removed_count": len(removed),
            "modified_count": len(modified),
        },
        "old_duplicates": old_dups,
        "new_duplicates": new_dups,
        "added": added,
        "removed": removed,
        "modified": modified,
    }


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python argus.py <old.csv> <new.csv> [key_column]")
        sys.exit(1)

    old_file = sys.argv[1]
    new_file = sys.argv[2]
    key_col = sys.argv[3] if len(sys.argv) > 3 else "id"

    old_rows = load_csv(old_file)
    new_rows = load_csv(new_file)
    report = compare_data(old_rows, new_rows, key=key_col)

    with open("anomaly_report.json", "w", encoding="utf-8") as out:
        json.dump(report, out, indent=4)

    print(f"=== ARGUS REPORT ({old_file} -> {new_file}) ===")
    print("Summary:", report["summary"])
    print("Saved full breakdown to anomaly_report.json")
