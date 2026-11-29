from src.ble_analyzer import analyze_capture


def test_ble_capture():

    result = analyze_capture(
        "captures/lp-justworks.pcap"
    )

    assert result["Total Packets"] > 0

    assert result["SMP Packets"] > 0

    assert result["BLE Packets"] > 0


def test_packet_count():

    result = analyze_capture(
        "captures/lp-justworks.pcap"
    )

    assert result["Total Packets"] == 276


def test_security_packets():

    result = analyze_capture(
        "captures/lp-justworks.pcap"
    )

    assert result["SMP Packets"] == 6