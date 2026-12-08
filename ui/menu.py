from pathlib import Path
from services.import_services import import_dataset
from services.quality_service import analyze_dataset
from services.report_service import export_quality_report

BASE_PATH = Path(__file__).resolve().parents[1]


from data_access.database_operations import (
    get_datasets,
    get_dataset,
    get_problematic_measurements,
    get_measurement,
    update_measurement_load
)


def show_menu(connection):

    while True:
        print("\n================================")
        print("      DATA QUALITY ANALYZER")
        print("==================================")
        print("1. Import dataset")
        print("2. View datasets")
        print("3. Analyze data quality")
        print("4. Inspect problematic measurements")
        print("5. Modify measurement")
        print("6. Export quality report")
        print("0. Exit")

        option = input("\nSelect an option: ")

        if option == "0":
            print("Closing application...")
            break
        
        elif option == "1":
            import_dataset_menu(connection)
        elif option == "2":
            view_datasets_menu(connection)
        elif option == "3":
            analyze_dataset_menu(connection)
        elif option == "4":
            inspect_measurements_menu(connection)
        elif option == "5":
             modify_measurement_menu(connection)
        elif option == "6":
            export_report_menu(connection)

        else:
            print("Option not implemented yet.")

def import_dataset_menu(connection):

    csv_path = Path(input("Enter the CSV file path: ").strip())

    if not csv_path.is_file():
        print("CSV file not found.")
        return

    try:
        dataset_id = import_dataset(connection, csv_path)

        connection.commit()

        print("Dataset imported successfully.")
        print(f"Dataset ID: {dataset_id}")

    except Exception as error:
        connection.rollback()
        print(f"Import failed: {error}")

def view_datasets_menu(connection):

    datasets = get_datasets(connection)

    if not datasets:
        print("No datasets available.")
        return

    print("\n--- Available datasets ---")

    for dataset in datasets:
        print(f"ID: {dataset.id}")
        print(f"Filename: {dataset.filename}")
        print(f"Created at: {dataset.created_at}")
        print(f"Rows: {dataset.row_count}")
        print("-------------------------")


def analyze_dataset_menu(connection):

    try:
        dataset_id = int(input("Enter dataset ID: "))

    except ValueError:
        print("Invalid dataset ID.")
        return

    dataset = get_dataset(connection, dataset_id)

    if dataset is None:
        print("Dataset not found.")
        return

    quality = analyze_dataset(connection, dataset_id)

    print(f"\n--- Quality analysis: {dataset.filename} ---")

    for name, value in quality.items():
        print(f"{name}: {value}")

def inspect_measurements_menu(connection):

    try:
        dataset_id = int(input("Enter dataset ID: "))

    except ValueError:
        print("Invalid dataset ID.")
        return

    dataset = get_dataset(connection, dataset_id)

    if dataset is None:
        print("Dataset not found.")
        return

    measurements = get_problematic_measurements(
        connection,
        dataset_id
    )

    if not measurements:
        print("No problematic measurements found.")
        return

    print("\n--- Problematic measurements (maximum 100) ---")

    for measurement in measurements:
        print(f"ID: {measurement.id}")
        print(f"Timestamp: {measurement.timestamp}")
        print(f"Country: {measurement.country_code}")
        print(f"Load: {measurement.load_mw} MW")
        print("-------------------------")

def modify_measurement_menu(connection):

    try:
        measurement_id = int(input("Enter measurement ID: "))

    except ValueError:
        print("Invalid measurement ID.")
        return

    measurement = get_measurement(
        connection,
        measurement_id
    )

    if measurement is None:
        print("Measurement not found.")
        return

    print(f"Dataset ID: {measurement.dataset_id}")
    print(f"Timestamp: {measurement.timestamp}")
    print(f"Country: {measurement.country_code}")
    print(f"Current load: {measurement.load_mw} MW")

    try:
        new_load = float(input("Enter new load (MW): "))

    except ValueError:
        print("Invalid load value.")
        return

    if new_load < 0:
        print("Load cannot be negative.")
        return

    try:
        changed = update_measurement_load(
            connection,
            measurement_id,
            new_load
        )

        if changed == 1:
            connection.commit()
            print("Measurement updated successfully.")

        else:
            connection.rollback()
            print("Measurement could not be updated.")

    except Exception as error:
        connection.rollback()
        print(f"Update failed: {error}")



def export_report_menu(connection):

    try:
        dataset_id = int(input("Enter dataset ID: "))

    except ValueError:
        print("Invalid dataset ID.")
        return

    dataset = get_dataset(connection, dataset_id)

    if dataset is None:
        print("Dataset not found.")
        return

    report_directory = BASE_PATH / "reports"

    try:
        report_path = export_quality_report(
            connection,
            dataset_id,
            report_directory
        )

        print("Report generated successfully.")
        print(f"Report: {report_path.name}")

    except Exception as error:
        print(f"Report generation failed: {error}")