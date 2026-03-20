def process_payment(amount: float, currency: str, user_id: str) -> dict:
    return {
        "status": "processed",
        "amount": amount,
        "currency": currency,
        "user_id": user_id
    }

def calculate_fee(amount: float) -> float:
    return amount * 0.02
