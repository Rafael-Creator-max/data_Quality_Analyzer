import sqlite3
from pathlib import Path

from services.import_services import import_dataset
from services.quality_service import analyze_dataset

project_root = Path(__file__).resolve().parents[1]

schema_path = project_root / "data_access" / "schema.sql"

csv_path = project_root / "data" / "raw" / "monthly_hourly_load_values_2025.csv"

connection = sqlite3.connect(":memory:")

try:
    connection.executescript(schema_path.read_text())

    dataset_id = import_dataset(connection, csv_path)

    quality = analyze_dataset(connection, dataset_id)

    for name, value in quality.items():
        print(name, ":", value)

    assert quality["total_rows"] == 316883
    print("All checks passed.")

finally:
    connection.close()