#list comprehension
#lst=[1,2,3,4,5,6]
#res=[num for num in lst]
#print(res)
#In list comprehension to print even numbers
#res=[num for num in range(1,10) if num%2==0]
#print(res)
#in list comprehension to print even odd even odd
#list=[34,57,89,4,78,0,456,3,6,8]
#even_odd = ["even" if num % 2== 0 else "odd" for num in list]
#print(even_odd)
#list comprehension to print the indexes
#indexes=[(i,j) for i in range (4) for j in range(4)]
#print(indexes)
#list comprehension to print the characters in string
#Name="codegnan"
#char=[ch for ch in Name]
#print(char)
#using the list comprehension get the sting as uppercase
#name="jamuna"
#char=[ch.upper() for ch in name]
#print(char)
#conditional statements in list comprehension
#l=[10,30,45,67,25,6]
#even=[num for num in l if num % 2== 0]
#print(even)
#getting the n natural numbers
#n=int(input("enter a number: "))
#numbers=[i for i in  range(1,n+1)]
#print(numbers)
#get all the even positioned elements in a tuple
#t=(2,3,4,6,8,10,5,36,89,9)
#odd=[t[i] for i in range (len(t)) if (i%2!=0)]
#print(odd)
#if else in list comprehension
arr=[1,2,3,4,5,6,7,8,9]
res=['even' if num%2==0 else 'odd' for num in arr]
print(res)