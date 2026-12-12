#generate squares of the sequence from 1 to 10
#n=int(input("enter a number: "))
#q=[i*i for i in range(1, n+1)]
#print(sq)
#find the length of every string in a list
#l=['python','code','programming']
#s=[len(i) for i in l]
#print(s)
#extract the vowels in string
#name ="comprehension"
#s=[ch for ch in name if ch in "aeiouAEIOU"]
#print(s)
#extract the numbers divisible by 3 and 5
#num=int(input("enter a number: "))
#div=[i for i in range(1, num + 1) if i % 3 == 0 and i % 5 == 0]
#print(div)
#extract all words having morethan 5 characters
#words="jamuna","hyd","sree dhattha"
#ws=[ch for ch in words if len(ch)>5]
#print(ws)
#finding all prime numbers from 2-100
prime_numbres = [n for n in range(2,101) if len([factor for factor in range(1,n+1) if n%factor==0])==2]
print(prime_numbres)
