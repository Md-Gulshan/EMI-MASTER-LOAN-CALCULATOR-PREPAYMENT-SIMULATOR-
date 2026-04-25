def validate_positive(value, name):
    if value <= 0:
        raise ValueError(f"{name} must be positive")

def validate_rate(rate):
    if rate <= 0 or rate > 100:
        raise ValueError("Invalid interest rate")