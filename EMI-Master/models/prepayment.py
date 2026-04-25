class Prepayment:
    def __init__(self, loan, extra):
        self.loan = loan
        self.extra = extra

    def simulate(self):
        p = self.loan.principal
        r = self.loan.rate / (12 * 100)
        emi = self.loan.emi

        month = 0

        while p > 0:
            interest = p * r
            principal_paid = (emi + self.extra) - interest
            p -= principal_paid
            month += 1

        return month