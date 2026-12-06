from pathlib import Path
from .connection import get_connection

def create_tables():
    connection = get_connection()

    try:
        schema_path=Path(__file__).resolve().parent / "schema.sql"

        with open(schema_path,'r') as file:
            schema=file.read()

            cursor=connection.cursor()
            cursor.executescript(schema)

            connection.commit()
    finally:

        connection.close()
