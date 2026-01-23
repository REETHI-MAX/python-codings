account_balance = 10000
pin = 1234

entered_pin = int(input("Enter the PIN: "))

if entered_pin == pin:
    print("Welcome to Indian Bank!")
    print("1. Check balance")
    print("2. Withdraw money")
    print("3. Deposit money")

    choice = int(input("Enter your choice (1-3): "))

    if choice == 1:
        print("Your account balance is:", account_balance)

    elif choice == 2:
        withdraw_amount = int(input("Enter amount to withdraw: "))
        if withdraw_amount <= account_balance:
            account_balance -= withdraw_amount
            print("Please collect your cash.")
            print("Remaining balance is:", account_balance)
        else:
            print("Insufficient balance.")

    elif choice == 3:
        deposit_amount = int(input("Enter amount to deposit: "))
        account_balance += deposit_amount
        print("Deposit successful.")
        print("Updated balance is:", account_balance)

    else:
        print("Invalid choice.")

else:
    print("Incorrect PIN. Access denied.")
