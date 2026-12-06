#STRING MANIPULATION

#1)
'''
#EX Concatination:
fn=input("Enter first name:")
ln=input("Enter last name:")
fullname=fn +" "+ ln
print(fullname)



#EX: Repitation:

print("-" * 50)
print("customer details")
print("-" * 50)

#2)String indexing and slicing: 1)positive indexing, 2)negative indexing

#to extract string
str="itpreneur"
l=len(str)
print(l)
for s in range(l):
    print(str[s])
 
 
#Example of string slicing (to extract a chunk of character from string)
str="itpreneur"
print(str[0:5])
print(str[2:4])
print(str[:6:2])
print(str[::2])

#program to print reverse of a string using for loop

str="itp"
rev=""
for c in str:   #rev=c+rev :i, ti, pti
    rev=c+rev
print(rev)

#example: count the character e
#ex: print the no. of vowels in abov string

#1)lower()
choice=input("Enter yes or no:").lower()
if choice=="yes":
    print("yes")

#2)upper
choice=input("Enter yes or no:").upper()
if choice=="yes":
    print("yes")

#3)strip : extra space hatata hai.
choice=input("Enter yes or no:").strip()
if choice=="yes":
    print("yes")
  
#4)replace method replace(old, new)
companyname="itpreneur"
c= companyname.replace("neur","nuer")
print(c)

#5)split method (list me convert karta hai) split using (,)

companyname="itpreneur,it,company"
company=companyname.split(",")
print(type(company))
print(company)
for i in company:
    print(i)
    
   
#5)split method (list me convert karta hai) split using (space)

companyname="itpreneur it company"
company=companyname.split(" ")
print(type(company))
print(company)
for i in company:
    print(i)


#6)join method (list ke elemenet ko join karta hai)
customer=["11","vaishanvi","vaishnavi@gmail.com"]
c=":".join(customer)
print(f"customer details:{c}")

#REGULAR EXPRESSION (matching pattern find karta hai)

#To extaract phone no from string
import re #re is regular expression (re ko yaha module bolenge)
str="this is my personal number 91-8010601619 , call me"
pattern = r"\d\d-\d\d\d\d\d\d\d\d\d\d" #str me no dhundne ke liye. d stands for digit
result=re.search(pattern,str)
if result:
    print(f"phone number : {result.group()}")
    
'''
#EX:
import re
text = "this is my email id  vaishnavi@gmail.com contact me"
#pattern: 3 digits, hyphen, 3 digits, hyphen, 4 digits
pattern = r"\w+\@\w+\.\w+"
match = re.search(pattern, text)
if match:
    print(f"found phone number: {match.group()}")
else:
    print("No match found.")
    
#EX:
import re
text = input("enter your email id:")
#pattern: 3 digits, hyphen, 3 digits, hyphen, 4 digits
pattern = r"\w+\@\w+\.\w+"
match = re.search(pattern, text)
if match:
    print(f"email id : {match.group()}") #group is use to display value
else:
    print("enter proper email id")
    

    











