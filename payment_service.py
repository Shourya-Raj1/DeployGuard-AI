def process_payment(amount):

    timeout = 5
    retry = 3

    return {
        "amount": amount,
        "timeout": timeout,
        "retry": retry,
        "status": "simulated"
    }