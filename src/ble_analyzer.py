import pyshark
from collections import Counter
from src.report_generator import generate_reports


def analyze_capture(file_path):

    capture = pyshark.FileCapture(
        file_path,
        keep_packets=False
    )

    total_packets = 0
    layer_counts = Counter()
    smp_count = 0
    att_count = 0

    try:
        for packet in capture:

            total_packets += 1

            layers = [
                layer.layer_name.lower()
                for layer in packet.layers
            ]

            for layer in layers:
                layer_counts[layer] += 1

            if "btsmp" in layers:
                smp_count += 1

            if "btatt" in layers:
                att_count += 1

    finally:
        capture.close()

    report_data = {
        "Total Packets": total_packets,
        "SMP Packets": smp_count,
        "ATT Packets": att_count,
        "BLE Packets": layer_counts["btle"],
        "L2CAP Packets": layer_counts["btl2cap"]
    }

    print("\n===== BLE ANALYSIS REPORT =====")

    for key, value in report_data.items():
        print(f"{key}: {value}")

    print("\n===== PROTOCOL LAYER COUNTS =====")

    for layer, count in layer_counts.items():
        print(f"{layer}: {count}")

    print("\n===== QA CHECKS =====")

    if total_packets > 0:
        print("PASS: Capture file contains packets.")
    else:
        print("FAIL: Capture file is empty.")

    if smp_count > 0:
        print("PASS: Security packets detected.")
    else:
        print("WARNING: No SMP packets detected.")

    if att_count > 0:
        print("PASS: ATT communication detected.")
    else:
        print("INFO: No ATT packets detected in this capture.")

    generate_reports(report_data)

    return report_data


if __name__ == "__main__":

    analyze_capture("captures/lp-justworks.pcap")