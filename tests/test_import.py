import csv
from pathlib import Path
from services.import_services import create_measurement

project_root = Path(__file__).resolve().parents[1]

csv_path = (
    project_root
    / "data"
    / "raw"
    / "monthly_hourly_load_values_2025.csv"
)

with open(csv_path, "r", encoding="utf-8-sig",
          newline="") as file:

    reader = csv.DictReader(file, delimiter="\t")

    for i in range(5):

        row = next(reader)

        measurement = create_measurement(row, 1)

        print(
            measurement.timestamp,
            measurement.country_code,
            measurement.load_mw
        )