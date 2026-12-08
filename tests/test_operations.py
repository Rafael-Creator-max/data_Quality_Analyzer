import sqlite3

from pathlib import Path
from models.dataset import Dataset
from models.measurement import Measurement

from data_access.database_operations import(
    get_dataset,
    get_measurement,
    insert_dataset,
    insert_measurement,
    update_measurement_load,
    get_datasets,
    get_problematic_measurements
)

connection=sqlite3.connect(":memory:")
cursor=connection.cursor()

try:
    cursor.execute("PRAGMA foreign_keys = ON")

    project_root=Path(__file__).resolve().parents[1]
    schema_path=project_root / "data_access" / "schema.sql"

    with open(schema_path,"r") as file:
        query=file.read()

        cursor.executescript(query)

    #Insert the test dataset
    dataset=Dataset(None,"test.csv",None,1)
    dataset.id=insert_dataset(connection,dataset)


    #Insert the test measurement

    measurement=Measurement(None,dataset.id,"2026-01-01 01:00:00","BE",-50.0)
    measurement.id=insert_measurement(
        connection,
        measurement
    )

    connection.commit()

    #Get records
    saved_dataset = get_dataset(connection, dataset.id)
    saved_measurement = get_measurement(
        connection, measurement.id
    )

    assert saved_dataset is not None
    assert saved_measurement is not None

    assert saved_dataset.filename == "test.csv"
    assert saved_measurement.load_mw == -50.0

    print("Dataset:", saved_dataset.filename)
    print("Original load:", saved_measurement.load_mw)

    #Find problematic rows test

    problems = get_problematic_measurements(connection, dataset.id)

    for measurement in problems:
        print("Problematic measurement:", measurement.id, measurement.load_mw)

    assert len(problems) == 1
    assert problems[0].load_mw == -50.0    

    # Update measurement
    changed = update_measurement_load(
        connection, measurement.id, 8500.0
    )

    connection.commit()

    saved_measurement = get_measurement(
        connection, measurement.id
    )

    assert changed == 1
    assert saved_measurement.load_mw == 8500.0

    print("Updated load:", saved_measurement.load_mw)

    #Datasets retrieval test
    datasets = get_datasets(connection)

    for dataset in datasets:
        print(dataset.id, dataset.filename, dataset.row_count)

    assert len(datasets) == 1
    assert datasets[0].filename == "test.csv"
    assert datasets[0].row_count == 1

    print("Dataset retrieval passed.")  

    #Find problematic rows test
    problems = get_problematic_measurements(connection, dataset.id)

    assert len(problems) == 0

    print("Problematic measurement retrieval passed.")

    print("------------------------ \n") 

    print("All checks passed.!!!")
 

finally:
    connection.close()

