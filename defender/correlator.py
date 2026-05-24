from collections import defaultdict
from datetime import datetime, timezone


class Correlator:
    def __init__(self, session_timeout: int = 120):
        self.session_timeout = session_timeout
        self.sessions: dict[str, dict] = {}

    def correlate(self, event: dict) -> dict | None:
        target = event.get("data", {}).get("target", "unknown")
        ts = self._to_epoch(event.get("timestamp", ""))
        session = self._get_or_create_session(target, ts)
        session["events"].append(event)
        session["last_seen"] = ts
        session["event_count"] = len(session["events"])
        if self._is_complete(session):
            return self._finalize_session(session)
        return None

    def _get_or_create_session(self, target: str, ts: float) -> dict:
        if target in self.sessions:
            session = self.sessions[target]
            if ts - session["last_seen"] <= self.session_timeout:
                return session
        session = {
            "target": target,
            "start_time": ts,
            "last_seen": ts,
            "events": [],
            "event_count": 0,
        }
        self.sessions[target] = session
        return session

    def _is_complete(self, session: dict) -> bool:
        return session["event_count"] >= 3

    def _finalize_session(self, session: dict) -> dict:
        event_types = set(e.get("event_type") for e in session["events"])
        return {
            "event_type": "correlation_alert",
            "data": {
                "target": session["target"],
                "event_count": session["event_count"],
                "duration": round(session["last_seen"] - session["start_time"], 2),
                "event_types": list(event_types),
            }
        }

    @staticmethod
    def _to_epoch(ts_str: str) -> float:
        try:
            dt = datetime.fromisoformat(ts_str)
            return dt.timestamp()
        except (ValueError, TypeError):
            return 0.0
