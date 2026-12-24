"""
Python Network Scanner
----------------------
A simple TCP port scanner for authorized network testing.

Author: YOUR NAME
Language: Python 3
"""

import argparse
import socket
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime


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
    445: "SMB",
    3306: "MySQL",
    3389: "RDP",
    5432: "PostgreSQL",
    8080: "HTTP-Proxy",
}


def display_banner():
    """Print the application banner."""
    print("=" * 55)
    print("          PYTHON NETWORK SCANNER")
    print("          Network Security Tool")
    print("=" * 55)


def resolve_target(target):
    """Resolve a hostname or IP address to an IPv4 address."""
    try:
        return socket.gethostbyname(target)
    except socket.gaierror:
        print("[ERROR] Unable to resolve target.")
        return None


def scan_port(target_ip, port, timeout):
    """Return port and service if a TCP connection succeeds."""
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.settimeout(timeout)
            result = sock.connect_ex((target_ip, port))
            if result == 0:
                return port, COMMON_PORTS.get(port, "Unknown")
    except OSError:
        pass

    return None


def parse_ports(port_string):
    """Validate comma-separated TCP port numbers."""
    try:
        ports = sorted(set(int(item.strip()) for item in port_string.split(",")))
        if not ports or any(port < 1 or port > 65535 for port in ports):
            raise ValueError
        return ports
    except ValueError as exc:
        raise argparse.ArgumentTypeError(
            "Enter comma-separated port numbers between 1 and 65535."
        ) from exc


def run_scanner(target, ports, timeout, workers):
    """Scan the requested TCP ports and print the results."""
    display_banner()

    target_ip = resolve_target(target)
    if target_ip is None:
        return

    print(f"Target Host : {target}")
    print(f"Target IP   : {target_ip}")
    print(f"Scan Started: {datetime.now().astimezone().isoformat(timespec='seconds')}")
    print("-" * 55)

    open_ports = []

    with ThreadPoolExecutor(max_workers=workers) as executor:
        futures = [
            executor.submit(scan_port, target_ip, port, timeout)
            for port in ports
        ]

        for future in as_completed(futures):
            result = future.result()
            if result is not None:
                open_ports.append(result)

    print("\nSCAN RESULTS")
    print("-" * 55)

    if open_ports:
        print(f"{'PORT':<12}{'STATE':<15}SERVICE")
        print("-" * 40)
        for port, service in sorted(open_ports):
            print(f"{port:<12}{'OPEN':<15}{service}")
    else:
        print("No open ports found in the selected port list.")

    print("-" * 55)
    print(f"Total Ports Checked : {len(ports)}")
    print(f"Open Ports Found    : {len(open_ports)}")
    print(f"Scan Completed      : {datetime.now().astimezone().isoformat(timespec='seconds')}")


def main():
    parser = argparse.ArgumentParser(
        description="A simple Python TCP port scanner for authorized testing."
    )
    parser.add_argument(
        "target",
        help="Target IP address or hostname (only scan systems you are authorized to test)",
    )
    parser.add_argument(
        "--ports",
        type=parse_ports,
        default=parse_ports("21,22,23,25,53,80,110,143,443,445,3306,3389,5432,8080"),
        help="Comma-separated TCP ports (default: common ports)",
    )
    parser.add_argument(
        "--timeout",
        type=float,
        default=1.0,
        help="Connection timeout in seconds (default: 1.0)",
    )
    parser.add_argument(
        "--workers",
        type=int,
        default=20,
        help="Maximum concurrent workers, from 1 to 100 (default: 20)",
    )

    args = parser.parse_args()

    if not 0 < args.timeout <= 30:
        parser.error("--timeout must be greater than 0 and no more than 30.")
    if not 1 <= args.workers <= 100:
        parser.error("--workers must be between 1 and 100.")

    run_scanner(args.target, args.ports, args.timeout, args.workers)


if __name__ == "__main__":
    main()
