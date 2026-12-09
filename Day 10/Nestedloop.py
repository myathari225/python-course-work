#star pattern using nested loops
rows = int(input("enter no.of rows:"))
columns=int(input("enter no.of columns:"))
for i in range(rows):
    for j in range(columns):
        print("*",end=" ")
    print()
#2.hallow square pattern
for i in range(4):
    for j in range(4):
        if i==0 or i==3 or j==0 or j==3:
           print("*",end=" ")
        else:
            print(" ",end=" ")
   print()
    #diagonal pattern
n=5
for i in range(n):
    for j in range(n):
        if i==j or i+j==n-1:
            print("*",end=" ")
        else:
            print(" ",end=" ")
            print()
n=4
for i in range(1,n+1):
    for j in range(1,n+1):
        print(i,end="")
    print()

n=4
for i in range(1,n+1):
    for j in range(1,n+1):
        print(j,end="")
        print()

n=4
for i in range(n):
    print("*"*(n))
