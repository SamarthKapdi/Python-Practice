class Bank:
    # Constructor
    def __init__(self, name, acc_no,amt =1000):
     self.name = name
     self.acc_no = acc_no
     self.amt = amt
     self.trans = []  # to store transaction history
    
    # info method
    def info(self):
        print(f'-----------------------------')
        print(f'         ICICI Bank          ')
        print(f'-----------------------------')
        print(f'Name     :        {self.name}')
        print(f'Account No :    {self.acc_no}')
        print(f'Balance:         Rs{self.amt}')
        print(f'-----------------------------')
    def credit(self, camt):
        self.amt += camt
        print(f'Hey {self.name} amount credited Rs {camt}')
        print(f'Updated Balance: Rs{self.amt}') 
        self.trans.append (['Cr', camt])  # storing credit transaction
    def debit(self, damt):
        if self.amt < damt:
           print('Insufficient Balance')
        else:
            self.amt -= damt
            print(f'Hey {self.name} amount debited Rs {damt}')
            print(f'Updated Balance: Rs{self.amt}') 
            self.trans.append (['Db', damt])  # storing debit transaction
    def acc_type(self): # polymorphism
        print(f'General Account')  
    def passbook(self):
        print('-----------------------------')
        print('         Passbook            ')
        print('-----------------------------')
        print('S.No       CR/DB       Amount')
        print('-----------------------------')
        i=1
        for a,b in self.trans:
            print(  i, '     ', a, '         ', b)  
            i += 1
        print('-----------------------------')
        print(f'Current Balance: Rs{self.amt}')
    # deliver code 

b1 = Bank('Samarth Kapdi', 1001, 500) # object b1 of class Bank
b1.info()  # calling info method to deposit amount
b2 = Bank('Rohit', 1002) # object b2 of class Bank
b2.info()  
b1.credit(2000)  # calling credit method to credit amount
b1.credit(5000)  
b1.credit(1500)  
d1 = b1.debit(3000)  # calling debit method to debit amount
b1.acc_type()
b1.passbook()  # calling passbook method to print transaction history
