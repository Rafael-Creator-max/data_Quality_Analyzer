import csv
import sqlite3
from pathlib import Path

from services.import_services import import_dataset
from services.quality_service import analyze_dataset
from services.report_service import export_quality_report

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


    # Export quality report
    report_directory = project_root / "reports"

    report_path = export_quality_report(
        connection,
        dataset_id,
        report_directory
    )

    assert report_path.exists()

    print("Report generated:", report_path.name)

    # Verify report contents
    with open(report_path, "r", encoding="utf-8") as file:

        reader = csv.DictReader(file)
        report = {}

        for row in reader:
            report[row["metric"]] = int(row["value"])

    assert report == quality

    print("Report contents verified")

    print("------------------------------------------ \n")

    print("All checks passed.")

finally:
    connection.close()