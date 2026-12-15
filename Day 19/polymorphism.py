#class Google:
    #def employee1(self):
       # print("Google employee1")
#class Accenture:
   # def employee1(self):
        #print("Accenture employee1")
#e1=Google()
#E1=Accenture()
#e1.employee1()
#E1.employee1()
#method overridding
#class Google:
    #def employee1(self):
        #print("Google employee1")
#class Accenture(Google):
    #def employee1(self):
        #super().employee1()
        #print("Accenture employee1")
#E1=Accenture()
#E1.employee1()

# python doesn't allow traditional method overloading
#def add1(a,b):
    #return a+b
#def add1(a,b,c):
    #return a+b+c
#def add1(a,b,c,d):
    #return a+b+c+d
#print(add1(1,3,5,6))

#if we want to call the functions differnet number of times we have to use default arguments,vaiable length arguments in method overloading
#def add2(a,b,c=0,d=0):
    #return a+b+c+d
#print(add2(1,2))
#print(add2(1,2,3))
#print(add2(1,2,3,4))

#def add3(*a):
    #return sum(a)
#print(add3(10,20))
#print(add3(1,2,3))
#print(add3(10,20,30,40,50,60,70))
#print(add3(2,3,5,6))

#operator overloading
#+---->__add__()
#a=10
#b=20
#print(a+b)
#lst1=[10,20]
#lst2=[1,2,3]
#print(lst1+lst2)
#str1="python"
#str2="DSA"
#print(str1+str2)
#method overridding
class Google:
    def employee1(self):
        print("Google employee1")
class Accenture:
    def employee1(self):
        print("Accenture employee1")
list_employees=[Google(),Accenture()]
for e in list_employees:
    e.employee1()