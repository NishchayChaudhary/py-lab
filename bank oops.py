class Account:
    def __init__(self,acc,bal):
        self.balance=bal
        self.account_no=acc

    def debit(self,amount):
        if (self.balance < amount):
            print("insufficient bal")
        else:    
            self.balance-=amount
            print("Rs",amount,"was debited")
            print("total balance:",self.get_balance())

    def credit(self,amount):
        self.balance+=amount
        print("Rs",amount,"was credited")    
        print("total balance:",self.get_balance())
    def get_balance(self):
        return self.balance    

acc1=Account(1,234)
acc1.debit(int(input("enter the ammount you want to debit:")))
acc1.credit(int(input("enter the ammount you want to credit:")))