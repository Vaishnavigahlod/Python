'''
#LAMDA FUNCTION: SYNTAX: lamda arguments:expression
                      #lamda x,y :x+y
#it is use for one liner function, no need for def statement and function name, single expression, inline use

#example:

#for addition
add =lambda x,y : x+y
print(add(2,3))

#for substraction
sub =lambda a,b : a-b
print(sub(3,1))

#want input from user
mul=lambda x,y :x*y
n1=int(input("enter number 1:"))
n2=int(input("enter number 2:"))
result=mul(n1,n2)
print(f"multiplication :{result}")

#for division
div=lambda p,q :p/q
num1=int(input("enter number 1:"))
num2=int(input("enter number 2:"))
result=div(num1,num2)
print(f"division :{result}")

#square of a number
sq=lambda x:x**2
n1=int(input("enter number 1:"))
result=sq(n1)
print(f"square of a number :{result}")

#cube of a number
#square of a number
cube=lambda x:x**3
n1=int(input("enter number 1:"))
result=cube(n1)
print(f"cube of a number :{result}")


# **********************String concatenation*****************************************************************
#concatinate 2 string
fullname = lambda fn,ln:fn +" "+ln
print(fullname("vaishnavi","gahlod"))

#*******************check Even or Odd #lambda function check number is even or odd***************************
result=lambda x : x%2==0
print(result(5))
print(result(6))

#*************Conditional Expression: lambda function return the largest of two number***********************
result = lambda x,y :x if x>y else y
print(f"greater is :{result(5,4)}")
print(f"greater is :{result(1,4)}")

#******************string length: a lambda function to return the length of string****************************
l=lambda s :len(s)
print("length",l("itpreneur"))

l1=lambda a :len(a)
print("length", l1("vaishnavigahlod"))

#****************************************multiply three number************************************************


#****************************************Positive or negative***********************************************
result = lambda n :"positive" if n>0 else "negative"
print(result(-12))
print(result(9))

#****************************************map function*********************************************************
#map function in python applies a given function map return object to each item in an iterable( list, tuple)
#syntax: map(function, iterable,...) (no ke square denga)
res=lambda n:n*n
num=[1,2,3]
result=list(map(res,num))
print(result)

#ex: lambda function to add corresponding elements from two list
#(addition karenga dono list ke no ki like(1+4, 2+5, 3+6)
number1 = [1,2,3]
number2 = [4,5,6]
result = list(map(lambda x,y: x+y, number1,number2))
print(result)

#****************************FILTER FUNCTION*****************************************************************
#the filter() is use to filter elements from an iterable list
#ex: filter even no from iterable
num=[1,2,3,4,5,6,7,8]
result=list(filter(lambda x:x%2==0, num))
print(result)
'''
#************************SORTED FUNCTION*******************************************************************
#in python it is used to sort an iterable and return a new sorted list
#ex:sort even no from iterable
num=[11,2,3,4,15,6,7,8]
print(f"before sorting :{num}")
num.sort()
print(f"after sorting :{num}")

#ex:
numbers=[11,2,3,4,15,6,7,8]
sorted_numbers=sorted(numbers)
print(f"numbers :{numbers}")

print(f"after sorting :{sorted_numbers}")

#ex: reverse for assending to descending order
numbers=[11,2,3,4,15,6,7,8]
sorted_numbers=sorted(numbers,reverse=True)
print(f"numbers :{numbers}")
print(f"after sorting :{sorted_numbers}")

#ex:
words=["banana","apple","chery"]
sorted_words=sorted(words)
print(sorted_words)

#ex)sort the list with length of fruits using key in sorted method(sorting on length,length ke hisab se sort kar rha hai)
words = ["banana","apple","pineapple","cherry","kiwi"]
sorted_words = sorted(words, key=lambda x:len(x))
print(sorted_words)

#ex: (same example but bade se chota)
words = ["banana","apple","pineapple","cherry","kiwi"]
sorted_words = sorted(words, key=lambda x:len(x), reverse=True)
print(sorted_words)

#ex)sort a list of dictionary by a specific key:(ascending to descending)
people=[{"name":"alice","age":25},{"name":"bob","age":19},{"name":"charli","age":20}]
sorted_people = sorted(people, key=lambda x: x["age"])
print(sorted_people)

#ex)sort a list of dictionary by a specific key:(descending to ascending)
people=[{"name":"alice","age":25},{"name":"bob","age":19},{"name":"charli","age":20}]
sorted_people = sorted(people, key=lambda x: x["age"], reverse=True)
print(sorted_people)











