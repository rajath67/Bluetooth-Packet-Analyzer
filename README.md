# Bluetooth Packet Analyzer & QA Automation

## Project Overview
A Python-based Bluetooth Low Energy (BLE) packet analyzer that reads packet capture files, identifies protocol layers, counts security-related packets, performs basic QA checks, and generates CSV and JSON reports.

## Technologies Used
- Python 3.11
- PyShark
- Wireshark
- TShark
- Pytest
- CSV and JSON

## Features
- BLE packet capture analysis
- Protocol layer identification
- SMP packet detection
- ATT packet detection
- Packet statistics
- Basic automated QA checks
- CSV report generation
- JSON report generation
- Automated testing using Pytest

## Project Structure
```text
Bluetooth-Packet-Analyzer/
├── captures/
├── src/
│   ├── __init__.py
│   ├── ble_analyzer.py
│   ├── packet_reader.py
│   └── report_generator.py
├── reports/
├── tests/
│   └── test_analyzer.py
├── requirements.txt
└── README.md
```

## Installation

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Analyzer

```bash
python -m src.ble_analyzer
```

## Run Automated Tests

```bash
python -m pytest tests/ -v
```

## Sample Results

- Total BLE packets: 276
- SMP packets: 6
- ATT packets: 0
- L2CAP packets: 6

## Output Reports

The application generates:
- reports/ble_report.csv
- reports/ble_report.json

## Learning Outcomes
- Bluetooth Low Energy packet analysis
- Bluetooth security protocol identification
- Python automation
- QA testing fundamentals
- Automated testing using Pytest
- Packet-level debugging