class Student:
    def __init__(self, name, grade, school_name):
        self.name = name
        self.grade = grade
        self.school_name = school_name

    def show_details(self):
        print(f"I am {self.name} from {self.school_name} in grade {self.grade}")

student1 = Student("Alex", 3, "radeon")
student2 = Student("John", 5, "ryzen")

student1.show_details()
student2.show_details()

print("------------------------")

class BankAccount:
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print(f"{amount} has been added to {self.name}")

    def withdraw(self, amount):
        if self.balance < amount:
            print(f"you do not have enough money to withdraw. Balance: {self.balance}")

        else:
            self.balance -= amount
            print(f"{amount} has been withdrawn")

    def display_balance(self):
        print(f"Account Holder: {self.name}\nBalance: {self.balance}")

account1 = BankAccount("Jim", 1500)
account2 = BankAccount("Bob", 5000)

# account1
account1.display_balance()
account1.deposit(20)
account1.withdraw(10000)

# account2
account2.display_balance()
account2.deposit(2000)
account2.withdraw(4000)
account2.display_balance()