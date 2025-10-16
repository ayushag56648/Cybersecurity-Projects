# simple_port_scanner.py

import socket

def scan_ports(target):
    print(f"Scanning target: {target}")
    open_ports = []
    for port in range(20, 1025):  # scan ports 20–1024
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        socket.setdefaulttimeout(0.5)
        result = s.connect_ex((target, port))
        if result == 0:
            open_ports.append(port)
        s.close()
    print("Open ports:", open_ports)

if __name__ == "__main__":
    target = input("Enter target host (e.g., google.com or 127.0.0.1): ")
    scan_ports(target)
