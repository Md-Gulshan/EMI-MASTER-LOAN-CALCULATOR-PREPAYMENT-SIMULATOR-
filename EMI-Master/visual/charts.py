import matplotlib.pyplot as plt

def plot_balance(schedule):
    months = [row[0] for row in schedule]
    balances = [row[3] for row in schedule]

    plt.plot(months, balances)
    plt.xlabel("Months")
    plt.ylabel("Balance")
    plt.title("Loan Balance Over Time")
    plt.show()