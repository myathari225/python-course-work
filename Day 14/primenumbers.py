primes=[]
for num in range(2,1001):
    count=0
    for i in range(1,num+1):
        if num%i==0:
            count+=1
    if count==2:
        primes.append(num)
print(primes)
f=open("prime.txt","a")
f.write(str(primes)+"\n")
f.close()

