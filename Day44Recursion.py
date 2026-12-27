'''
#1)RECURSION: function ke andar ke function ko bulana is called recursion.

#1)Ex:
def fact(n):                       #5*fact(4)
    if n<=1:                       #5*(4*fact(3))
        return 1                   #5*(4*(3*fact(2)))
    else:                          #5*(4*(3*(2*fact(1))))
        return n*fact(n-1)         #5*(4*(3*(2*1)))
    
result=fact(3)                     #5*(4*(3*2))
print(f"factoral is  {result}")    #5*(4*6)
                                   #5*24
                                   #120


#2)Identity Operator (is or is not)
#==
l1=[1,2,3]
l2=[1,2,3]
l3=l1
print(l1 == l2)
print(l1 is l2) #it gives memory address
print(l1 is l3)
print(l1 is not l2)
print("---------------------------------------------------")
print(id(l1))
print(id(l2))
print(id(l3))


#EX:
n1=512
n2=512
print(id(n1))
print(id(n2))
print(n1 is n2)

#3)MEMBERSHIP OPERATOR  :always return true or false.

#example of membership operator in
course= ["java","html","python"]
c=input("Enter course to search in list:")
result = c in course
if result==True:
    print("course is available")
else:
    print("course is not available")
    
#example of membership operator not in
course= ["java","html","python"]
c=input("Enter course to search in list:")
result = c not in course
if result==True:
    print("course is not available")
else:
    print("course is available")
  
#example of membership operator with string.
fullname=input("Enter your full name:")
fn=input("Enter string to search:")
result=fn in fullname
print(result)
if result:
    print("substring found")
else:
    print("not found")

#example of membership operator with list, tuple and set.
    
#membership operator with dictionary and range.

student={"rno":123, "name":"vaishnavi"}
s=input("enter key to search:")
result =s in student
if result:
    print("key is found")
    r=student[s]
    print(r)
else:
    print("key not found")


#ex:for value
student={"rno":123, "name":"vaishnavi"}
s=input("enter value to search:")
result =s in student.values()
if result:
    print("value is found")    
else:
    print("value not found")
'''
#4)Range
    
result=4 in range(1,10)
print(result)

#ex:
result=4 in range(1,10,2)
print(result)
 

