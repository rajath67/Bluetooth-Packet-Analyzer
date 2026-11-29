import pyshark

def read_packets(file_path):

    capture = pyshark.FileCapture(
        file_path,
        keep_packets=False
    )

    packet_count = 0

    try:
        for packet in capture:
            packet_count += 1

            print(f"\nPacket Number: {packet_count}")

            print("Protocol Layers:")

            for layer in packet.layers:
                print(layer.layer_name)

    finally:
        capture.close()

    print(f"\nTotal Packets: {packet_count}")


if __name__ == "__main__":
    read_packets("captures/lp-justworks.pcap")