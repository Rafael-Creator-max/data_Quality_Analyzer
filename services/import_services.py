from models.measurement import Measurement
from models.dataset import Dataset

import csv
from pathlib import Path

from data_access.database_operations import (
    insert_dataset,
    insert_measurement
)



def create_measurement(row,dataset_id):
    timestamp = row["DateUTC"].strip() or None
    country_code = row["CountryCode"].strip() or None
    load_mw = row["Value"].strip()

    if load_mw == "":
        load_mw = None
    else:
        load_mw = float(load_mw)

    measurement = Measurement(
        None,
        dataset_id,
        timestamp,
        country_code,
        load_mw
    )

    return measurement

def import_dataset(connection, csv_path):
    csv_path = Path(csv_path)

    with open(csv_path, "r", encoding="utf-8-sig",newline="") as file:
        reader = csv.DictReader(file, delimiter="\t")

        columns = ["DateUTC", "CountryCode", "Value"]

        for col in columns:
            if col not in (reader.fieldnames or []):
                raise ValueError(f"Missing column: {col}")

        row_count = sum(1 for row in reader)

        dataset = Dataset(
            None,
            csv_path.name,
            None,
            row_count
        )

        dataset.id = insert_dataset(connection, dataset)

        file.seek(0)

        reader = csv.DictReader(file, delimiter="\t")

        for row in reader:

            measurement = create_measurement(
                row,
                dataset.id
            )

            measurement.id = insert_measurement(
                connection,
                measurement
            )

    return dataset.id