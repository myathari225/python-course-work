#prime number from 2 to 200
#for prime in range(2,101):
    #for i in range(2,prime):
       # if prime%i==0:
            #break
    #else:
       # print(prime)
#reverse of a string 
#str="hello world"
#print(str[::-1])
#dictonary of a list
#d={'a':1,'b':9,'c':37,'d':4}
#sum=0
#mini=float('inf')
#maxi=0
#count=0
#for k in d:
   #count+=1
   #sum+=d[k]
   #if d[k]<mini:
     # mini=d[k]
   #if d[k]>maxi:
      #maxi=d[k]
#print("sum is:",sum)
#print("maxi is",maxi)
#print("mini is",mini)
#print("average is:",sum/count)
#search the target in list
l=[1,10,5,6,-55,45]
t=-55
for i in range (len(l)):
    if l[i]==t:
        print(i)
        break
else:
    print(-1)
      


 
