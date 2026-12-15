# single inheritance
#class company:
    #company_name = "codegnan"
    #def rules(self):
       #print("work the under the company")
#class employee(company):
     #def work(self):
       # print("employee work")
#employee1=employee()
#employee1.work()
#employee1.rules()

# multile inheritance
#class employee1:
    #def frontend(self):
        #print("employee1 is working on the html project")
#class employee2:
    #def backend(self):
        #print("employee2 is working on python project")
#class finalproject(employee1,employee2):
   # def production(self):
        #print("production successfully done")
#p=finalproject()
#p.frontend()
#p.backend()
#p.production()

#multi-level inheritance
#class CEO:
    #def Idea(self):
        #print("Idea of work")
#class Manager(CEO):
    #def Assigning_task(self):
        #print("work implementation")
#class employee(Manager):
   # def work(self):
        #print("doing the task")
#e1=employee()
#e1.Idea()
#e1.Assigning_task()
#e1.work()
# hierachacal inheritance
#class company:
    #def rules(self):
        #print("follow the company rules")
#class HR(company):   #child1
    #def Hiring(self):
        #print("Hiring the employee")
#class Development(company): #child 2
    #def building_websites(self):
        #print("developing the websites")
#class Sales(company): #child 3
    #def sales(self):
        #print("doing sales for the company")
#hr=HR()
#dev=Development()
#sale=Sales()

#hr.rules()
#hr.Hiring()
#print()

#dev.building_websites()
#dev.rules()
#print()

#hybrid inheritance
#class student:
    #def reading(self):
       # print("learning the python programming")
#class working_professional:
    #def work(self):
        #print("working on the task")
#class working_student(student,working_professional):#multiple inheritance
    #def implementation_task(self):
       # print("implementation")
#class internship(working_student):#single inheritance
   # def project(self):
       # print("project developing") 
#internship_student=internship()
#internship_student.reading()
#internship_student.work()
#internship_student.implementation_task()
#internship_student.project()

#using the constructor in inheritance using attributes
#class company:
    #def __init__(self,company_name,company_location):
        #self.company_name=company_name 
       # self.company_location=company_location
   # def company_details(self):
        #print(f"company mname is {self.company_name} and its location is {self.company_location}")
   # def rules(self):
       #print("work the under the company")
#class employee(company):
    #def work(self):
       # print("employee work")
#employee1=employee("codegnan","hyderabad")
#employee1.work()
#employee1.rules()
#employee1.company_details()




