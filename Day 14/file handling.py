#file=open("students.txt","w")
#writing data into the file
#file.write("hi students")
#file=open("students.txt","r")
#data=file.read()
#print(data)
#again we are writing the data which means,pervious data will be overried/erase and new data will be added
#file=open("students.txt","w")
#file_data='''hello students 
#how are you?'''
#file.write(file_data)
#file=open("students.txt","r")
#data=file.read()
#print(data)
#To prevent data loss, we need to open the file in append mode-'a'
#file=open("students.txt","a")
#new_data=("welcome to python programming")
#file.write(new_data)
#file=open("students.txt","r")
#print(file.read())
#closing a file
#file=open("students.txt","a")
#new_data=("welcome to python programming")
#file.write(new_data)
#file.close()
#reading the data from the file
#file=open("students.txt","r")
#print(file.read())
#file.close()

#file=open("students.txt","a")
#new_data='''\n Ican do
#i will definitely achieve this
#i am the best'''
#file.write(new_data)

#file=open("students.txt","r")
#data=file.read()
#print(data)
#.close()
#file=open("students.txt","r")
#readline() will read each and every line one by one
#print(file.readline())
#print(file.readline())
#for line in file:
    #print(line)

#csv file
#import csv
#with open("sample.csv","w")as f:
    #data=[['name','age'],['jamuna',24],['rani',20]]
    #writer=csv.writer(f)
    #writer.writerows(data)
#with open("sample.csv","r")as file:
    #for line in file:
        #print(line)
#generator function
#def generator(x):
    #yield x
    #yield x+1
    #yield x+2
#result=generator(10)
#print(result)
#for i in result:
    #print(i)
#print(next(result))
#print(next(result))
#print(next(result))
#print(next(result))
#iterable
lst=[10,20,30]
#for i in lst:
    #print(i)
#iterator
lst_iterator=iter(lst)
print(lst_iterator)
print(next(lst_iterator))
for i in lst_iterator:
    print(i)



