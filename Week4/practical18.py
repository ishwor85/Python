#ATM withdrawal
def withdraw(balance, amount):
    if amount <= 0:
        return "Invalid Amount"
    elif amount > balance:
        return "Insufficient Balance"
    else:
        remaining_balance = balance - amount
        return remaining_balance


balance = float(input("Enter your balance: "))
amount = float(input("Enter withdrawal amount: "))

print("Result:", withdraw(balance, amount))
    