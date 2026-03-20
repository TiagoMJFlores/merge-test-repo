import datetime

def log_event(event: str, data: dict) -> None:
    print(f"[{datetime.datetime.now()}] {event}: {data}")
