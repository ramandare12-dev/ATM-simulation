# ATM-simulation
# Multi-User ATM Simulation

A menu-driven, command-line ATM simulation built with Python. It allows multiple users to create individual accounts, log in with a username and a four-digit PIN, and perform basic banking operations. Account information and transaction history are stored locally in a JSON file so that data is available when the program is run again.

> **Project type:** Python console application  
> **Storage:** Local JSON file (`atm_users.json`)  
> **Database/API:** No database or external API is used

## Features

- **Create account:** Register with a unique username and a confirmed four-digit PIN.
- **Login:** Sign in using a username and PIN. The program allows up to three attempts.
- **Check balance:** View the current account balance.
- **Deposit:** Add a positive whole-number amount to the account.
- **Withdraw:** Withdraw a positive whole-number amount, provided the balance is sufficient.
- **Mini statement:** View the most recent five deposit and withdrawal transactions, including date/time and balance after each transaction.
- **Change PIN:** Verify the current PIN and set a new four-digit PIN.
- **Logout:** Return to the welcome menu.
- **Persistent storage:** Save account details and transactions in `atm_users.json`.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python 3.6+ | Application language (the code uses f-strings) |
| `json` (Python standard library) | Read and write account data |
| `os` (Python standard library) | Check whether the JSON data file exists |
| `datetime` (Python standard library) | Add date and time to transaction records |

The project uses Python dictionaries and lists for its in-memory data structures. It is procedural and does not define user-created classes.

## Project Structure

```text
ATM_Project/
├── atm.py                 # Main application
└── atm_users.json         # Created automatically when the program runs
```

`atm_users.json` is created in the working directory from which the program is launched. It stores all accounts, PINs, balances, and transaction records.

## Setup and Run

### 1. Install Python

Install Python 3.6 or later. Confirm that Python is available in your terminal:

```bash
python --version
```

On some systems, use:

```bash
python3 --version
```

### 2. Get the project

Place `atm.py` in a folder on your computer, or clone/download the project repository and open that folder in a terminal.

### 3. Run the application

```bash
python atm.py
```

If your system uses `python3`, run:

```bash
python3 atm.py
```

On the first run, the application initializes two demo accounts and creates `atm_users.json`:

| Username | PIN | Initial balance |
|---|---:|---:|
| `alice` | `1234` | 10000 |
| `bob` | `4321` | 5000 |

These are demonstration credentials only. Create a new account through the welcome menu to start with a zero balance.

## Environment Variables

No environment variables are required or read by the current application.

## API and Database Notes

- **API:** The application does not expose or call any HTTP/REST API. All interaction happens through terminal input and output.
- **Database:** No SQL or NoSQL database is configured. Account data is stored in the local `atm_users.json` file using Python's built-in JSON support.
- **Persistence:** The program loads the JSON data when it starts and saves account creation, deposits, withdrawals, and PIN changes to the file.
- **Data format:** Each username maps to an account object containing:
  - `pin`: four-digit PIN stored as text
  - `balance`: current balance as a whole number
  - `transactions`: list of transaction records
- **Transaction record:** Each record contains `time`, `type`, `amount`, and `balance` (the balance after the transaction).
- **Currency:** The program does not define a currency; balances and transaction amounts are represented as whole-number units.

## Application Flow

1. Start the program with `python atm.py`.
2. Choose **Login**, **Create Account**, or **Exit**.
3. After a successful login, use the ATM menu to check the balance, deposit, withdraw, view the mini statement, or change the PIN.
4. Choose **Logout** to return to the welcome menu.
5. Choose **Exit** from the welcome menu to close the application.

## Team Member Contributions

The supplied source code and low-level design document do not specify individual team members or their contributions. Replace the placeholders below with the actual names and work completed by each contributor before submitting the project.

| Team member | Contribution |
|---|---|
| `[Name 1]` | `[Describe the features or tasks personally implemented.]` |
| `[Name 2]` | `[Describe the features or tasks personally implemented.]` |
| `[Name 3]` | `[Describe the features or tasks personally implemented.]` |

If this was completed individually, replace the table with:

> **Individual project:** `[Your name]` — Designed and implemented the ATM console application, including account creation, login, balance management, deposits, withdrawals, transaction history, PIN changes, and JSON-based data persistence.

## Notes and Limitations

- This is an educational simulation, not a production banking system.
- PINs are stored as plain text in the JSON file; do not use real banking credentials.
- The application has no network access, graphical interface, or database integration.
- The demo accounts are initialized when the data file does not yet exist. Keep `atm_users.json` in a safe place if you want to preserve account data.
