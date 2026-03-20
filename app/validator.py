def validate_payment_input(amount: float, currency: str) -> bool:
    if amount <= 0:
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
    return True
