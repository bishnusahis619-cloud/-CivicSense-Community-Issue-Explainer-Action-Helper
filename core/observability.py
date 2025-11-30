import time, json
LOGS = []

def log_event(event_type: str, payload: dict) -> None:
    entry = {"ts": time.time(), "event": event_type, "payload": payload}
    LOGS.append(entry)
    # Also print for immediate visibility
    print("LOG:", json.dumps(entry))
