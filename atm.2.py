# MULTI-USER ATM SIMULATION
# Features: Create Account, Login (username + PIN), Check Balance, Deposit,
#           Withdraw, Mini Statement, Change PIN, Logout
# Data is saved in a JSON file so accounts survive restarts.

import json
import os
from datetime import datetime

FILE_NAME = "atm_users.json"


# ---------- FILE HANDLING ----------
def load_users():
    """Load all accounts from the file (or create demo accounts the first time)."""
    if not os.path.exists(FILE_NAME):
        return {
            "alice": {"pin": "1234", "balance": 10000, "transactions": []},
            "bob": {"pin": "4321", "balance": 5000, "transactions": []},
        }
    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError):
        print("Could not read the data file. Starting with no accounts.")
        return {}


def save_users(users):
    with open(FILE_NAME, "w") as file:
        json.dump(users, file, indent=4)


# ---------- HELPER FUNCTIONS ----------
def get_amount(message):
    """Ask for an amount and make sure it is a positive whole number."""
    try:
        amount = int(input(message))
    except ValueError:
        print("Invalid input! Please enter numbers only.")
        return None
    if amount <= 0:
        print("Amount must be greater than 0.")
        return None
    return amount


def get_new_pin(message):
    """Ask for a PIN and make sure it is exactly 4 digits."""
    pin = input(message).strip()
    if len(pin) != 4 or not pin.isdigit():
        print("PIN must be exactly 4 digits.")
        return None
    return pin


def add_transaction(account, kind, amount):
    """Save a transaction (date/time, type, amount, balance after it)."""
    account["transactions"].append({
        "time": datetime.now().strftime("%d-%m-%Y %H:%M:%S"),
        "type": kind,
        "amount": amount,
        "balance": account["balance"],
    })


# ---------- CREATE ACCOUNT ----------
def create_account(users):
    print("\n\t=== Create New Account ===")
    username = input("Choose a username: ").strip().lower()

    if username == "":
        print("Username cannot be empty.")
        return
    if username in users:
        print("That username is already taken.")
        return

    pin = get_new_pin("Set a 4-digit PIN: ")
    if pin is None:
        return
    if input("Confirm PIN: ").strip() != pin:
        print("PINs do not match. Account not created.")
        return

    users[username] = {"pin": pin, "balance": 0, "transactions": []}
    save_users(users)
    print("Account created successfully! You can now log in.")


# ---------- LOGIN (3 attempts) ----------
def login(users):
    print("\n\t=== Login ===")
    for attempt in range(3):
        username = input("Username: ").strip().lower()
        pin = input("PIN: ").strip()

        if username in users and users[username]["pin"] == pin:
            print("Login successful! Welcome,", username.capitalize())
            return username

        print("Invalid username or PIN. Attempts left:", 2 - attempt)

    print("Too many wrong attempts. Returning to main menu.")
    return None


# ---------- ATM MENU FOR A LOGGED-IN USER ----------
def atm_menu(users, username):
    account = users[username]

    while True:
        print("\n\t=== ATM Menu (" + username.capitalize() + ") ===")
        print("1. Check Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Mini Statement")
        print("5. Change PIN")
        print("6. Logout")

        try:
            choice = int(input("Enter your choice: "))
        except ValueError:
            print("Please enter a number between 1 and 6.")
            continue

        if choice == 1:
            print("Your current balance is:", account["balance"])

        elif choice == 2:
            deposit = get_amount("How much money do you want to deposit? ")
            if deposit is not None:
                account["balance"] += deposit
                add_transaction(account, "Deposit", deposit)
                save_users(users)
                print("Deposit successful")

        elif choice == 3:
            withdraw = get_amount("How much money do you want to withdraw? ")
            if withdraw is not None:
                if withdraw <= account["balance"]:
                    account["balance"] -= withdraw
                    add_transaction(account, "Withdraw", withdraw)
                    save_users(users)
                    print("Withdraw successful")
                else:
                    print("Insufficient balance")

        elif choice == 4:
            print("\n\t=== Mini Statement (Last 5 Transactions) ===")
            if len(account["transactions"]) == 0:
                print("No transactions yet.")
            else:
                print(f"{'Date & Time':<22}{'Type':<10}{'Amount':>8}{'Balance':>10}")
                print("-" * 50)
                for t in account["transactions"][-5:]:
                    print(f"{t['time']:<22}{t['type']:<10}{t['amount']:>8}{t['balance']:>10}")
            print("Available balance:", account["balance"])

        elif choice == 5:
            old_pin = input("Enter current PIN: ").strip()
            if old_pin != account["pin"]:
                print("Wrong PIN.")
            else:
                new_pin = get_new_pin("Enter new 4-digit PIN: ")
                if new_pin is not None:
                    account["pin"] = new_pin
                    save_users(users)
                    print("PIN changed successfully")

        elif choice == 6:
            print("Logged out. Thank you for using ATM,", username.capitalize())
            break

        else:
            print("Please enter a valid choice...")


# ---------- MAIN PROGRAM ----------
def main():
    users = load_users()
    save_users(users)       # creates the file on the first run

    while True:
        print("\n\t=== Welcome to the ATM ===")
        print("1. Login")
        print("2. Create Account")
        print("3. Exit")

        try:
            choice = int(input("Enter your choice: "))
        except ValueError:
            print("Please enter a number between 1 and 3.")
            continue

        if choice == 1:
            username = login(users)
            if username is not None:
                atm_menu(users, username)
        elif choice == 2:
            create_account(users)
        elif choice == 3:
            print("Thank You!")
            break
        else:
            print("Please enter a valid choice...")


if __name__ == "__main__":
    main()