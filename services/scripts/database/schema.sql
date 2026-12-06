CREATE TABLE if NOT EXISTS datasets(
    id INTEGER PRIMARY KEY,
    filename TEXT not NULL,
    created_at TEXT DEFAULT CURRENT_TIMESTAMP,
    row_count INTEGER 

);


CREATE TABLE IF NOT EXISTS measurements(
    id INTEGER PRIMARY KEY,
    dataset_id INTEGER NOT NULL,
    timestamp TEXT,
    country_code TEXT,
    load_mw REAL,

    FOREIGN KEY (dataset_id) REFERENCES datasets(id)
)