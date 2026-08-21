import json
import random
from pathlib import Path


class Bank:
    dataBase = "data.json"
    data = []

    def __init__(self):
        self.load_data()

    def load_data(self):
        try:
            if Path(Bank.dataBase).exists():
                with open(Bank.dataBase, "r") as f:
                    content = f.read().strip()
                    if content:
                        Bank.data = json.loads(content)
            else:
                with open(Bank.dataBase, "w") as f:
                    json.dump([], f)
        except Exception as e:
            print("Error loading data:", e)

    @staticmethod
    def update():
        with open(Bank.dataBase, "w") as f:
            json.dump(Bank.data, f, indent=4)

    def find_user(self, acc, pin):
        for user in Bank.data:
            if user["account_no"] == acc and user["pin"] == pin:
                return user
        return None

    def createAccount(self):
        while True:
            account_no = random.randint(1000000000, 9999999999)
            if not any(u["account_no"] == account_no for u in Bank.data):
                break

        name = input("Enter Name: ")
        age = int(input("Enter Age: "))
        email = input("Enter Email: ")

        if "@" not in email or "." not in email:
            print("Invalid email.")
            return

        pin = input("Enter 4-digit PIN: ")

        if age < 18:
            print("Age must be at least 18.")
            return

        if len(pin) != 4 or not pin.isdigit():
            print("PIN must be exactly 4 digits.")
            return

        info = {
            "name": name,
            "age": age,
            "email": email,
            "pin": int(pin),
            "account_no": account_no,
            "balance": 0
        }

        Bank.data.append(info)
        Bank.update()

        print("\nAccount Created Successfully")
        print(f"Account Number: {account_no}")

    def deposit(self):
        acc = int(input("Account Number: "))
        pin = int(input("PIN: "))

        user = self.find_user(acc, pin)

        if not user:
            print("Account not found.")
            return

        amount = float(input("Amount: "))

        if amount <= 0:
            print("Invalid amount.")
            return

        user["balance"] += amount
        Bank.update()

        print("Deposit Successful")
        print("Current Balance:", user["balance"])

    def withdraw(self):
        acc = int(input("Account Number: "))
        pin = int(input("PIN: "))

        user = self.find_user(acc, pin)

        if not user:
            print("Account not found.")
            return

        amount = float(input("Amount: "))

        if amount <= 0:
            print("Invalid amount.")
            return

        if user["balance"] < amount:
            print("Insufficient balance.")
            return

        user["balance"] -= amount
        Bank.update()

        print("Withdrawal Successful")
        print("Current Balance:", user["balance"])

    def detail(self):
        acc = int(input("Account Number: "))
        pin = int(input("PIN: "))

        user = self.find_user(acc, pin)

        if not user:
            print("Account not found.")
            return

        print("\n----- ACCOUNT DETAILS -----")
        for k, v in user.items():
            print(f"{k}: {v}")

    def updateDetail(self):
        acc = int(input("Account Number: "))
        pin = int(input("PIN: "))

        user = self.find_user(acc, pin)

        if not user:
            print("Account not found.")
            return

        name = input(f"New Name ({user['name']}): ").strip()
        email = input(f"New Email ({user['email']}): ").strip()
        new_pin = input("New PIN (Press Enter to skip): ").strip()

        if name:
            user["name"] = name

        if email:
            if "@" not in email or "." not in email:
                print("Invalid email.")
                return
            user["email"] = email

        if new_pin:
            if len(new_pin) != 4 or not new_pin.isdigit():
                print("PIN must be 4 digits.")
                return
            user["pin"] = int(new_pin)

        Bank.update()
        print("Account Updated Successfully.")

    def deleteAccount(self):
        acc = int(input("Account Number: "))
        pin = int(input("PIN: "))

        user = self.find_user(acc, pin)

        if not user:
            print("Account not found.")
            return

        Bank.data.remove(user)
        Bank.update()

        print("Account Deleted Successfully.")


def main():
    bank = Bank()

    while True:
        print("\n====== BANK MANAGEMENT SYSTEM ======")
        print("1. Create Account")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Account Details")
        print("5. Update Account")
        print("6. Delete Account")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            bank.createAccount()
        elif choice == "2":
            bank.deposit()
        elif choice == "3":
            bank.withdraw()
        elif choice == "4":
            bank.detail()
        elif choice == "5":
            bank.updateDetail()
        elif choice == "6":
            bank.deleteAccount()
        elif choice == "7":
            print("Thank you for using Bank Management System.")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()