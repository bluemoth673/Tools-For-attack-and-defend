from collections import defaultdict
from datetime import datetime, timezone


ALERT_EVENT_TYPES = {"port_scan", "service_probe"}


class Detector:
    def __init__(self, threshold: int = 5, window: int = 60):
        self.threshold = threshold
        self.window = window
        self.event_timestamps: dict[str, list[float]] = defaultdict(list)

    def analyze(self, event: dict) -> dict | None:
        if event.get("event_type") not in ALERT_EVENT_TYPES:
            return None
        target = event.get("data", {}).get("target", "unknown")
        ts = self._to_epoch(event.get("timestamp", ""))
        self.event_timestamps[target].append(ts)
        return self._check_threshold(target)

    def _check_threshold(self, target: str) -> dict | None:
        timestamps = self.event_timestamps[target]
        now = datetime.now(timezone.utc).timestamp()
        cutoff = now - self.window
        recent = [t for t in timestamps if t > cutoff]
        self.event_timestamps[target] = recent
        if len(recent) >= self.threshold:
            return {
                "event_type": "detection_alert",
                "data": {
                    "target": target,
                    "count": len(recent),
                    "window": self.window,
                    "reason": "repeated_scans",
                }
            }
        return None

    @staticmethod
    def _to_epoch(ts_str: str) -> float:
        try:
            dt = datetime.fromisoformat(ts_str)
            return dt.timestamp()
        except (ValueError, TypeError):
            return 0.0
