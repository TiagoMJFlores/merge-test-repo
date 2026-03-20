import datetime
from app.logger import log_event

def process_payment(amount: float, currency: str, user_id: str) -> dict:
    log_event("payment_started", {"amount": amount, "currency": currency})
    result = {
        "status": "processing",
        "amount": amount,
        "currency": currency,
        "user_id": user_id,
        "timestamp": datetime.datetime.now().isoformat()
    }
    log_event("payment_completed", result)
    return result

def calculate_fee(amount: float) -> float:
    # Flat fee for simplicity
    return 1.50
