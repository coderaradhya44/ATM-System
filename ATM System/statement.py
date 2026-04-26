import data

def show_statement():
    print("\nTransaction History:")
    
    if not data.transactions:
        print("No transactions yet.")
    else:
        for t in data.transactions:
            print(t)