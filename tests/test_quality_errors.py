import sqlite3
from pathlib import Path

from models.measurement import Measurement
from models.dataset import Dataset

from data_access.database_operations import(
    insert_dataset,
    insert_measurement
)


from services.quality_service import analyze_dataset

project_root = Path(__file__).resolve().parents[1]
schema_path = project_root / "data_access" / "schema.sql"

connection = sqlite3.connect(":memory:")

try:
    connection.execute("PRAGMA foreign_keys = ON")
    connection.executescript(schema_path.read_text())

    dataset = Dataset(None, "test.csv", None, 6)
    dataset.id = insert_dataset(connection, dataset)

    measurements = [
        Measurement(None, dataset.id, "01-01-2025 01:00", "BE", 8500),
        Measurement(None, dataset.id, None, "BE", 7500),
        Measurement(None, dataset.id, "01-01-2025 03:00", None, 6500),
        Measurement(None, dataset.id, "01-01-2025 04:00", "BE", None),
        Measurement(None, dataset.id, "01-01-2025 05:00", "BE", -50),
        Measurement(None, dataset.id, "01-01-2025 06:00", "BE", 9500)
    ]

    for measurement in measurements:
        insert_measurement(connection, measurement)

    connection.commit()

    quality = analyze_dataset(connection, dataset.id)

    for name, value in quality.items():
        print(name, ":", value)

    assert quality["total_rows"] == 6
    assert quality["missing_timestamps"] == 1
    assert quality["missing_countries"] == 1
    assert quality["missing_loads"] == 1
    assert quality["negative_loads"] == 1

    print("All checks passed.")

finally:
    connection.close()
