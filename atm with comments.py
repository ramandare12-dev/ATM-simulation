# MULTI-USER ATM SIMULATION
# Features: Create Account, Login (username + PIN), Check Balance, Deposit,
#           Withdraw, Mini Statement, Change PIN, Logout
# Data is saved in a JSON file so accounts survive restarts.

import json                                                     # load the json module (save/read data)
import os                                                       # load the os module (check if a file exists)
from datetime import datetime                                   # get current date and time

FILE_NAME = "atm_users.json"                                    # name of the file that stores all accounts


# ---------- FILE HANDLING ----------
def load_users():                                               # reads all accounts from the file
    """Load all accounts from the file (or create demo accounts the first time)."""  # docstring: what the function does
    if not os.path.exists(FILE_NAME):                           # True only on the first run (file not created yet)
        return {                                                # return the starting (demo) accounts
            "alice": {"pin": "1234", "balance": 10000, "transactions": []},  # username -> pin, balance, transactions
            "bob": {"pin": "4321", "balance": 5000, "transactions": []},  # second demo account
        }                                                       # end of the dictionary
    try:                                                        # try reading the existing file
        with open(FILE_NAME, "r") as file:                      # open for reading (closes automatically)
            return json.load(file)                              # convert JSON text to a dictionary and return it
    except (json.JSONDecodeError, OSError):                     # file is empty, damaged or cannot be opened
        print("Could not read the data file. Starting with no accounts.")  # warn the user
        return {}                                               # start with no accounts


def save_users(users):                                          # writes all accounts to the file
    with open(FILE_NAME, "w") as file:                          # open for writing (replaces old content)
        json.dump(users, file, indent=4)                        # write dictionary as readable JSON (4-space indent)


# ---------- HELPER FUNCTIONS ----------
def get_amount(message):                                        # asks for an amount; message = question to show
    """Ask for an amount and make sure it is a positive whole number."""  # docstring
    try:                                                        # try converting the input to a number
        amount = int(input(message))                            # read text and convert it to a whole number
    except ValueError:                                          # input was not a whole number
        print("Invalid input! Please enter numbers only.")      # tell the user to type numbers only
        return None                                             # None means "invalid input"
    if amount <= 0:                                             # zero or negative amounts are not allowed
        print("Amount must be greater than 0.")                 # tell the user the rule
        return None                                             # None means "invalid amount"
    return amount                                               # valid positive amount goes back to the caller


def get_new_pin(message):                                       # asks for a PIN and checks its format
    """Ask for a PIN and make sure it is exactly 4 digits."""   # docstring
    pin = input(message).strip()                                # read PIN as text and remove extra spaces
    if len(pin) != 4 or not pin.isdigit():                      # invalid if not 4 characters or not all digits
        print("PIN must be exactly 4 digits.")                  # tell the user the rule
        return None                                             # None means "invalid PIN"
    return pin                                                  # valid PIN goes back to the caller


def add_transaction(account, kind, amount):                     # records one transaction for an account
    """Save a transaction (date/time, type, amount, balance after it)."""  # docstring
    account["transactions"].append({                            # add a new transaction (dictionary) to the list
        "time": datetime.now().strftime("%d-%m-%Y %H:%M:%S"),   # current date and time as text
        "type": kind,                                           # "Deposit" or "Withdraw"
        "amount": amount,                                       # money involved
        "balance": account["balance"],                          # balance after this transaction
    })                                                          # end of dictionary and of append()


# ---------- CREATE ACCOUNT ----------
def create_account(users):                                      # registers a new user
    print("\n\t=== Create New Account ===")                     # heading (\n = new line, \t = tab)
    username = input("Choose a username: ").strip().lower()     # read username, trim spaces, make lowercase

    if username == "":                                          # nothing was typed
        print("Username cannot be empty.")                      # error message
        return                                                  # stop: no account created
    if username in users:                                       # username already exists as a key
        print("That username is already taken.")                # error message
        return                                                  # stop: no account created

    pin = get_new_pin("Set a 4-digit PIN: ")                    # ask for a PIN (valid PIN or None)
    if pin is None:                                             # PIN was invalid
        return                                                  # stop: no account created
    if input("Confirm PIN: ").strip() != pin:                   # ask again; the two PINs must match
        print("PINs do not match. Account not created.")        # error message
        return                                                  # stop: no account created

    users[username] = {"pin": pin, "balance": 0, "transactions": []}  # add the new account: balance 0, no transactions
    save_users(users)                                           # save to the file immediately
    print("Account created successfully! You can now log in.")  # success message


# ---------- LOGIN (3 attempts) ----------
def login(users):                                               # checks username and PIN
    print("\n\t=== Login ===")                                  # heading
    for attempt in range(3):                                    # allow 3 attempts (0, 1, 2)
        username = input("Username: ").strip().lower()          # read username, trim spaces, make lowercase
        pin = input("PIN: ").strip()                            # read PIN and trim spaces

        if username in users and users[username]["pin"] == pin:  # user exists AND stored PIN matches typed PIN
            print("Login successful! Welcome,", username.capitalize())  # welcome message (name capitalised)
            return username                                     # login OK: send username back, loop ends

        print("Invalid username or PIN. Attempts left:", 2 - attempt)  # failed attempt: show attempts left

    print("Too many wrong attempts. Returning to main menu.")   # all 3 attempts were used
    return None                                                 # None means "login failed"


# ---------- ATM MENU FOR A LOGGED-IN USER ----------
def atm_menu(users, username):                                  # menu for one logged-in user
    account = users[username]                                   # this user's account (same data as inside users)

    while True:                                                 # repeat the menu until Logout
        print("\n\t=== ATM Menu (" + username.capitalize() + ") ===")  # heading with the user's name
        print("1. Check Balance")                               # menu option 1
        print("2. Deposit")                                     # menu option 2
        print("3. Withdraw")                                    # menu option 3
        print("4. Mini Statement")                              # menu option 4
        print("5. Change PIN")                                  # menu option 5
        print("6. Logout")                                      # menu option 6

        try:                                                    # try reading the choice
            choice = int(input("Enter your choice: "))          # convert input to a number
        except ValueError:                                      # input was not a number
            print("Please enter a number between 1 and 6.")     # ask for valid input
            continue                                            # go back to the top of the loop

        if choice == 1:                                         # option 1: check balance
            print("Your current balance is:", account["balance"])  # show the balance

        elif choice == 2:                                       # option 2: deposit
            deposit = get_amount("How much money do you want to deposit? ")  # ask for amount (None if invalid)
            if deposit is not None:                             # continue only for a valid amount
                account["balance"] += deposit                   # add the money to the balance
                add_transaction(account, "Deposit", deposit)    # record it for the mini statement
                save_users(users)                               # save changes to the file
                print("Deposit successful")                     # confirm to the user

        elif choice == 3:                                       # option 3: withdraw
            withdraw = get_amount("How much money do you want to withdraw? ")  # ask for amount (None if invalid)
            if withdraw is not None:                            # continue only for a valid amount
                if withdraw <= account["balance"]:              # enough money? (stops negative balance)
                    account["balance"] -= withdraw              # subtract the money from the balance
                    add_transaction(account, "Withdraw", withdraw)  # record it for the mini statement
                    save_users(users)                           # save changes to the file
                    print("Withdraw successful")                # confirm to the user
                else:                                           # amount is more than the balance
                    print("Insufficient balance")               # error message; balance stays unchanged

        elif choice == 4:                                       # option 4: mini statement
            print("\n\t=== Mini Statement (Last 5 Transactions) ===")  # heading
            if len(account["transactions"]) == 0:               # no transactions yet?
                print("No transactions yet.")                   # friendly message
            else:                                               # at least one transaction exists
                print(f"{'Date & Time':<22}{'Type':<10}{'Amount':>8}{'Balance':>10}")  # column titles (<22 = left-align, >8 = right-align)
                print("-" * 50)                                 # separator line of 50 dashes
                for t in account["transactions"][-5:]:          # loop over the last 5 transactions ([-5:] = slice)
                    print(f"{t['time']:<22}{t['type']:<10}{t['amount']:>8}{t['balance']:>10}")  # print one row with the same column widths
            print("Available balance:", account["balance"])     # show the current balance

        elif choice == 5:                                       # option 5: change PIN
            old_pin = input("Enter current PIN: ").strip()      # ask for the current PIN (security check)
            if old_pin != account["pin"]:                       # current PIN is wrong
                print("Wrong PIN.")                             # error message
            else:                                               # current PIN is correct
                new_pin = get_new_pin("Enter new 4-digit PIN: ")  # ask for the new PIN (validated)
                if new_pin is not None:                         # new PIN is valid
                    account["pin"] = new_pin                    # store the new PIN
                    save_users(users)                           # save changes to the file
                    print("PIN changed successfully")           # confirm to the user

        elif choice == 6:                                       # option 6: logout
            print("Logged out. Thank you for using ATM,", username.capitalize())  # goodbye message
            break                                               # leave the menu loop, back to the main menu

        else:                                                   # any other number
            print("Please enter a valid choice...")             # invalid option message


# ---------- MAIN PROGRAM ----------
def main():                                                     # controls the whole program
    users = load_users()                                        # load all accounts
    save_users(users)                                           # save now: creates the file on the first run

    while True:                                                 # repeat the welcome menu until Exit
        print("\n\t=== Welcome to the ATM ===")                 # heading
        print("1. Login")                                       # menu option 1
        print("2. Create Account")                              # menu option 2
        print("3. Exit")                                        # menu option 3

        try:                                                    # try reading the choice
            choice = int(input("Enter your choice: "))          # convert input to a number
        except ValueError:                                      # input was not a number
            print("Please enter a number between 1 and 3.")     # ask for valid input
            continue                                            # go back to the top of the loop

        if choice == 1:                                         # option 1: login
            username = login(users)                             # returns the username, or None if login failed
            if username is not None:                            # login was successful
                atm_menu(users, username)                       # open the ATM menu until the user logs out
        elif choice == 2:                                       # option 2: create account
            create_account(users)                               # register a new user
        elif choice == 3:                                       # option 3: exit
            print("Goodbye!")                                   # farewell message
            break                                               # end the main loop: program finishes
        else:                                                   # any other number
            print("Please enter a valid choice...")             # invalid option message


main()                                                          # start the program