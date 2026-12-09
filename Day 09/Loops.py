for i in range(1,11):
    print(i,end =" ")

lst=[10,20,30,40,50]
for num in lst:
    print(num,end =" ")
#using index
for index in range(len(lst)):
    print(lst[index],end =" ")  

even_list=[]
for num in lst:
    if num%2==0:
        even_list.append(num)
        print(even_list,end=" ")
odd_list=[]
for num in lst:
    if num%2!=0:
        odd_list.append(num)
        print(odd_list,end=" ")
