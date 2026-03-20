from app.validator import validate_payment_input, validate_user


def test_validate_payment_input_valid():
    assert validate_payment_input(100.0, "USD") is True
    assert validate_payment_input(50.0, "EUR") is True


def test_validate_payment_input_invalid_amount():
    assert validate_payment_input(0, "USD") is False
    assert validate_payment_input(-10, "EUR") is False


def test_validate_payment_input_invalid_currency():
    assert validate_payment_input(100.0, "GBP") is False
    assert validate_payment_input(100.0, "BTC") is False


def test_validate_user_valid():
    assert validate_user("user1234") is True


def test_validate_user_invalid():
    assert validate_user("") is False
    assert validate_user("ab") is False
