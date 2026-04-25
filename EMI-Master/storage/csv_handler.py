import csv

def save_loan(filename, loan):
    with open(filename, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([loan.principal, loan.rate, loan.tenure, loan.emi])

def load_loans(filename):
    loans = []
    try:
        with open(filename, "r") as f:
            reader = csv.reader(f)
            for row in reader:
                loans.append(row)
    except FileNotFoundError:
        print("No previous data found.")
    return loans