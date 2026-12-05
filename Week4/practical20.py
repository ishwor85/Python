#mini banking
def deposit(balance, amount):
    if amount <= 0:
        return "Invalid Amount"
    else:
        balance = balance + amount
        return balance


def withdraw(balance, amount):
    if amount <= 0:
        return "Invalid Amount"
    elif amount > balance:
        return "Insufficient Balance"
    else:
        balance = balance - amount
        return balance


def check_balance(balance):
    return balance


balance = 5000

while True:
    print("\n===== MINI BANKING SYSTEM =====")
    print("1. Deposit Money")
    print("2. Withdraw Money")
    print("3. Check Balance")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        amount = float(input("Enter deposit amount: "))
        result = deposit(balance, amount)

        if isinstance(result, (int, float)):
            balance = result

        print("Result:", result)

    elif choice == 2:
        amount = float(input("Enter withdrawal amount: "))
        result = withdraw(balance, amount)

        if isinstance(result, (int, float)):
            balance = result

        print("Result:", result)

    elif choice == 3:
        print("Current Balance:", check_balance(balance))

    elif choice == 4:
        print("Thank you for using our banking system!")
        break

    else:
        print("Invalid Choice! Please try again.")