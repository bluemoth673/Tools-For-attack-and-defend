import argparse
import json
import queue
import sys
import threading
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from detector import Detector
from correlator import Correlator


LOG_PATH = Path(__file__).resolve().parent.parent / "logs" / "events.jsonl"

detector_queue: queue.Queue = queue.Queue()
correlator_queue: queue.Queue = queue.Queue()


def log_monitor(log_path: str, interval: float = 0.5) -> None:
    last_position = 0
    while True:
        path = Path(log_path)
        if path.exists():
            with open(log_path, "r") as f:
                f.seek(last_position)
                for line in f:
                    line = line.strip()
                    if not line:
                        continue
                    try:
                        event = json.loads(line)
                        detector_queue.put(event)
                        correlator_queue.put(event)
                    except json.JSONDecodeError:
                        continue
                last_position = f.tell()
        time.sleep(interval)


def detection_loop(detector: Detector) -> None:
    while True:
        event = detector_queue.get()
        alert = detector.analyze(event)
        if alert:
            print(f"[!] DETECTION: {json.dumps(alert, indent=2)}")


def correlation_loop(correlator: Correlator) -> None:
    while True:
        event = correlator_queue.get()
        session = correlator.correlate(event)
        if session:
            print(f"[!] CORRELATION: {json.dumps(session, indent=2)}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Multi-Phase Recon Defender")
    parser.add_argument("--threshold", type=int, default=5, help="Detection threshold (events)")
    parser.add_argument("--window", type=int, default=60, help="Time window in seconds")
    args = parser.parse_args()

    LOG_PATH.parent.mkdir(parents=True, exist_ok=True)

    detector = Detector(threshold=args.threshold, window=args.window)
    correlator = Correlator()

    print(f"[*] Defender started. Threshold={args.threshold}, Window={args.window}s")
    print(f"[*] Monitoring: {LOG_PATH}")

    threads = [
        threading.Thread(target=log_monitor, args=(str(LOG_PATH),), daemon=True),
        threading.Thread(target=detection_loop, args=(detector,), daemon=True),
        threading.Thread(target=correlation_loop, args=(correlator,), daemon=True),
    ]

    for t in threads:
        t.start()

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n[*] Defender stopped.")


if __name__ == "__main__":
    main()
