#import math as m
  #print(math. sqrt(36))
  #print(math.factorial(4))
  #r=math.pi
#print(m.sqrt(36))
#print(m.factorial(4))
#r=m.pi
#print(r)

#from math import sqrt as square_root
#print(square_root(81))

#import math
#print(math.sqrt(36))
#print("pi",math.pi)
#print("power",math.pow(2,3))
#print("ceil",math.ceil(5.5))
#print("floor",math.factorial(4))
#print("log value",math.log(10))
#print("sin",math.sin(80))
#print("cos",math.cos(80))
#print("tan",math.tan(100))

#circle area -pi*r**2
#import math
#radius=4
#area=math.pi*math.pow(radius,2)
#print(area)

#import random
#print(random.random())

#import random
#print(random.randint(1,4))
#import random
#print(random.randrange(1,5))

#flowers=["sunflower","hibicus","lyli","rose"]
#print(random.choice(flowers))

#print(random.choices(flowers,k=2))

#get unique values
#numbers=[10,20,30,40]
#print(random.sample(numbers,3))

#order change
#random.shuffle(numbers)
#print(numbers)

#import sys
#print(sys.version)
#print(sys.platform)
#print(sys.argv)

#import sys
#age=15
#if age<18:
    #print("not eligible")
    #sys.exit()
    #print("eligible")

#print(sys.path)

#plarform module
#import platform
#print(platform.system())
#print(platform.release())
#print(platform.machine())
#print(platform.processor())
#print(platform.python_version())

#collections
#import collections
#from collections import Counter
#name="codegnan"
#r=Counter(name)
#print(r)
#nums=[1,2,3,4,1,3,10,4,2]
#n=Counter(nums)
#print(n)
#d={}
#for ch in name:
    #if ch in d:
        #d[ch]+=1
    #else:
        #d[ch]=1
#Counter({'n':2,'c':1,'o':1,'d':1,'e':1,'g':1,'a':1})
#Counter({2:3,1:2,3:2,4:1,10:1})
#print(d)

#from collections import defaultdict
#d=defaultdict(int)
#d["apple"]=1
#print(d["name"])
#dic={'a':2,'b':5,'c':10}
#print(dic.get('x'))
#d={}
#print(d['name'])
#from collections import deque
#d=deque([1,2,3])
#d.append(3)
#d.appendleft(6)
#d.pop()
#d.popleft()
#print(d)
#deque([1,2,3])

#itertools
#from itertools import permutations
#numbers = [1,2,3,5]
#print(list(permutations(numbers)))

#from itertools import combinations
#numbers =[1,2,3,4]
#print(list(combinations(numbers,3)))

#from itertools import product
#a=[1,2,4]
#b=['A','B','C']
#print
#(list(product(a,b)))

#from datetime import datetime
#now = datetime.now()
#print(now)
#print()
#print(now.year)
#rint(now.month)
#print(now.day)
#print()
#print(now.hour)
#print(now.minute)
#print(now.second)

from datetime import date 
today = date.today()
print(today)
