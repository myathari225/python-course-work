#zero divusion eror
#print(10/0)
#run time error
#try:
    #a=int(input())
    #b=int(input())
    #print(a/b)
#except:
    #print("code ha zeroDivision Error")
#else:
    #print("code doesn't have anyerror")
#finally:
    #print("code executed")
#try:
    #a=int(input())
    #b=int(input())
    #print(a/b)
#except ZeroDivisionError as e:
    #print(e)
#print ("your code has some error")
#except ValueError as e:
    #print(e)
#else:
    #print("code doesnot have any error")
#finally:
    #print("code executed")
#raise keyword
#def div(x,y):
        #if y==0:
           # raise ZeroDivisionError
        #return x/y
#div(3,0)
#exception handling
#try:
        #div(10,0)#eror code
#except:
      #print("division with zero")
#custom exception
#if user want to create an expection, we can call it as custom exception
#class NegativeBalanceError(Exception):
       #pass
#def withdraw(amount):
    #balance=10000
    #if amount<0:
         #raise NegativeBalanceError()
    #balance=balance-amount
    #return f'{amount}withdraw, current balance is{balance}'
#withdraw(-500)
#try:
   # a=withdraw(500)
    #print(a)
#except:
     #print("amount is negative")
#custom exception password generation
class incorrectpassword(Exception):
    pass
def password_length (password):
    if len(password)>8:
        raise incorrectpassword()
    return password
try:
    a=password_length('A0@509')
    print(a)
except:
    print("Invalid Password")

