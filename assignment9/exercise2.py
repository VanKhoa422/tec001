class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self._balance = balance
    def balance(self):
        return self._balance
    def account_type(self):
        return "Account"
    def deposit(self, amount):
        if amount <= 0:
            print("Deposit must be positive")
        else:
            self._balance += amount
    def withdraw(self, amount):
        if amount > self._balance:
            print(f"Insufficient funds for {self.owner}")
            return False
        self._balance -= amount
        return True
    def month_end(self):
        pass
    def describe(self):
        return (
            f"{self.account_type()} | {self.owner} | "
            f"Balance: {self.balance:,} VND"
        )

class SavingsAccount(BankAccount):
    def __init__(self, owner, balance, interest_rate):
        super().__init__(owner, balance)
        self.interest_rate = interest_rate
        self.withdrawals = 0
    def account_type(self):
        return "Savings"
    def withdraw(self, amount):
        if self.withdrawals >= 2:
            print(f"Withdrawal limit reached for {self.owner}")
            return False
        success = super().withdraw(amount)
        if success:
            self.withdrawals += 1
        return success
    def month_end(self):
        interest = int(self.balance * self.interest_rate)
        self.deposit(interest)
        self.withdrawals = 0
        print(f"Interest paid to {self.owner}: {interest} VND")

class CheckingAccount(BankAccount):
    def __init__(self, owner, balance, overdraft_limit):
        super().__init__(owner, balance)
        self.overdraft_limit = overdraft_limit
    def account_type(self):
        return "Checking"
    def withdraw(self, amount):
        if amount > self.balance + self.overdraft_limit:
            print(f"Overdraft limit exceeded for {self.owner}")
            return False
        self._balance -= amount
        return True
    def month_end(self):
        if self.balance < 0:
            self._balance -= 50000
            print(
                f"Overdraft fee charged to {self.owner}: "
                f"50,000 VND"
            )

account = BankAccount("John", 1000000)
savings = SavingsAccount("David", 2000000, 0.05)
checking = CheckingAccount("Sarah", 500000, 1000000)
print("INITIAL ACCOUNTS")
print(account.describe())
print(savings.describe())
print(checking.describe())
print("\nTEST DEPOSITS")
account.deposit(200000)
savings.deposit(300000)
checking.deposit(100000)
print("\nTEST WITHDRAWALS")
account.withdraw(100000)
savings.withdraw(100000)
savings.withdraw(200000)
savings.withdraw(50000)  # Third withdrawal: rejected
checking.withdraw(1200000)
print("\nBALANCES BEFORE MONTH END")
print(account.describe())
print(savings.describe())
print(checking.describe())
print("\nMONTH END")
account.month_end()
savings.month_end()
checking.month_end()
print("\nFINAL ACCOUNTS")
print(account.describe())
print(savings.describe())
print(checking.describe())