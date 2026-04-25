from models.loan import Loan
from models.prepayment import Prepayment
from utils.validators import validate_positive, validate_rate
from storage.csv_handler import save_loan, load_loans
from analysis.amortization import generate_schedule
from visual.charts import plot_balance

def main():
    loans = []

    while True:
        print("\n==== EMI MASTER ====")
        print("1. New Loan")
        print("2. View Saved Loans")
        print("3. Prepayment Simulation")
        print("4. Show Graph")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            try:
                p = float(input("Loan amount: "))
                r = float(input("Interest rate: "))
                t = int(input("Tenure (months): "))

                validate_positive(p, "Amount")
                validate_rate(r)

                loan = Loan(p, r, t)
                loan.display()

                loans.append(loan)
                save_loan("loans.csv", loan)

            except Exception as e:
                print("Error:", e)

        elif choice == "2":
            data = load_loans("loans.csv")
            for row in data:
                print(row)

        elif choice == "3":
            if not loans:
                print("No loan available")
                continue

            extra = float(input("Extra monthly payment: "))
            pre = Prepayment(loans[-1], extra)
            months = pre.simulate()

            print("Loan closes in:", months, "months")

        elif choice == "4":
            if not loans:
                print("No loan available")
                continue

            schedule = generate_schedule(loans[-1])
            plot_balance(schedule)

        elif choice == "5":
            break

        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()