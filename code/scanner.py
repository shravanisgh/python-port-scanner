import socket

COMMON_PORTS = {
    21: "FTP",
    22: "SSH",
    23: "Telnet",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    110: "POP3",
    143: "IMAP",
    443: "HTTPS",
    3306: "MySQL",
    3389: "RDP",
}

def scan_port(host, port):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1)
        result = sock.connect_ex((host, port))
        sock.close()
        return result == 0
    except:
        return False

def main():
    print("🔎 Python Port Scanner (Red Team Edition)")
    target = input("Enter target IP / Host (e.g. 127.0.0.1): ")

    print(f"\nScanning {target}...\n")

    for port, service in COMMON_PORTS.items():
        if scan_port(target, port):
            print(f"[OPEN] Port {port} ({service})")

    print("\nScan completed.")

if __name__ == "__main__":
    main()
