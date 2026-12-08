import csv
from pathlib import Path
from datetime import datetime

from services.quality_service import analyze_dataset


def export_quality_report(connection, dataset_id, report_directory):

    quality = analyze_dataset(connection, dataset_id)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")

    report_directory = Path(report_directory)
    report_directory.mkdir(parents=True, exist_ok=True)

    filename = f"quality_report_{dataset_id}_{timestamp}.csv"

    report_path = report_directory / filename

    with open(report_path, "w", newline="", encoding="utf-8") as file:

        writer = csv.writer(file)
        writer.writerow(["metric", "value"])

        for name, value in quality.items():
            writer.writerow([name, value])

    return report_path