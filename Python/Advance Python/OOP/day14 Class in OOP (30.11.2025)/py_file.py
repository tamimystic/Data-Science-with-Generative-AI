class AtmMachine:

    def __init__(self):
        self.pin = ""
        self.balance = 0

    def createPin(self):
        self.pin = input("Enter a new PIN: ")
        print("PIN created successfully.")

    def changePin(self):
        old_pin = input("Enter your old PIN: ")

        if old_pin == self.pin:
            new_pin = input("Enter your new PIN: ")
            self.pin = new_pin
            print("PIN updated successfully.")
        else:
            print("Incorrect old PIN!")

    def checkBalance(self):
        pin = input("Enter your PIN: ")
        if pin == self.pin:
            print("Your balance is:", self.balance)
        else:
            print("Incorrect PIN!")

    def withdraw(self):
        pin = input("Enter your PIN: ")

        if pin != self.pin:
            print("Incorrect PIN!")
            return

        amount = int(input("Enter withdraw amount: "))

        if amount > self.balance:
            print("Insufficient balance!")
        else:
            self.balance -= amount
            print("Withdraw successful! New balance:", self.balance)

    def menu(self):
        while True:
            user_input = input(
                """
                =========== ATM MACHINE ===========
                1. Create PIN
                2. Change PIN
                3. Check Balance
                4. Withdraw Money
                5. Exit
                Choose an option: """
                            )

            try:
                user_input = int(user_input)
            except:
                print("Invalid input. Try again!")
                continue

            if user_input == 1:
                self.createPin()
            elif user_input == 2:
                self.changePin()
            elif user_input == 3:
                self.checkBalance()
            elif user_input == 4:
                self.withdraw()
            elif user_input == 5:
                print("Thank you for using our ATM!")
                break
            else:
                print("Invalid option, please try again.")



if __name__ == "__main__":
    atm = AtmMachine()
    atm.menu()
