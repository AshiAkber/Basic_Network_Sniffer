# Basic Network Sniffer

## Project Overview
This project is developed as part of the CodeAlpha Cyber Security Internship.

The Basic Network Sniffer is a Python-based application that captures and analyzes authorized network traffic using Scapy.

## Objectives
- Capture network packets in an authorized lab environment.
- Identify source and destination IP addresses.
- Identify network protocols such as TCP, UDP and ICMP.
- Store captured packet information in a CSV file.

## Technologies Used
- Python 3
- Scapy
- Npcap
- Visual Studio Code

## Project Files
- `network_sniffer.py` – Main Python program.
- `captured_packets.csv` – Captured packet information.
- `Evidence/` – Screenshots of installation, code and execution.

## How to Run

Install Scapy:

```bash
py -m pip install scapy
```

Run the program:

```bash
py network_sniffer.py
```

## Expected Output
The program displays capture time, source IP, destination IP and network protocol.

Captured packet information is saved in a CSV file.

## Testing
The program was tested using loopback traffic on the local computer.

## Internship
CodeAlpha Cyber Security Internship

## Disclaimer
This project is intended for educational purposes. Network traffic should only be captured on systems and networks for which permission has been granted.
