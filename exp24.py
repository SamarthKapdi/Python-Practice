print('Samarth Kapdi, 0863CS231141')  
class Bank:
    #~$ constructor
    def __init__(self, name, adhar, amt = 1000):
        self.name = name
        self.adhar = adhar
        self.amt = amt
        self.trans = []
    def detail(self):
        print('---------------------------')
        print('PNB Bank Welcomes')
        print('---------------------------')
        print('Account No     :',1001)
        print('Account Holder :', self.name)
        print('Adhar No       :',self.adhar)
        print("Balance        : Rs",self.amt)
        print('--------------------------')
    def credit(self, camt):
        self.amt = self.amt + camt
        print(f'hello {self.name} amount credit Rs{camt}')
        print(f'your total balance is Rs{self.amt}')
        self.trans.append(['CR',camt])
    def debit(self, damt):
        if damt < self.amt:
            self.amt = self.amt - damt
            print(f'hello {self.name} amount dedit Rs{damt}')
            print(f'your total balance is Rs{self.amt}')
            self.trans.append(['DB', damt])
        else:
            print('insufficient balance !!')
    def passbook(self):
        i = 1
        print('-----------------------------')
        print('           PASSBOOK          ')
        print('-----------------------------')
        print('S.No      CR/DB       AMT    ')
        print('-----------------------------')
        for a,b in self.trans:
            print(f'{i}         {a}         {b}    ')
            i = i+1
        print(f'total balance Rs {self.amt}')
    def account_type(self):
        return 'General Account'
    def __del__(self):
        print('account deleted')

class Saving_Account(Bank):
    def __init__(self, name, adhar, amt=2500, rate =0.5):
        super().__init__(name, adhar, amt)
        self.rate = rate
    def add_interest(self):
        self.interest = self.amt * self.rate
        self.amt = self.amt + self.interest
        print('interest ',self.interest)
        print('total balance ',self.amt)
    def account_type(self):
        return 'Saving Account'

#~^ object --> acc1
acc1 = Saving_Account('Samarth Kapdi', 123412341234, 5000)
acc1.detail()
acc1.credit(10000)
acc1.credit(5000)
acc1.debit(2000)
acc1.credit(10000)
acc1.debit(5000)
acc1.passbook()
acc1.add_interest()
print(acc1.account_type())
