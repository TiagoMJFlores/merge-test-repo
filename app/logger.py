import datetime
import json

def log_event(event: str, data: dict) -> None:
    entry = {
        "timestamp": datetime.datetime.now().isoformat(),
        "event": event,
        "data": data,
        "level": "INFO"
    }
    print(json.dumps(entry))
