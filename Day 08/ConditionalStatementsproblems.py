1.#balance
balance_money = 25000
withdraw_money = int(input("enter the amount to withdraw:"))
if withdraw_money < balance_money:
    balance_money = balance_money - withdraw_money
    print(f'{withdraw_money} is withdraw')
    print(f'balance amountin your account = {balance_money}')
else:
    print("sorry for inconvience insufficient balance in your account") 

#if atm have only 100, 200, 500 bills only
balance_money = 25000
withdraw_money = int(input("enter the amount to withdraw:"))
if (withdraw_money%100==0) or(withdraw_money%200==0) or (withdraw_money%500==0):
    if withdraw_money < balance_money:
        balance_money =  balance_money - withdraw_money
        print(f'{withdraw_money} is withdraw')
        print(f'balance account in your account = {balance_money}')
    else:
        print("sorry for inconvience insufficient balance in your aacount")
else:
    print("please enter correct amount")

#2.A coustomer shops on an online store.if total amount is rupees 2000 or more, give 20% discount.otherwise, no discount. show final price message..discount_price = 0
total_price = float(input("enter the total amount:"))
discount_price = 0
if total_price >= 2000:
    discount_price = total_price * 0.20
    final_price = total_price - discount_price
    print(f'Discount price ={discount_price}')
    print(f'Final price = {final_price}')
else:
    print("you are not eligible for the discount !!!")
    print(f'Final price ={total_price}')

#3.password length
str = input("enter the password:")
if len(str) >=8 :
    print("password accepted")
else:
    print("password rejected")

#4.the number is positive or negative  or zero
num = int(input("enter the number:"))
if num > 0:
    print(f'{num} is a positive number')
elif num < 0:
    print(f'{num} is a negative number')
else:
    print(f'{num} is a zero')
#5.check the number is positive even or positive odd or negative even or negative odd or zero
num = int(input("enter the number:"))
if num > 0:
    if num%2==0:
        print(f'{num} is positive even')
    else:
        print(f'{num} is positive odd')
elif num < 0:
    if num%2==0:
        print(f'{num} is a negative even')
    else:
        print(f'{num} is negative odd')
else:
    print(f'{num} is zero')                    
