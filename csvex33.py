'''
#FILE HANDLING
#what is csv module?
#it helps you to read from and write to csv(comma seperated value) files easily and correctly

#1)program to create a csv file and write the data into it(is ki excell ya notepad pe output dikehnga
ek new file apne aap ban jaati hai student name se check karo yahi folder me)
import csv   #import is module
#create or open the csv file in write mode

import csv
with open('student.csv','w',newline='')as file:
    w=csv.writer(file)
    w.writerow(['Name','Age','Salary'])
    w.writerows([['Vaishnavi',20, 60000],['tanu',21,50000]])
print("csv file created successfully")

#user se input leke karna hai same code


#ex2)program to create a csv file and write the data into it
import csv
#create or open the csv file in write mode
with open('student.csv','w',newline='') as file:
    w=csv.writer(file)
    w.writerow(['Name','Age','Salary'])
    for i in range(3):
        n=input("enter name ")
        a=int(input("enter age"))
        s=float(input("enter salary"))
        w.writerow([[n,a,s]])
print("csv file created successfully")
#attendance system


#ex3)append use writer
import csv
with open('employee1.csv','a',newline='')as file:
    w=csv.writer(file)
    w.writerow(['name','age'])
    w.writerows([['amit',20],['riya',21]])

#ex4)csv.reader()-used to read data from csv(a purana rehene deta new vala containt bhi laata hai lekin, w purana content hata deta hai)
import csv
with open('student.csv','r',newline='') as file:
    read=csv.reader(file)
    print("student details")
    
    for r in read:
        print(type(r))
        print(r)
    
        
    print("---------student details--------------")
    for r in read:
        print(f"name :{r[0]},age :{r[1]},salary :{r[2]}")
        
 '''       
#ex) to skip the header we use reader. (skip the next row)

import csv
with open('employee1.csv','r',newline='')as file:
    w=csv.reader(file)
    next(w) #skip the first row
    for r in w:
        print(r)
        
