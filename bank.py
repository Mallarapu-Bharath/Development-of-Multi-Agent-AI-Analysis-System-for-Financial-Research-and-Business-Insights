balance= 1000

while True:
    print("Welcome to the Bank")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        print(f"Your current balance is: ${balance}")
    elif choice == '2':
        deposit_amount = float(input("Enter amount to deposit: "))
        balance += deposit_amount
        print(f"${deposit_amount} deposited successfully.")
    elif choice == '3':
        withdraw_amount = float(input("Enter amount to withdraw: "))
        if withdraw_amount <= balance:
            balance -= withdraw_amount
            print(f"${withdraw_amount} withdrawn successfully.")
        else:
            print("Insufficient funds.")
    elif choice == '4':
        print("Thank you for banking with us!")
        break
    else:
        print("Invalid choice. Please try again.")