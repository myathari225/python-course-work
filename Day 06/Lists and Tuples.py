#lst=[]
#lst1=list()
#print(type(lst),type(lst1))
#append
#lst.append(10)
#print(lst)
#lst.append(20)
#lst.append(30)
#lst.append(40)
#lst.append(50)
#print(lst)
#lst.append([1,2,3])
#print(lst)
#extend(multiple elements)
#lst.extend([1,2,3,4])
#print(lst)
#insert(position,element)
#lst.insert(0,100)
#print(lst)
#removing the elements from the list
#remove(element)
#lst.remove(100)
#print(lst)
#using membership operator 
#element=100
#if element in lst:
   # lst.remove(element)
#else:
    #print("No element")
#sorting
#l=[1,2,3,4,56,7,8]
#print(l)
#l.sort()
#print(l)
#l2=sorted(l)
#print(l)
#print(l2)
#shallow copy
#import copy
#l1=[1,2,3,[10,20]]
#l2=copy.copy(l1)
#print(l1)
#print(l2)
#l1[0]=100
#print(l1)
#print(l2)
#l1[3][0]=1000
#print(l1)
#print(l2)
#import copy
list1=[12,34,56,32,[31,54,23]]
list2=(list1)
#print(list1)
#print(list2)
#list1[2]=100
#print(list1)
#print(list2)
list1[4][1]=500
print(list1)
print(list2)
