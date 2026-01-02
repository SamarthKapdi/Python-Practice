class Bank:
    # Constructor
    def __init__(self, name, acc_no, amt=1000, rate=0):
        self.name = name
        self.acc_no = acc_no
        self.amt = amt
        self.trans = []  # to store transaction history
        self.rate = rate # interest rate

    # info method
    def info(self):
        print(f'-----------------------------')
        print(f'         ICICI Bank          ')
        print(f'-----------------------------')
        print(f'Name     :        {self.name}')
        print(f'Account No :    {self.acc_no}')
        print(f'Balance:         Rs{self.amt}')
        print(f'Rate:            {self.rate}%')
        print(f'-----------------------------')

    def credit(self, camt):
        self.amt += camt
        print(f'Hey {self.name} amount credited Rs {camt}')
        print(f'Updated Balance: Rs{self.amt}') 
        self.trans.append(['Cr', camt])  # storing credit transaction

    def debit(self, damt):
        if self.amt < damt:
            print('Insufficient Balance')
        else:
            self.amt -= damt
            print(f'Hey {self.name} amount debited Rs {damt}')
            print(f'Updated Balance: Rs{self.amt}') 
            self.trans.append(['Db', damt])  # storing debit transaction

    def acc_type(self): # polymorphism
        print(f'General Account')  

    def passbook(self):
        print('-----------------------------')
        print('         Passbook            ')
        print('-----------------------------')
        print('S.No       CR/DB       Amount')
        print('-----------------------------')
        i = 1
        for a, b in self.trans:
            print(i, '     ', a, '         ', b)  
            i += 1
        print('-----------------------------')
        print(f'Current Balance: Rs{self.amt}')

# Inheritance Example: SavingAccount inherits from Bank
class SavingAccount(Bank):
    def __init__(self, name, acc_no, amt=1000, rate=4.0):
        super().__init__(name, acc_no, amt, rate) # call parent constructor

    def acc_type(self): # method overriding
        print('Saving Account')

    def add_interest(self):
        interest = self.amt * self.rate / 100
        self.amt += interest
        print(f'Interest Rs{interest} added at rate {self.rate}%')
        self.trans.append(['Interest', interest])

# Inheritance Example: CurrentAccount inherits from Bank
class CurrentAccount(Bank):
    def __init__(self, name, acc_no, amt=1000, rate=0.0):
        super().__init__(name, acc_no, amt, rate)

    def acc_type(self):
        print('Current Account')

# Usage
b1 = Bank('Samarth Kapdi', 1001, 500, 2.5)
b1.info()
b2 = Bank('Rohit', 1002, rate=2.0)
b2.info()
b1.credit(2000)
b1.credit(5000)
b1.credit(1500)
b1.debit(3000)
b1.acc_type()
b1.passbook()
b2=SavingAccount('Anita',1003,2000)
b2.info()

print('\n--- Inheritance Example ---')
sa1 = SavingAccount('Amit', 2001, 3000)
sa1.info()
sa1.credit(1000)
sa1.add_interest()
sa1.acc_type()
sa1.passbook()

ca1 = CurrentAccount('Priya', 3001, 5000)
ca1.info()
ca1.debit(2000)
ca1.acc_type()
ca1.passbook()
# Example to show interest in passbook
sa2 = SavingAccount('Rahul', 4001, 5000)
sa2.credit(2000)
sa2.add_interest()
sa2.debit(1000)
sa2.passbook()