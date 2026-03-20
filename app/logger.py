import datetime
import json

LOG_FILE = "mergeagent.log"

def log_event(event: str, data: dict) -> None:
<<<<<<< HEAD
    entry = {
        "timestamp": datetime.datetime.now().isoformat(),
        "event": event,
        "data": data,
        "level": "INFO"
    }
    print(json.dumps(entry))
=======
    line = f"[{datetime.datetime.now()}] {event}: {data}\n"
    with open(LOG_FILE, "a") as f:
        f.write(line)
>>>>>>> feature/logging-to-file
