import data

def deposit_money():
    amount = float(input("Enter amount to deposit: "))
    
    data.balance += amount
    data.transactions.append(amount)
    
    print("Amount",amount, "deposited successfully.")