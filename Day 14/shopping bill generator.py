print("-----SHOPPING BILL------")
name1=input("enter the product 1 name: ")
price=float(input("enter price :"))
qty1=int(input("enter quantity:"))
cost1=price*qty1
name2=input("enter the product 2 name: ")
price=float(input("enter price: "))
qty2=int(input("enter quantity: "))
cost2=price*qty2
total=cost1+cost2
print("\n==================bill============")
print(name1, ":",cost1)
print(name2,":",cost2)
print("total bill=Rs.",total)
file=open("shopping bill.txt","a")
file.write("total bill rs."+str(total)+"\n")
file.close()