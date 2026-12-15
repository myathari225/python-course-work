#ATM using constructor in inheritance
class Bank_Account:
    def __init__(self,account_holder_name,account_no,ifsc_code):
        self.aacount_holder_name=account_holder_name
        self.account_no=account_no
        self.ifsc_code=ifsc_code
class ATM(Bank_Account):
    def __init__(self, account_holder_name, account_no, ifsc_code,pin):
        super().__init__(account_holder_name, account_no, ifsc_code)
        self.pin=pin
        self.balance=0
    def withdrawal(self,amount):
        self.amount=amount
                #global balance
        if self.amount>=self.balance:
            self.balance-=self.amount
            print(f"{self.amount}withdraw,current balance is {self.balance}")
        else:
            print("Insufficient balance")
    def deposit(self,amount):
        self.amount=amount
        if self.amount<0:
            print("amount cannot be negative")
        else:
            self.balance+=self.amount
            print(f"{self.amount} deposited,current balance is {self.balance}")
    def balnce_check(self):
        #global balance
        print(f"Current balance in your account is {self.balance}")
obj=ATM("jamuna","234567892222","hde123","1608")
obj.balnce_check()
obj.deposit(1000)
obj.withdrawal(500)
        
        
        
