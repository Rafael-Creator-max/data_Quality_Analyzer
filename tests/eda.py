#exploratory data analysis of the firsts test data sets 

import csv
from pathlib import Path

project_root=Path(__file__).resolve().parents[1]
data_path=project_root / "data" / "raw"

for csv_file in data_path.glob("*.csv"):
    print("Filename: ", csv_file.name)

    with open(csv_file,"r",encoding="utf-8-sig",newline="") as file:

        reader=csv.reader(file,delimiter="\t")

        print("\nColumns: ")
        print(next(reader))

        print("\nFirst 5 records")

        for i in range(5):
            print(next(reader,None))
