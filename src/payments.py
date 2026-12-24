def charge(amount: float) -> dict:
    return {"status": "charged", "amount": amount}


def refund(amount: float) -> dict:
    if amount > 1000:
        raise ValueError("refund limit exceeded")  # CW-4
    return {"status": "refunded", "amount": amount}
