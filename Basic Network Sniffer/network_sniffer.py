from scapy.all import sniff, IP, TCP, UDP, ICMP
import csv
from datetime import datetime

filename = "captured_packets.csv"

with open(filename, "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow([
        "Time",
        "Source IP",
        "Destination IP",
        "Protocol"
    ])

def analyze_packet(packet):
    if IP in packet:
        source = packet[IP].src
        destination = packet[IP].dst

        if TCP in packet:
            protocol = "TCP"
        elif UDP in packet:
            protocol = "UDP"
        elif ICMP in packet:
            protocol = "ICMP"
        else:
            protocol = "Other"

        time_now = datetime.now().strftime("%H:%M:%S")

        print("Time:", time_now)
        print("Source IP:", source)
        print("Destination IP:", destination)
        print("Protocol:", protocol)
        print("----------------------")

        with open(filename, "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([
                time_now,
                source,
                destination,
                protocol
            ])

print("Network Sniffer Started")
print("Capturing your own computer's network traffic.")
print("Press Ctrl+C to stop.")

try:
    sniff(
        filter="ip",
        prn=analyze_packet,
        store=False,
        iface=r"\Device\NPF_Loopback",
        timeout=30
    )
except PermissionError:
    print("Permission denied. Check Windows permissions.")
except Exception as error:
    print("Error:", error)

print("Capture finished.")
print("Results saved in:", filename)
