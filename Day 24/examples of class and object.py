#class class_name:
    #def __init__(class_instance,subject,Class):
        #class_instance.subject=subject
       # class_instance.Class=Class
    #def instance_details(class_instance):
       # print(class_instance.subject,class_instance.Class,class_instance.data)
   # def method3(class_instance,data):
        #class_instance.data=data
        #return data 
 #driver code
#Subject=input()
#C=input()
#object creation
#object_name=class_name(Subject,C)
#print(object_name.method3(10))
#object_name.instance_details()

#class employee:
   # def __init__(self,name,ID,project,salary):
      #  self.ename = name #public
       # self.eID = ID  #public
      #  self._eproject = project #protect
        #self.__esalary = salary  #private
   # def emp_details(self):
       # print("employee details",self.ename,self.eID,self._eproject)
   # def emp_salary(Self):
       # print("employee salary",Self.__esalary)
        #input
#name=input("enter your name:")
#ID=int(input("enter employee ID:"))
#project=input("enter employee project name:")
#salary=int(input("enter employee salary:"))
#object creation
#emp1=employee(name,ID,project,salary)
#emp1.emp_details()
#emp1.emp_salary()

class A:
    #variable length arguments
    def method(self,*args):
        #print(type(args))
        return sum(args)
o=A()
print(o.method(1,2,3))
print(o.method(1,2,3,4))
print(o.method(1,2,3,4,5))
print(o.method(1,2,3,4,5,6,7,8,9,10))        
