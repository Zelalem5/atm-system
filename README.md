# ATM System

A Python-based ATM System developed as a practice project.

## Features

- Create a bank account
- Generate account numbers automatically
- Login using account number and PIN
- Three PIN attempts
- Check account balance
- Deposit money
- Withdraw money
- Transfer money between accounts
- View transaction history
- View account statement
- Change PIN
- Logout
- Save accounts using JSON
- Load accounts when the program starts
- Record transaction date and time
- Validate user input
- Handle invalid or corrupted account data

## ATM Menu

1. Check Balance
2. Deposit
3. Withdraw
4. View Transactions
5. Change PIN
6. Transfer Money
7. Account Statement
8. Logout

## Main Menu

1. Create Account
2. Login
3. Exit

## Technologies Used

- Python
- JSON
- datetime

## Data Storage

The program stores account data in:

`accounts.json`

This file is created automatically when the program runs.

For security reasons, `accounts.json` is excluded from GitHub using `.gitignore`.

## How to Run

Run the program with:

```bash
python atm.py

##Learning Objectives

This project was created to practice:
Python classes and objects
Functions
Lists
Dictionaries
Loops
Conditional statements
Input validation
Exception handling
JSON file handling
Object serialization
Working with dates and times
Modular program design

##Future Improvements

Possible future improvements include:
PIN hashing
Better transaction IDs
Account deletion
Account information update
Daily withdrawal limits
Transfer limits
Admin functionality
Better security
Database storage
Graphical user interface


Author

Zelalem