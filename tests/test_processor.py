from app.processor import process_payment, calculate_fee


def test_process_payment():
    result = process_payment(100.0, "USD", "user123")
    assert result["status"] == "processed"
    assert result["amount"] == 100.0
    assert result["currency"] == "USD"
    assert result["user_id"] == "user123"


def test_calculate_fee():
    assert calculate_fee(100.0) == 2.0
    assert calculate_fee(50.0) == 1.0
