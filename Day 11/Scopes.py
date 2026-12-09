#local scope
#def f1(x,y):
    #a=5
    #print(a)
    #return a
#f1(10,2)
#global scope
#x=10
#def f2():
    #print(x)
    #print("global scope")
    #def f3():
        #print(x)
    #f3()
#f2()
#enclosed scope
#def f4():
    #x=10
    #def f5():
        #y=20
        #print(x)
        #print(y)
    #f5()
#f4()
#built in scopes
#def f():
    #l=[10,20,30]
    #return sum(l)
#arr=[1,2,3]
#print(sum(arr))
#pass by object refernce
#def f(x):
    #print(id(x))
#return x
#a=100
#print(id(a))
#print(f(a))
#pass by reference when it is immutable datatype
#def f(x):
    #print(id(x))
    #x=x+10
    #print(id(x))
   # return x
#a=100
#print(id(a))
#print(f(a))
#pass by refernce when it is mutable datatype
#def f1(x):
    #print(id(x))
    #x.append(100)
    #print(id(x))
#b=[10,20,30,40]
#print(id(b))
#f1(b)
#pass by object refernce mutable datatype assignment
#def f1(x):
   # print(id(x))
    #x=[10,20,30.40]
    #print(id(x))
#b=[10,20,30,40]
#print(id(b))
#f1(b)
#Recursion
#def factorial (n):
    #if n==1:
       # return 1
   # return n*factorial (n-1)
#print(factorial(5))
#n natural number using recursion
n=7
#def n_natural_sum(n):
    #if n == 1:
        #return 1
    #return n+n_natural_sum(n-1)
#print(n_natural_sum(10))
#even or odd using recursion
def n_natural_sum(n):
    if n%2==0:
        if n==2:
            return 2
        return n+n_natural_sum(n-2)
    else:
        if n==1:
            return 1
        return n+n_natural_sum(n-2)
print(n_natural_sum(10))

