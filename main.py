from services.scripts.database.create_tables import create_tables

def main():
    create_tables()
    print("Database succesfully initialized")


if __name__ == "__main__":
    main()
    