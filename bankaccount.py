class BankAccount:
    def __init__(self,name,balance):
        self.name=name
        self.balance=balance
    def deposite(self,amount):
        self.balance=self.balance+amount
        print(f"Deposited {amount} to your account")
    def withdraw(self,amount):
        if amount>self.balance:
            print("Not enough amount!!!")
        else:
            self.balance=self.balance-amount
            print(f"Successfully withdrawn {amount} from your account")
    def __str__(self):
        return f"Account Holder Name:{self.name}\nAccount Balance:{self.balance}"

obj=BankAccount('Aravind',10000)
obj.deposite(5000)
print(obj)
obj.withdraw(1000)
print(obj)