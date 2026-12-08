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

        