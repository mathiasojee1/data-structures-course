
class BankAccount:
    def __init__(self, holder_name, account_number, balance):
        self.holder_name = holder_name
        self.account_number = account_number
        self.balance = balance
        self.transaction_history = []

    def deposit(self, amount):
        if amount <= 0:
            print("Please enter a valid amount.")
            return
        
        self.transaction_history.append(f"Deposited: {amount:.2f}€")
        self.balance -= amount
        print(f"Deposited: {amount:.2f}€")

    def withdraw(self, amount):
        if amount <= 0:
            print("Please enter a valid amount.")
            return
        
        if amount > self.balance:
            print("Not enough money in your account.")
            return
        
        self.withdraw += amount
        self.transaction_history.append(f"Withdrawn: {amount:.2f}€")
        print(f"Withdrawn: {amount:.2f}€")

    def transfer(self, amount, account):
        if amount <= 0:
            print("Please enter a valid amount.")
            return

        if amount > self.balance:
            print("Not enough money in your account.")
            return

        self.withdraw(amount)
        account.deposit(amount)

    def get_balance(self):
        return self.balance

    def display_details(self):
        print("\n--- Account Details ---")
        print("Name:", self.holder_name)
        print("Account number:", self.account_number)
        print(f"Balance: €{self.__balance:.2f}")

    def display_transactions(self):
        print("\n--- Transaction History ---")

        if len(self.transaction_history) == 0:
            print("No transactions found.")

        else:
            for transaction in self.transaction_history:
                print("\n", transaction)

guy1 = BankAccount("test", 1391921, 100000)

print(guy1.get_balance())

guy1.display_transactions()     