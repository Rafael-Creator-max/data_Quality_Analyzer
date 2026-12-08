# DATA_QUALITY_ANALYZER V1

## Description:

DataQualityAnalyzer is a Python command-line application developed to analyze the quality of European electricity consumption datasets.

The application imports electricity consumption data from ENTSO-E CSV files into a local SQLite database. Users can inspect datasets, identify problematic measurements, correct consumption values and export data quality reports.

## Features

- Import ENTSO-E electricity consumption datasets.

- Store datasets and measurements in a SQLite database.

- View imported datasets.

- Analyze missing timestamps, country codes and consumption values.

- Detect negative consumption values.

- Inspect problematic measurements.

- Modify electricity consumption values.

- Export data quality reports to CSV.

## Requirements

- Python >= 3.12
- Git
- Python packages listed in requirements.txt

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/Rafael-Creator-max/data_Quality_Analyzer.git
cd data_Quality_Analyzer
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate the virtual environment.

Windows (Git Bash):

```bash
source .venv/Scripts/activate
```

Windows (PowerShell):

```powershell
.\.venv\Scripts\Activate.ps1
```

Linux or macOS:

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

## Database and configuration

The application uses a local SQLite database.

A populated example database is provided separately through Toledo.

This database is optional for trying the sample dataset included in the repository. You can use an empty database created automatically by the application.

### 1. Create the database directory

Create a directory named `database` in the root of the project.

```bash
mkdir -p database
```

Place the provided SQLite database file inside this directory.

### 2. Create the configuration file

Copy `config.example.json` and rename the copy to `config.json`.

```bash
cp config.example.json config.json
```

The configuration file has the following structure:

```json
{
  "database_path": "database/energy.db"
}
```

Adjust the database path to match the filename of the provided SQLite database.

The database path is relative to the project root.

The local configuration file and SQLite database are excluded from the Git repository.

If the configured database file does not exist, the application automatically creates the database and initializes the required tables, provided the parent directory exists.

## Running the application

Run the following command from the project root:

```bash
python main.py
```

The following menu will be displayed:

```text
================================
      DATA QUALITY ANALYZER
================================
1. Import dataset
2. View datasets
3. Analyze data quality
4. Inspect problematic measurements
5. Modify measurement
6. Export quality report
0. Exit
```

Select an option by entering its corresponding number.

## Supported CSV format

The application supports ENTSO-E electricity consumption datasets in long format.

The expected file format is tab-separated and uses UTF-8-SIG encoding.

The following columns are required:

| Column      | Description                   |
| ----------- | ----------------------------- |
| DateUTC     | Measurement timestamp         |
| CountryCode | Country code                  |
| Value       | Electricity consumption in MW |

Missing and negative values are preserved during import so that they can be detected during the quality analysis.

The original datasets are not included in the repository.

## Data quality analysis

The application calculates the following quality metrics:

- Total number of measurements.
- Number of missing timestamps.
- Number of missing country codes.
- Number of missing consumption values.
- Number of negative consumption values.

Problematic measurements can be inspected through the terminal.

Consumption values can be corrected by entering the corresponding measurement ID and providing a new value.

Changes are saved in the SQLite database.

## Reports

Data quality reports can be exported using option 6 in the main menu.

Reports are generated in CSV format and stored in the `reports/` directory.

Each report contains the dataset ID and generation timestamp in its filename.

Example:

```text
quality_report_1_20261208_191238_865515.csv
```

Example report content for the sample dataset before corrections:

```csv
metric,value
total_rows,20
missing_timestamps,1
missing_countries,1
missing_loads,1
negative_loads,1
```

## Running the tests

Run the following commands from the project root. The tests use the included sample dataset and in-memory databases, so the original datasets and the Toledo database are not required.

```bash
python -m tests.test_import
python -m tests.test_import_database
python -m tests.test_operations
python -m tests.test_quality
python -m tests.test_quality_errors
```

The quality test also generates a CSV report in `reports/`.

## Database structure

The SQLite database consists of two tables:

### datasets

Stores information about imported datasets.

- id
- filename
- created_at
- row_count

### measurements

Stores individual electricity consumption measurements.

- id
- dataset_id
- timestamp
- country_code
- load_mw

Each measurement belongs to a dataset through the dataset_id foreign key.

## Data source

European Network of Transmission System Operators for Electricity (ENTSO-E).

https://transparency.entsoe.eu/

## Sample dataset

A small synthetic dataset with 20 measurements is included in the repository to demonstrate the
import and data quality analysis functionalities without downloading the original datasets.

The file is tab-separated, matching the supported import format.

The dataset is located at:

`data/sample/sample_measurements.csv`

To import the sample dataset:

1. Create `config.json` as explained above, then start the application using `python main.py`.
2. Select option 1 (Import dataset).
3. Enter `data/sample/sample_measurements.csv`.
4. Select option 3 to analyze the imported dataset.
5. Enter the corresponding dataset ID.

The sample dataset contains intentional data quality errors:

- One missing timestamp.
- One missing country code.
- One missing consumption value.
- One negative consumption value.

These errors allow users to test the quality analysis, measurement
inspection, consumption correction and CSV report generation functionalities.

Before correcting any values, the quality analysis should report 20 total measurements and one occurrence of each error listed above.

Use option 4 to find the measurement IDs, then option 5 to correct the missing or negative consumption value. Missing timestamps and country codes remain visible because option 5 only changes consumption values. Use option 6 to export the quality report.

The original ENTSO-E datasets are not included in the repository.
A populated SQLite database is provided separately through Toledo.

## Author

Rafael Perez

Applied Computer Science - AI & Big Data

VIVES University of Applied Sciences

Programming in Python - 2026-2027
