import sqlite3
from pathlib import Path
from services.import_services import import_dataset
from data_access.database_operations import get_dataset

project_root = Path(__file__).resolve().parents[1]
schema_path = project_root / "data_access" / "schema.sql"
csv_path = project_root / "data" / "raw" / "monthly_hourly_load_values_2025.csv"

connection = sqlite3.connect(":memory:")

try:
    connection.execute("PRAGMA foreign_keys = ON")
    connection.executescript(schema_path.read_text())

    dataset_id = import_dataset(connection, csv_path)

    connection.commit()

    dataset = get_dataset(connection, dataset_id)

    print("Dataset:", dataset.filename)
    print("Expected rows:", dataset.row_count)

    cursor = connection.cursor()
    query="""
    SELECT COUNT(*)
    FROM measurements
    WHERE dataset_id = ?
    """

    cursor.execute(query, (dataset_id,))

    count = cursor.fetchone()[0]

    print("Imported rows:", count)

    assert count > 0
    assert count == dataset.row_count

    print("All checks passed.")

finally:
    connection.close()