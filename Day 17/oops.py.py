#class creation1
#class PFS71:
   # python_trainer="nandini"
    #def attend_class(self):
       # print("I am attending class")
#def exam(self):
    # print("I am giving exam")
    #def mock_interview(self):
       # print("I am giving mock interview")
#print(student.python_trainer)
#student.mock_interview()
#class creation2
#class employee:
    #def employee_id(self):
       # print("Employee id is 123")
    #def employee_name(self):
      #      print("Employee name is jamuna")
    #def employee_salary(self):
        #print("Employee salary is 50000")
#employee1=employee()
#employee1.employee_id()
#employee1.employee_name()
#employee1.employee_salary()


#instance attributes using constructor
#class company:
    #company_name="wipro"
    #location="Hyderabad"
    #def __init__(self,company_name,location,employee_id,employee_name,employee_salary,employee_department):
       # self.company_name=company_name
       # self.location=location
       # self.emplyee_id=employee_id
       # self.employee_name=employee_name
       # self.employee_salary=employee_salary
        #self.employee_department=employee_department
    #def employee_Id(self):
       # print("Employee id is 123")
    #def employee_name(self):
        #print("Employee name is jamuna")
    #def employee_salary(self):
        #print("Employee salary is 50000")
    #def employee_department(self):
       # print("Employee department is IT")
#employee1=company("wipro","Hyderabad",123,"jamuna",50000,"IT")
#print(employee1.company_name)
#print(employee1.location)
#print(employee1.employee_Id())
#print(employee1.employee_name)
#print(employee1.employee_salary)
#print(employee1.employee_department)

class ATM:
    balance=5000
    def __init__(self,card_number,pin_number):
        self.card_number=card_number
        self.pin_number=pin_number
    def withdrawal(self,amount):
        self.amount=amount
        #global balance
        if self.amount>ATM.balance:
            ATM.balance-=self.amount
            print(f"{self.amount}withdraw,current balance is {ATM.balance}")
        else:
            print("Insufficient balance")
    def deposit(self,amount):
        self.amount=amount
        if self.amount<0:
            print("amount cannot be negative")
        else:
            ATM.balance+=self.amount
            print(f"{self.amount} deposited,current balance is {ATM.balance}")
    def balnce_check(self):
            #global balance
            print(f"Current balance in your account is {ATM.balance}")
obj=ATM("123456789","1234")
obj.balnce_check()
obj.deposit(1000)
obj.withdrawal(500)









