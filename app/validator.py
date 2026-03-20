from app.logger import log_event

def validate_payment_input(amount: float, currency: str) -> bool:
    if amount <= 0:
        log_event("validation_failed", {"reason": "invalid_amount", "amount": amount})
        return False
    if currency not in ["USD", "EUR", "BTC"]:
        log_event("validation_failed", {"reason": "invalid_currency", "currency": currency})
        return False
    return True

def validate_user(user_id: str) -> bool:
    if not user_id or len(user_id) <= 3:
        log_event("validation_failed", {"reason": "invalid_user_id", "user_id": user_id})
        return False
    return True
