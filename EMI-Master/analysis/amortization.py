def generate_schedule(loan):
    balance = loan.principal
    r = loan.rate / (12 * 100)
    emi = loan.emi

    schedule = []

    for month in range(1, loan.tenure + 1):
        interest = balance * r
        principal = emi - interest
        balance -= principal

        if balance < 0:
            balance = 0

        schedule.append((month, principal, interest, balance))

    return schedule