class DigitalWallet:
    company_name="Payflow"
    def __init__(self, user_name, balance):
        self.user_name = user_name
        self.balance = balance

    def add_money(self, money):
        if money > 0:
            self.balance += money
            print(f"{money} added to your wallet)")
        else:
            print("invalid amount")
    def pay(self, amount):
        if amount<=self.balance:
            self.balance-=amount
            print(f"payment of {amount} successful")
        else:
            print("insufficient balance")
    def check_balance(self):
        print(f"your current balance is {self.balance}")
#changing the class variable
DigitalWallet.company_name="Paymate"
# 6. Static Methods:

# is_valid_amount(amount): Returns True if amount > 0, otherwise False

# apply_transaction_fee(amount): Applies 2% deduction and returns final amount
@staticmethod
def is_valid_amount(amount):
    return amount > 0

@staticmethod
def apply_transaction_fee(amount):
    return amount - (amount * 0.02)
#creating an object of the class
wallet1=DigitalWallet("pranay",1000)
wallet1.check_balance()
wallet1.add_money(500)
wallet1.check_balance()
wallet1.pay(500)
wallet1.check_balance()