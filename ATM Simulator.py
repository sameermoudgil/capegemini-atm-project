balance = 1000

transactions = []

def display_balance():
    print("Your balance is:", balance)

def deposit_money():
    global balance
    amount = int(input("Enter amount to deposit: "))
    
    balance = balance + amount
    transactions.append("Deposited " + str(amount))
    
    print("Money deposited successfully.")

def withdraw_money():
    global balance
    amount = int(input("Enter amount to withdraw: "))
    
    if amount > balance:
        print("Not enough balance.")
    else:
        balance = balance - amount
        transactions.append("Withdrew " + str(amount))
        
        print("Money withdrawn successfully.")
def show_statement():
    print("\nTransaction History:")
    
    if len(transactions) == 0:
        print("No transactions yet.")
    else:
        for t in transactions:
            print(t)
while True:
    print("\nATM MENU")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Transaction Statement")
    print("5. Exit")
    
    choice = input("Enter your choice: ")
    
    if choice == "1":
        display_balance()
    elif choice == "2":
        deposit_money()
    elif choice == "3":
        withdraw_money()
    elif choice == "4":
        show_statement()
    elif choice == "5":
        print("Thank you for using ATM.")
        break
    else:
        print("Invalid choice. Try again.")