class Account:
    def __init__(self, balance, acccount_no):
        self.balance = balance
        self.account_no = acccount_no

    def debit(self, amount):
        if amount <= self.balance:
            self.balance = self.balance - amount
            print("Current balance = ", self.balance)
        else:
            print("You don't have enough money in your account to make the payment. Try again...")

    def credit(self, amount):
        self.balance = self.balance + amount

        print("Now your current balance is: ", self.balance)

    def acc_balance(self):
        print("Your current account balance is: ", self.balance)


acc1 = Account(4000, 453123)
acc1.debit(5000)
acc1.acc_balance()
acc1.debit(2000)
acc1.acc_balance()
acc1.credit(1000)
acc1.acc_balance()