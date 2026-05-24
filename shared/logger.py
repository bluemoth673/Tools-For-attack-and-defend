import json
import threading
from pathlib import Path

from .schemas import make_event, validate_event


_write_lock = threading.Lock()


def append_event(log_path: str, source: str, event_type: str, data: dict) -> None:
    event = make_event(source, event_type, data)
    line = json.dumps(event, default=str, ensure_ascii=False)
    path = Path(log_path)
    with _write_lock:
        path.parent.mkdir(parents=True, exist_ok=True)
        with open(path, "a", encoding="utf-8") as f:
            f.write(line + "\n")
            f.flush()


def read_events(log_path: str):
    path = Path(log_path)
    if not path.is_file():
        return
    try:
        with open(path, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                try:
                    event = json.loads(line)
                    if validate_event(event):
                        yield event
                except json.JSONDecodeError:
                    continue
    except OSError:
        return
