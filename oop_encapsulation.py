class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.__balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount

    def get_balance(self):
        return self.__balance


account = BankAccount("Vikram", 1000)
account.deposit(500)

print("Account holder:", account.owner)
print("Balance:", account.get_balance())
