import sqlite3
from models.dataset import Dataset
from models.measurement import Measurement

def insert_dataset(connection,dataset):
    cursor=connection.cursor()

    query="""
        INSERT INTO datasets (filename,row_count)
        VALUES(?,?)
    """
    try :
        cursor.execute(query, (
         dataset.filename,
         dataset.row_count
         ))
        
    except sqlite3.Error as error:
        print(f"Error : {error}")
        raise

    return cursor.lastrowid

    
def insert_measurement(connection,measurement):
    cursor=connection.cursor()

    query="""
        INSERT INTO measurements (dataset_id, timestamp, country_code, load_mw)
        values (?,?,?,?)

    """
    try:
        cursor.execute(query,(
            measurement.dataset_id,
            measurement.timestamp,
            measurement.country_code,
            measurement.load_mw
        ))

    except sqlite3.Error as error:
        print(f"Error: {error}")
        raise

    return cursor.lastrowid

def get_dataset(connection,dataset_id):
    cursor=connection.cursor()

    query="""
        SELECT id, filename, created_at, row_count
        FROM datasets
        WHERE id=?
    """
    try:

        cursor.execute(query,(
            dataset_id,
        ))

        row=cursor.fetchone()

        if row is None:
            return None

        return Dataset(
            row[0],
            row[1],
            row[2],
            row[3]
        )

    except sqlite3.Error as error:
        print(f"Error: {error}")
        raise

def get_datasets(connection):
    cursor = connection.cursor()

    query = """
        SELECT id, filename, created_at, row_count
        FROM datasets
        ORDER BY id

    """

    try:


        cursor.execute(query)

        datasets = []

        for row in cursor.fetchall():

            dataset = Dataset(
                row[0],
                row[1],
                row[2],
                row[3]
            )

            datasets.append(dataset)

        return datasets
    
    except sqlite3.Error as error:
            print(f"Error: {error}")
            raise


def get_measurement(connection,measurement_id):
    cursor=connection.cursor()

    query="""
        SELECT id,dataset_id, timestamp, country_code, load_mw
        FROM measurements
        WHERE id = ?
    """

    try:
        cursor.execute(query,(
            measurement_id,
        ))

        row=cursor.fetchone()

        if row is None:
            return None

        return Measurement(
            row[0],
            row[1],
            row[2],
            row[3],
            row[4]
        )
    except sqlite3.Error as error:
        print(f"Error: {error}")
        raise

    
def update_measurement_load(connection, measurement_id, new_load):
    cursor=connection.cursor()

    query="""
        UPDATE measurements
        
        SET load_mw = ?
        WHERE id = ?
    """
    try:
        cursor.execute(query,(
            new_load,
            measurement_id
        ))

    except sqlite3.Error as error:
        print(f"Error: {error}")


    return cursor.rowcount

def get_quality_counts(connection, dataset_id):

    cursor = connection.cursor()

    query = """
        SELECT
            COUNT(*),
            COUNT(*) - COUNT(timestamp),
            COUNT(*) - COUNT(country_code),
            COUNT(*) - COUNT(load_mw),
            COUNT(CASE WHEN load_mw < 0 THEN 1 END)
        FROM measurements
        WHERE dataset_id = ?
    """

    cursor.execute(query, (dataset_id,))

    return cursor.fetchone()

def get_problematic_measurements(connection, dataset_id):
    cursor = connection.cursor()

    query = """
        SELECT id, dataset_id, timestamp, country_code, load_mw
        FROM measurements
        WHERE dataset_id = ?
        AND (
            timestamp IS NULL
            OR country_code IS NULL
            OR load_mw IS NULL
            OR load_mw < 0
        )
        ORDER BY id
        LIMIT 100
    """

    cursor.execute(query, (dataset_id,))

    measurements = []

    for row in cursor.fetchall():

        measurement = Measurement(
            row[0],
            row[1],
            row[2],
            row[3],
            row[4]
        )

        measurements.append(measurement)

    return measurements