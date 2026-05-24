import random
from pathlib import Path

from shared.logger import append_event


COMMON_PORTS = [
    21, 22, 23, 25, 53, 80, 110, 143, 443, 445,
    993, 995, 1433, 1521, 3306, 3389, 5432, 6379, 8080, 8443,
]

SERVICES = {
    21: "FTP", 22: "SSH", 23: "Telnet", 25: "SMTP", 53: "DNS",
    80: "HTTP", 110: "POP3", 143: "IMAP", 443: "HTTPS", 445: "SMB",
    993: "IMAPS", 995: "POP3S", 1433: "MSSQL", 1521: "Oracle",
    3306: "MySQL", 3389: "RDP", 5432: "PostgreSQL", 6379: "Redis",
    8080: "HTTP-Alt", 8443: "HTTPS-Alt",
}


def scan_port(log_path: str, target: str, port: int, mode: str) -> None:
    open_port = random.random() < 0.3
    service = SERVICES.get(port, "Unknown")
    append_event(log_path, "attacker", "port_scan", {
        "target": target,
        "port": port,
        "service": service,
        "open": open_port,
    })


def probe_service(log_path: str, target: str, port: int, mode: str) -> None:
    service = SERVICES.get(port, "Unknown")
    banner = f"{service}/1.0" if random.random() < 0.5 else f"{service}/2.0"
    append_event(log_path, "attacker", "service_probe", {
        "target": target,
        "port": port,
        "service": service,
        "banner": banner,
    })
