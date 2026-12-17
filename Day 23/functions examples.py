#get the list of even numbers from the function by using the input n

#def even_list(n):
    #l=[]
   # for i in range(1,n+1):
       # if i%2==0:
           # l.append(i)
    #return l
#even_numbers=even_list(10)
#print(even_numbers)

#recursion
#def fact(num):
    #base condition
    #if num==1 or num==0:
       # return 1
    #return num*fact(num-1)
#driver code
#number=6
#factorial=fact(number)
#print(factorial)

#return addition of multiples of 3 using recursion
#def mul_3(num):
    #base condition
    #if num==3:
        #return 3
   # if num%3==0:
       # return num+mul_3(num-3)
    #return mul_3(num-1)
#res=mul_3(15)
#print(res)

#square list[1,2,3,4,5]-[1,4,9,16,25]
#def sqrs_list(lst):
    #if len(lst)==1:
       # return [lst[0]*lst[0]]
    #return [lst[0]*lst[0]]+sqrs_list(lst[1:])
#driver code
#nums=[1,2,3,4,5]
#res=sqrs_list(nums)
#print(res)

#count the number of vowels and consonants in your name return those from a function in the form of dictionary
text="jamuna"
vowels="aeiou"
vowel_count=0
consonant_count=0
for char in text:
    if char in vowels:
        vowel_count+=1
    else:
        consonant_count+=1
result={"vowels": vowel_count, "consonants": consonant_count}
print(result)

   

   