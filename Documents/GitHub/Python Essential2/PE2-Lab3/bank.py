"""
Create a class BankAccount in a file (e.g., bank.py) that includes:

Attributes:
account_number
owner
balance
Initializer:
__init__(self, account_number, owner, balance=0) that sets the initial values.
Methods:
deposit(self, amount): Adds the given amount to balance. Allow only positive amounts; if a non-positive amount is passed, raise a ValueError with an appropriate message.
withdraw(self, amount): Subtracts the given amount from balance if sufficient funds exist. If the withdrawal amount is greater than the current balance, raise a ValueError (or your custom exception, if you choose to implement Task 3) indicating insufficient funds. Otherwise, deduct the amount and return the new balance.
__str__(self): Returns a string representation of the account (e.g., "Account 12345 – Owner: Alice, Balance: $500").
Write test code (either within a main section in bank.py or in a separate test file) to:

Create an instance of BankAccount.
Demonstrate a successful deposit and withdrawal.
Attempt a withdrawal that exceeds the balance to trigger and catch the exception, printing an error message.

(Optional) Define a custom exception class InsufficientFundsError in your module:
The class should inherit from Python’s built-in Exception class.
Modify the withdraw method in BankAccount so that when a withdrawal amount exceeds the balance, it raises InsufficientFundsError (instead of ValueError).
Update your test code to catch InsufficientFundsError specifically and print an appropriate error message (e.g., “Insufficient funds: cannot withdraw $X from account Y”).
"""
class InsufficientFundsError(Exception):
    pass

class BankAccount:
    def __init__(self, account_number, owner, balance=0):
        self.account_number = account_number
        self.owner = owner
        self.balance = balance

    def deposit(self, amount :float) -> float:        
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")
        self.balance += amount
        return self.balance
    
#Modify the withdraw method in BankAccount so that when a withdrawal amount exceeds the balance, it raises InsufficientFundsError (instead of ValueError).
#Update your test code to catch InsufficientFundsError specifically and print an appropriate error message (e.g., “Insufficient funds: cannot withdraw $X from account Y”).
    def withdraw(self, amount :float) -> float:
        if amount > self.balance:
            raise InsufficientFundsError(f"Insufficient funds: cannot withdraw ${amount} from account {self.account_number}")
        self.balance -= amount
        return self.balance

    def __str__(self):
        return f"Account {self.account_number} – Owner: {self.owner}, Balance: ${self.balance}"
    

# Test code
if __name__ == "__main__":
    # Create an instance of BankAccount
    account = BankAccount("12345", "Alice", 500.0)
    print(account)

    # Demonstrate a successful deposit
    try:
        account.deposit(200)
        print(f"After deposit: {account}")
    except ValueError as e:
        print(f"Error: {e}")

    # Demonstrate a successful withdrawal
    try:
        account.withdraw(100)
        print(f"After withdrawal: {account}")
    except ValueError as e:
        print(f"Error: {e}")

    # Attempt a withdrawal that exceeds the balance
    try:
        account.withdraw(1000)
    except ValueError as e:
        print(f"Error: {e}")