from pathlib import Path
from services.import_services import import_dataset
from services.quality_service import analyze_dataset


from data_access.database_operations import (
    get_datasets,
    get_dataset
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
        elif option == "1":
            import_dataset_menu(connection)
        elif option == "2":
            view_datasets_menu(connection)
        elif option == "3":
            analyze_dataset_menu(connection)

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