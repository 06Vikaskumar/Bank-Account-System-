class BankAccount:
    # Class variable (for automatic account number)
    defaultAccNumber = 1

    # Constructor
    def _init_(self, name, balance):
        self.name = name
        self.balance = balance
        self.accountNumber = BankAccount.defaultAccNumber
        BankAccount.defaultAccNumber += 1

        print("Account created for", self.name)
        print("Account Number:", self.accountNumber)
        print("Initial Balance:", self.balance)

    # Deposit method
    def deposit(self, amount):
        self.balance += amount
        print("Deposited:", amount)
        print("New Balance:", self.balance)

    # Withdraw method
    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print("Withdrawn:", amount)
        else:
            print("Not enough balance!")
        print("Current Balance:", self.balance)

    # Check balance method
    def getBalance(self):
        print("Current Balance:", self.balance)


# ----------- Main Program ------------

# Create account
acc1 = BankAccount("Vikas", 1000)

# Deposit money
acc1.deposit(1000)

# Check balance
acc1.getBalance()

# Withdraw money
acc1.withdraw(500)

# Final balance
acc1.getBalance()