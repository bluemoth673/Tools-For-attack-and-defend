from datetime import datetime, timezone


EVENT_SCHEMA_KEYS = {"timestamp", "source", "event_type", "data"}


def make_event(source: str, event_type: str, data: dict) -> dict:
    return {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "source": source,
        "event_type": event_type,
        "data": data if isinstance(data, dict) else {},
    }


def validate_event(event: dict) -> bool:
    if not isinstance(event, dict):
        return False
    for key in EVENT_SCHEMA_KEYS:
        if key not in event:
            return False
    if not isinstance(event["timestamp"], str):
        return False
    if not isinstance(event["source"], str):
        return False
    if not isinstance(event["event_type"], str):
        return False
    if not isinstance(event["data"], dict):
        return False
    return True
