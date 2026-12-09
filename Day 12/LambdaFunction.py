#filter function
#nums = [1,2,3,4,5,6,7,8]
#even = filter(lambda x:x%2==0,nums)
#print(even)
#print(list(even))
#map function
#nums=[2,3,4]
#multiplication_by_2=map(lambda x:x*2,nums)
#print(list(multiplication_by_2))
#reduce()
#nums=[2,4,3]
#from functools import reduce
#addition=reduce(lambda x,y:x+y,nums)
#print(addition)
#even_odd
#nums=[1,2,3,4,5]
#even_odd =map(lambda x:'even'if x%2==0 else 'odd',nums)
#print(list(even_odd))
#recrusion and lambda function
l=[1,2,3,4,5]
squares=(lambda x:x*x,l)
print(squares)

addition = lambda x,y:x+y
print(addition(10,20))
