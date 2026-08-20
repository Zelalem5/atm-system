import json
from datetime import datetime
class Account:
    def __init__(self, account_number, name, pin, balance=0):
        self.account_number = account_number
        self.name = name
        self.pin = pin
        self.balance = balance
        self.transactions = []

    def to_dict(self):
        return {
            "account_number": self.account_number,
            "name": self.name,
            "pin": self.pin,
            "balance": self.balance,
            "transactions": self.transactions
        }

    @classmethod
    def from_dict(cls, data):
        if not isinstance(data, dict):
            raise TypeError("Account data must be a dictionary.")

        account_number = data.get("account_number")
        name = data.get("name")
        pin = data.get("pin")
        balance = data.get("balance", 0)

        if not isinstance(account_number, int):
            raise ValueError("Invalid account number.")

        if not isinstance(name, str) or not name.strip():
            raise ValueError("Invalid account name.")

        if not isinstance(pin, str) or len(pin) != 4 or not pin.isdigit():
            raise ValueError("Invalid PIN.")

        if not isinstance(balance, (int, float)):
            raise ValueError("Invalid balance.")

        if balance < 0:
            raise ValueError("Balance cannot be negative.")

        account = cls(
            account_number,
            name,
            pin,
            balance
        )

        transactions = data.get("transactions", [])

        if not isinstance(transactions, list):
            raise ValueError("Invalid transactions.")

        account.transactions = transactions

        return account
        
accounts = []

#====== Save Account ===================
def save_accounts():
    data = []

    for account in accounts:
        data.append(account.to_dict())

    try:
        with open("accounts.json", "w") as file:
            json.dump(data, file, indent=4)

    except OSError:
        print("Error: Could not save accounts.")
        
#===== Load Account ====================
def load_accounts():
    try:
        with open("accounts.json", "r") as file:
            data = json.load(file)

        if not isinstance(data, list):
            print("Error: Invalid accounts data.")
            return

        accounts.clear()

        for account_data in data:

            if not isinstance(account_data, dict):
                print("Warning: Invalid account skipped.")
                continue

            try:
                account = Account.from_dict(account_data)

                # Make sure transactions is a list
                if not isinstance(account.transactions, list):
                    account.transactions = []

                # Convert old string transactions
                converted_transactions = []

                for transaction in account.transactions:

                    if isinstance(transaction, dict):
                        converted_transactions.append(transaction)

                    elif isinstance(transaction, str):
                        converted_transactions.append(
                            {
                                "date": "Unknown",
                                "type": "OLD",
                                "amount": 0,
                                "description": transaction
                            }
                        )

                account.transactions = converted_transactions

                accounts.append(account)

            except (KeyError, TypeError, ValueError):
                print("Warning: Invalid account skipped.")

        print(
            f"{len(accounts)} account(s) loaded successfully."
        )

    except FileNotFoundError:
        print(
            "No accounts file found. "
            "Starting with an empty system."
        )

    except json.JSONDecodeError:
        print(
            "Error: accounts.json contains invalid JSON."
        )

    except OSError:
        print(
            "Error: Could not read accounts.json."
        )
        
#===== get_next_account_number =========
def get_next_account_number():
    if not accounts:
        return 1001

    highest_number = max(
        account.account_number for account in accounts
    )

    return highest_number + 1
    
#====== create_account =================
def create_account():
    while True:
        name = input("  Enter your name: ").strip()

        if name:
            break

        print("  Name cannot be empty.")

    while True:
        pin = input("  Enter your 4-digit PIN: ").strip()

        if len(pin) != 4 or not pin.isdigit():
            print("  PIN must be exactly 4 digits.")
            continue

        confirm_pin = input("  Confirm your PIN: ").strip()

        if pin != confirm_pin:
            print("  PINs do not match.")
            continue

        break

    account_number = get_next_account_number()

    account = Account(account_number, name, pin)

    accounts.append(account)

    save_accounts()
    
    print("  Account created successfully!")
    print("  Your account number is:", account_number)
    
    
#====== Find Account ==================
def find_account(account_number):
    for account in accounts:
        if account.account_number == account_number:
            return account

    return None
#====== Login ==========================
def login():
    while True:
        account_number = input("Enter your account number: ").strip()

        if account_number.isdigit():
            account_number = int(account_number)
            break

        print("Account number must contain numbers only.")

    account = find_account(account_number)

    if account is None:
        print("Account not found.")
        return None

    for attempt in range(3):
        pin = input("Enter your PIN: ").strip()

        if pin == account.pin:
            print("Login successful!")
            print("Welcome,", account.name)
            return account

        remaining = 2 - attempt

        if remaining > 0:
            print("Incorrect PIN.")
            print("Attempts remaining:", remaining)
        else:
            print("Too many incorrect attempts.")
            return None
 
   
#===== deposit =========================
def deposit(account):
    while True:
        amount = input("Enter deposit amount: ").strip()

        try:
            amount = float(amount)

            if amount <= 0:
                print("Amount must be greater than 0.")
                continue

            break

        except ValueError:
            print("Invalid amount. Please enter numbers only.")

    account.balance += amount

    transaction = {
        "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "type": "DEPOSIT",
        "amount": amount,
        "description": "Cash deposit"
    }

    account.transactions.append(transaction)

    save_accounts()

    print("\nDeposit successful!")
    print("Amount deposited:", f"{amount:.2f}")
    print("New balance:", f"{account.balance:.2f}")
    
#===== withdraw ========================
def withdraw(account):
    while True:
        amount = input("Enter withdrawal amount: ").strip()

        try:
            amount = float(amount)

            if amount <= 0:
                print("Amount must be greater than 0.")
                continue

            if amount > account.balance:
                print("Insufficient balance.")
                print(
                    "Available balance:",
                    f"{account.balance:.2f}"
                )
                continue

            break

        except ValueError:
            print("Invalid amount. Please enter numbers only.")

    account.balance -= amount

    transaction = {
        "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "type": "WITHDRAW",
        "amount": amount,
        "description": "Cash withdrawal"
    }

    account.transactions.append(transaction)

    save_accounts()

    print("\nWithdrawal successful!")
    print("Amount withdrawn:", f"{amount:.2f}")
    print("New balance:", f"{account.balance:.2f}")
    
    
#===== check_balance ===================
def check_balance(account):
    print("\n" + "=" * 40)
    print("              ACCOUNT BALANCE")
    print("=" * 40)

    print("Account Number :", account.account_number)
    print("Account Name   :", account.name)
    print("Current Balance:", f"{account.balance:.2f}")

    print("-" * 40)
    print("Checked at     :", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    print("=" * 40)
    
    
#====== view_transactions ==============
def view_transactions(account):
    print("\n" + "=" * 60)
    print("                    TRANSACTION HISTORY")
    print("=" * 60)

    print("Account Number :", account.account_number)
    print("Account Name   :", account.name)
    print("-" * 60)

    if not account.transactions:
        print("No transactions found.")
        print("=" * 60)
        return

    for number, transaction in enumerate(
        account.transactions, start=1
    ):
        print(f"\nTransaction {number}")
        print("-" * 60)

        # New transaction format
        if isinstance(transaction, dict):
            print("Date        :", transaction.get("date", "Unknown"))
            print("Type        :", transaction.get("type", "Unknown"))
            print(
                "Amount      :",
                f"{transaction.get('amount', 0):.2f}"
            )
            print(
                "Description :",
                transaction.get("description", "No description")
            )

        # Old transaction format
        else:
            print(transaction)

    print("\n" + "=" * 60)
    
#====== change_pin =====================
def change_pin(account):
    current_pin = input("Enter your current PIN: ").strip()

    if current_pin != account.pin:
        print("Incorrect current PIN.")
        return

    while True:
        new_pin = input("Enter your new 4-digit PIN: ").strip()

        if len(new_pin) != 4 or not new_pin.isdigit():
            print("PIN must be exactly 4 digits.")
            continue

        if new_pin == account.pin:
            print("New PIN must be different from your current PIN.")
            continue

        confirm_pin = input("Confirm your new PIN: ").strip()

        if new_pin != confirm_pin:
            print("PINs do not match.")
            continue

        break

    account.pin = new_pin
    
    save_accounts()
    
    print("PIN changed successfully!")
    
#====== logout =========================
def logout():
    print("\n" + "-" * 40)
    print("  You have been logged out successfully.")
    print("  Thank you for using our ATM.")
    print("-" * 40)

#===== transfer_money ==================
def transfer_money(account):

    # Get recipient account number
    while True:
        recipient_number = input(
            "Enter recipient account number: "
        ).strip()

        if recipient_number.isdigit():
            recipient_number = int(recipient_number)
            break

        print("Account number must contain numbers only.")

    # Find recipient
    recipient = find_account(recipient_number)

    if recipient is None:
        print("Recipient account not found.")
        return

    # Prevent transfer to yourself
    if recipient.account_number == account.account_number:
        print("You cannot transfer money to your own account.")
        return

    # Get transfer amount
    while True:
        amount = input("Enter transfer amount: ").strip()

        try:
            amount = float(amount)

            if amount <= 0:
                print("Amount must be greater than 0.")
                continue

            if amount > account.balance:
                print("Insufficient balance.")
                print(
                    "Available balance:",
                    f"{account.balance:.2f}"
                )
                continue

            break

        except ValueError:
            print("Invalid amount. Please enter numbers only.")

    # Show transfer details
    print("\n" + "=" * 40)
    print("             TRANSFER DETAILS")
    print("=" * 40)
    print("From account :", account.account_number)
    print("To account   :", recipient.account_number)
    print("Recipient    :", recipient.name)
    print("Amount       :", f"{amount:.2f}")
    print("=" * 40)

    # Confirm transfer
    while True:
        confirm = input(
            "Confirm transfer? (y/n): "
        ).strip().lower()

        if confirm == "y":
            break

        elif confirm == "n":
            print("Transfer cancelled.")
            return

        else:
            print("Please enter y or n.")

    # Update balances
    account.balance -= amount
    recipient.balance += amount

    # Sender transaction
    sender_transaction = {
        "date": datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        ),
        "type": "TRANSFER",
        "amount": amount,
        "description": (
            f"Transferred to account "
            f"{recipient.account_number}"
        )
    }

    # Recipient transaction
    recipient_transaction = {
        "date": datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        ),
        "type": "RECEIVED",
        "amount": amount,
        "description": (
            f"Received from account "
            f"{account.account_number}"
        )
    }

    # Add transactions
    account.transactions.append(sender_transaction)
    recipient.transactions.append(recipient_transaction)

    # Save changes
    save_accounts()

    # Display result
    print("\n" + "=" * 40)
    print("          TRANSFER SUCCESSFUL!")
    print("=" * 40)
    print("Recipient      :", recipient.name)
    print("Account Number :", recipient.account_number)
    print("Amount         :", f"{amount:.2f}")
    print("Your Balance   :", f"{account.balance:.2f}")
    print("=" * 40)
 
#====== account_statement ==============
def account_statement(account):
    total_deposits = 0
    total_withdrawals = 0
    total_transfers = 0
    total_received = 0

    for transaction in account.transactions:

        # Skip old string transactions
        if not isinstance(transaction, dict):
            continue

        transaction_type = transaction.get("type")
        amount = transaction.get("amount", 0)

        if transaction_type == "DEPOSIT":
            total_deposits += amount

        elif transaction_type == "WITHDRAW":
            total_withdrawals += amount

        elif transaction_type == "TRANSFER":
            total_transfers += amount

        elif transaction_type == "RECEIVED":
            total_received += amount

    print("\n" + "=" * 50)
    print("              ACCOUNT STATEMENT")
    print("=" * 50)

    print("Account Number :", account.account_number)
    print("Account Name   :", account.name)

    print("-" * 50)

    print("Total Deposits    :", f"{total_deposits:.2f}")
    print("Total Withdrawals :", f"{total_withdrawals:.2f}")
    print("Total Transferred :", f"{total_transfers:.2f}")
    print("Total Received    :", f"{total_received:.2f}")

    print("-" * 50)

    print("Current Balance   :", f"{account.balance:.2f}")

    print("=" * 50)
 

#====== Menu ========================== 
def atm_menu(account):
    while True:
        print("\n" + "=" * 40)
        print("              ATM MENU")
        print("=" * 40)
        print(" Welcome,", account.name)
        print(" Account:", account.account_number)
        print("-" * 40)
        print("    1. Check Balance")
        print("    2. Deposit")
        print("    3. Withdraw")
        print("    4. View Transactions")
        print("    5. Change PIN")
        print("    6. Transfer Money")
        print("    7. Account Statement")
        print("    8. Logout")
        print("=" * 40)

        choice = input("  Enter your choice: ").strip()

        if choice == "1":
            check_balance(account)

        elif choice == "2":
            deposit(account)

        elif choice == "3":
            withdraw(account)

        elif choice == "4":
            view_transactions(account)

        elif choice == "5":
            change_pin(account)
          
        elif choice == "6":
            transfer_money(account)
           
        elif choice == "7":
           account_statement(account)
          
        elif choice == "8":
            logout()
            break

        else:
            print("Invalid choice. Please select 1-8.")
            
            
#Main Menu
def main():
# Load saved accounts when the program starts
    load_accounts()

    while True:
        print("\n" + "=" * 40)
        print("          ATM SYSTEM")
        print("=" * 40)
        print("1. Create Account")
        print("2. Login")
        print("3. Exit")
        print("=" * 40)

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            create_account()

        elif choice == "2":
            account = login()

            if account is not None:
                atm_menu(account)

        elif choice == "3":
            save_accounts()
            print("\nThank you for using the ATM.")
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please select 1-3.")
main()


