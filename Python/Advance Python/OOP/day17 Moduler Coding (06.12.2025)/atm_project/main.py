import sys, os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from core import auth
from core import transactions

output=auth.login("1111","1234")
print(output)


def main():
    print("=== WELCOME TO PYTHON BANK ===")
    # 1. Authentication Phase
    card = input("Enter Card Number (try 1111): ")
    pin = input("Enter PIN (try 1234): ")

    if auth.login(card, pin):
        print(f"\nLogin Successful! Welcome, User {card}.")

        while True:
            print("\n1. Check Balance")
            print("2. Withdraw Money")
            print("3. Exit")

            choice = input("Choose an option: ")

            if choice == "1":
                bal = transactions.check_balance(card)
                print(f"Your Balance: ${bal}")

            elif choice == "2":
                amount = float(input("Amount to withdraw: "))
                new_bal = transactions.withdraw(card, amount)
                if new_bal is not None:
                    print(f"Please take your cash. New Balance: ${new_bal}")
            
            elif choice == "3":
                print("Thank you for using Python Bank.")
                break

            else:
                print("Invalid option.")
    
    else:
        print("\nLogin Failed. Wrong Card or PIN.")



if __name__ == "__main__":
    main()


