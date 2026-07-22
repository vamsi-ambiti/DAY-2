'''initial_balance=5000
print("initial balance is:",initial_balance)
user=input("check balance")
if user=="yes":
    print("your current balance is:",initial_balance)
else:
    print("thank you for using our service")

if user=="deposite":
    amount=int(input("enter the amount to deposite:"))
    initial_balance+=amount
    print("your current balance is:",initial_balance)

if user=="withdraw":
    amount=int(input("enter the amount to withdraw:"))
    if amount>initial_balance:
        print("insufficient balance")
    else:
        initial_balance-=amount
        print("your current balance is:",initial_balance)

print("thank you for using our service")'''


initial_balance = 5000

while True:
    print("\n===== ATM MENU =====")
    print("1. Check Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ")

    if choice == "1":
        print("Your current balance is:", initial_balance)

    elif choice == "2":
        amount = int(input("Enter the amount to deposit: "))
        initial_balance += amount
        print("Amount deposited successfully.")
        print("Your current balance is:", initial_balance)

    elif choice == "3":
        amount = int(input("Enter the amount to withdraw: "))
        if amount > initial_balance:
            print("Insufficient balance.")
        else:
            initial_balance -= amount
            print("Amount withdrawn successfully.")
            print("Your current balance is:", initial_balance)

    elif choice == "4":
        print("Thank you for using our service.")
        break

    else:
        print("Invalid choice. Please select a valid option.")