import sqlite3
import json
from pathlib import Path

BASE_PATH=Path(__file__).resolve().parent[3]

def get_connection():
    config_path=BASE_PATH / "config.json"

    with open(config_path,"r") as jfile:
        database_path = jfile["database_path"]

        try:
            connection=sqlite3.connect(database_path)
            connection.execute("PRAGMA foreing_keys = ON")

            return connection
        except:
            print("Couldn't reach the database")

        