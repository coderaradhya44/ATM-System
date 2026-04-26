import data

def withdraw_money():
    amount = float(input("Enter amount to withdraw: "))
    
    if amount > data.balance:
        print("Insufficient balance!")
    else:
        data.balance -= amount
        data.transactions.append(f"Withdrawn: {amount}")
        print("Please collect your cash.")