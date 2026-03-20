def process_payment(amount: float, currency: str, user_id: str) -> dict:
    return {
        "status": "processed",
        "amount": amount,
        "currency": currency,
        "user_id": user_id
    }

def calculate_fee(amount: float) -> float:
    # New tiered fee structure
    if amount < 100:
        return amount * 0.03
    return amount * 0.02
