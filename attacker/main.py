import argparse
import sys
import threading
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from modules.scanner import scan_port, probe_service, COMMON_PORTS
from utils.helpers import evasion_delay


LOG_PATH = Path(__file__).resolve().parent.parent / "logs" / "events.jsonl"


def attacker_worker(target: str, ports: list[int], mode: str) -> None:
    for port in ports:
        evasion_delay(mode)
        scan_port(str(LOG_PATH), target, port, mode)
        if port in [22, 80, 443, 3306, 8080]:
            evasion_delay(mode)
            probe_service(str(LOG_PATH), target, port, mode)


def main() -> None:
    parser = argparse.ArgumentParser(description="Multi-Phase Recon Attacker Simulation")
    parser.add_argument("--target", required=True, help="Target IP or hostname")
    parser.add_argument("--mode", choices=["normal", "stealth"], default="normal", help="Attack mode")
    parser.add_argument("--threads", type=int, default=3, help="Number of threads")
    args = parser.parse_args()

    LOG_PATH.parent.mkdir(parents=True, exist_ok=True)

    ports_per_thread = len(COMMON_PORTS) // args.threads
    threads = []

    for i in range(args.threads):
        start = i * ports_per_thread
        end = start + ports_per_thread if i < args.threads - 1 else len(COMMON_PORTS)
        port_slice = COMMON_PORTS[start:end]
        t = threading.Thread(target=attacker_worker, args=(args.target, port_slice, args.mode))
        threads.append(t)
        t.start()

    for t in threads:
        t.join()

    print(f"[+] Attacker finished. Target={args.target}, Mode={args.mode}, Threads={args.threads}")


if __name__ == "__main__":
    main()
