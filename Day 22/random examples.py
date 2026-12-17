#random password Generation
#import random
#characters = "ABCDEFGHIKLMNOPQRSTUVWXYZ"
#characters += "abcdefghijklmnopqrstuvwxyz"
#characters += "0123456789"
#characters += "@#$&*!?^%"
#print(characters)
#password = ""
#password_length =8
#for i in range(password_length):
    #password +=random.choice(characters)
#print(password)

#characters="abcd1234ABCD"
#print(random.choice(characters))

#upper_case = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
#lower_case = "abcdefghijklmnopqrstuvwxyz"
#digits = "-123456789"
#special_chars = "@#$&*!?^%"
#all_characters = upper_case+lower_case+digits+special_chars
#password = []
#password.append(random.choice(upper_case))
#assword.append(random.choice(lower_case))
#password.append(random.choice(digits))
#password.append(random.choice(special_chars))
#length=8
#for i in range(length-4):
    #password.append(random.choice(all_characters))
#random.shuffle(password)    
#random_password = "".join(password)
#print(random_password)

#find the frequency/occurance of each and every character in a given string
name="programming" 
#nums=[1,2,3,4,2,3,4,21,15,6,]
#d={}#dict()
#for ch in nums:
    #if ch in d:
        #d[ch] += 1
    #else:
       # d[ch]=1
#print(d)        
#from collections import Counter
#f=Counter(name)
#print(f)

#print(d)
#print(f)
#print(d['z'])#key error
#print(f['z'])

#snake and ladder
import random
rolls=0
player1=0
player2=0
snakes=[5,17,37,45,53,76,81,99]
ladders=[6,18,38,46,62,79,85,89]
print("===== SNAKE AND LADDER GAME =====")
while True:
    input("player1 click enter to throw the dice:")
    dice=random.randint(1,6)
    #snakes
    if player1+dice <=100:
       player1 +=dice
       if player1==5:
            player1==2
            print("oops! you got snake,your are at{player1}position")
       elif player1==17:
            player-=10
            print("oops! you got snake,your are at{player1}position")
       elif player1==37:
            player-=5
            print("oops! you got snake,your are at{player1}position")
       elif player1==99:
            player1-=89
            print("oops! you got snake,your are at{player1}position")
            #ladder
       elif player1==6:
            player1+=5
       elif player1==18:
            player1+=7
       elif player1==75:
            player1+=10
       player1 +=dice#count=count+dice
    print(f"your dice value is {dice}")
    print(f"you are at {player1} position")
    rolls+=1
    if player1==100:
            print(f"you win at{rolls}rolls")
            print("player1 is win")
            break
    input("player2 click enter to throw the dice:")
    dice=random.randint(1,6)
    if player2+dice <=100:
           player2+=print("oops! you got a snake,your at{player2}position")
           if player2==5:
                player2==2
                print("oops! you got a snake,your at{player2}position")
           elif player2==17:
                player-=10
                print("oops! you got a snake,your at{player2}position")
           elif player1==37:
                player-=5
                print("oops! you got a snake,your at{player2}position")
           elif player1==99:
                player1-=89
                print("oops! you got a snake,your at{player2}position")
                #ladder
           elif player1==6:
                player1+=5
           elif player1==18:
                player1+=7
           elif player1==75:
                player1+=10
           print(f"your dice value is {dice}")
           print(f"you are at {player2} position")
           rolls+=1
           if player2==100:
               print(f"you win at{rolls}rolls")
               print("player2 is win")
               break
           

    