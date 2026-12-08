import sqlite3
import json
from pathlib import Path

BASE_PATH=Path(__file__).resolve().parents[1]

def get_connection():
    config_path=BASE_PATH / "config.json"

    with open(config_path,"r") as jfile:
        config=json.load(jfile)
        database_path = BASE_PATH / config["database_path"]
        database_path.parent.mkdir(parents=True, exist_ok=True)

    try:
        connection=sqlite3.connect(database_path)
        connection.execute("PRAGMA foreign_keys = ON")

        return connection
    except sqlite3.Error as error:
        print(f"Couldn't reach the database {error}")
        raise

        
