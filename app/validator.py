def validate_payment_input(amount: float, currency: str) -> bool:
    if amount <= 0:
        return False
    if currency not in ["USD", "EUR"]:
        return False
    return True

def validate_user(user_id: str) -> bool:
    if not user_id:
        return False
    return len(user_id) > 3
