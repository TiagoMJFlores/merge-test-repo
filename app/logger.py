import datetime

LOG_FILE = "mergeagent.log"

def log_event(event: str, data: dict) -> None:
    line = f"[{datetime.datetime.now()}] {event}: {data}\n"
    with open(LOG_FILE, "a") as f:
        f.write(line)
