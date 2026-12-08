from data_access.create_tables import create_tables
from data_access.connection import get_connection
from ui.menu import show_menu


def main():
    create_tables()
    connection = get_connection()

    print("Data Quality Analyzer")
    print("Database succesfully initialized")

    try:
        show_menu(connection)

    finally:
        connection.close()
    


if __name__ == "__main__":
    main()
    