
"""
In the same file or a new file (e.g., savings.py), create a subclass SavingsAccount that inherits from BankAccount:

Additional Attribute:
interest_rate (representing the annual interest rate as a percentage).
Initializer:
Modify the initializer to accept interest_rate along with other parameters and call the base class initializer using super().__init__().
Additional Method:
apply_interest(self): Calculate the interest based on the current balance and interest_rate, and add it to the balance. For example, if the interest rate is 5%, add balance * 0.05 to the balance.
Method Overriding:
Override the __str__ method to include the interest rate in the accounts string representation.
Write test code that:

Creates an instance of SavingsAccount.
Demonstrates the inherited deposit and withdraw functionalities.
Calls apply_interest() and prints the account to verify that the balance updates correctly and the interest rate is displayed.
"""


from bank import BankAccount


class SavingsAccount(BankAccount):
    def __init__(self, account_number, owner, balance=0, interest_rate=0):
        super().__init__(account_number, owner, balance)
        self.interest_rate = interest_rate

    def apply_interest(self):
        interest = self.balance * (self.interest_rate / 100)
        self.balance += interest

    def __str__(self):
        return f"Account {self.account_number} – Owner: {self.owner}, Balance: ${self.balance}, Interest Rate: {self.interest_rate}%"

"""
Write test code that:

Creates an instance of SavingsAccount.
Demonstrates the inherited deposit and withdraw functionalities.
Calls apply_interest() and prints the account to verify that the balance updates correctly and the interest rate is displayed.
"""
if __name__ == "__main__":
    # Create an instance of SavingsAccount
    savings_account = SavingsAccount("67890", "Bob", 1000.0, 5.0)
    print(savings_account)

    # Demonstrate a successful deposit
    try:
        savings_account.deposit(500)
        print(f"After deposit: {savings_account}")
    except ValueError as e:
        print(f"Error: {e}")

    # Demonstrate a successful withdrawal
    try:
        savings_account.withdraw(300)
        print(f"After withdrawal: {savings_account}")
    except ValueError as e:
        print(f"Error: {e}")

    # Apply interest and print the account details
    savings_account.apply_interest()
    print(f"After applying interest: {savings_account}")