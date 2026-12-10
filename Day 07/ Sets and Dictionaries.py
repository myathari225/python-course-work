#sets
#s={1,2,3,4}
#s2={}#dictionary
#rint(type(s),type(s1),type(s2))
#add element

#s.add(10)
#print(s)
#remove element
#s.remove(10)
#print(s)
#s.remove(10)
#print(s)
#s.discard(10)
#print(s)
#s.discard(4)
#print(s)
#set oprations
#s1={10,20,30,40}
#s2={30,40,50,60}
#print(s1)
#print(s2)
#union
#print(s1|s2)
# difference
#print(s1.difference(s2))
#print(s1-s2)
# print(s2.difference(s1))
#print(s2-s1)
#intersection
#print(s1.intersection(s2))
#print(s1&s2)
#symmertic difference
#print(s1.symmetric_difference(s2))
#print(s1^s2)
#s3={12,35,18,2,3}
#s4={35}
#issuperset()
#print(s3.issuperset(s4))
#issubset()
#print(s3.issubset(s4))
#print(s4.issubset(s3))


#dictionaries
#d={}
#d1=dict()
#d2={'a':1,
    #'b':2,
    #'c':3}
#print(type(d),type(d1),type(d2))

#checking the value of a particular key 
#print(d2['a'])
#getting all the values in dict
#print(d2.values())
#fetting all the keys in dict
#print(d2.keys())
#getting the keys and values in dict
#print(d2.items())
#reassigning c value
#d2['c']=6
#print(d2)
#adding a new key and value
#d2['d']=4
#print(d2)
#d2.update({'e':5})
#print(d2)
#d2.update(f=6)
#print(d2)
#getting the value of a key
#print(d2.get('c'))

#trying to get the value which doesn't have 
#print(d2['z'])
#tryong to get the value which doen't have in dict without error
#print(d2.get('z',0))
#print(d2.get('a',0))

#popping the item
#d2.pop('b')
#print(d2)

#clearing all the items from dict
#d2.clear()
#print(d2)
#deleting the entire dictionary
#del d2
#print(d2)
a=10
b=[10,20]
d={1:'r'}
print(id(d))
print(hash(d[1]))
print(id(a))
print(hash(a))
