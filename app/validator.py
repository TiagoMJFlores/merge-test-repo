from app.logger import log_event

def validate_payment_input(amount: float, currency: str) -> bool:
    if amount <= 0:
<<<<<<< HEAD
        raise ValueError(f"Invalid amount: {amount}. Must be greater than 0.")
    supported = ["USD", "EUR", "GBP"]
    if currency not in supported:
        raise ValueError(f"Unsupported currency: {currency}. Supported: {supported}")
    return True

def validate_user(user_id: str) -> bool:
    if not user_id:
        raise ValueError("user_id cannot be empty")
    if len(user_id) < 5:
        raise ValueError(f"user_id too short: {user_id}")
=======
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
>>>>>>> feature/async-processing
    return True
