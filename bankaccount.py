class Bank_account:
    def __init__(self,name,balance):
        self.name=name
        self.balance=balance
    def deposit(self,amount):
        self.balance=self.balance+amount
        print("Deposit=",amount)
    def withdrawn(self,amount):
        self.balance=self.balance-amount
        print("Withdrawn=",amount)
    def display(self):
        print("Name=",self.name)
        print("Balance=",self.balance)
b=Bank_account("Yuva",2500)
b.deposit(2500)
b.display()
b.withdrawn(800)
b.display()