import csv
import json
import os


def generate_reports(report_data):

    os.makedirs("reports", exist_ok=True)

    # Generate JSON report
    with open("reports/ble_report.json", "w") as file:
        json.dump(report_data, file, indent=4)

    # Generate CSV report
    with open("reports/ble_report.csv", "w", newline="") as file:

        writer = csv.writer(file)

        writer.writerow(["Metric", "Value"])

        for key, value in report_data.items():
            writer.writerow([key, value])

    print("\nCSV and JSON reports generated successfully!")