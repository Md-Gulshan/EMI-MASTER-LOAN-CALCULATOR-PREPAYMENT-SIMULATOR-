class Loan:
    def __init__(self, principal, rate, tenure):
        self.principal = principal
        self.rate = rate
        self.tenure = tenure  # months
        self.emi = self.compute_emi()

    def compute_emi(self):
        r = self.rate / (12 * 100)
        n = self.tenure
        p = self.principal

        emi = (p * r * (1 + r)**n) / ((1 + r)**n - 1)
        return emi

    def summary(self):
        total_payment = self.emi * self.tenure
        interest = total_payment - self.principal
        return (round(self.emi,2), round(interest,2))

    def display(self):
        emi, interest = self.summary()
        print(f"\nLoan: {self.principal}, Rate: {self.rate}%")
        print(f"Tenure: {self.tenure} months")
        print(f"EMI: {emi}")
        print(f"Total Interest: {interest}")