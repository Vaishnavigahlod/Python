'''
#GENERATOR  :generator expression in python is a concise way to create a generator object,
#which allow you to generate insted of list .it will generate a value one at a time.

#EX : generator expression example
#syntax ->exprssion for item in iterable
result=(j for j in range(1,6))

print(next(result)) # 1 baar me bas ek hi output no denga iss liye sab ke liye alag likha hai 1
print("generating new value")
print(next(result)) #2
print(next(result)) #3
print(next(result)) #4
print(next(result)) #5

#EX: generator expression example
result = (v*2 for v in range(1,6))

print(next(result))
print("generating new value")
print(next(result))
print(next(result))
print(next(result))
print(next(result))

#EX: generator expression example
result = (v**2 for v in range(1,6))

print(next(result))
print("generating new value")
print(next(result))
print(next(result))
print(next(result))
print(next(result))

#EX: generator expression example
result = (v*2 for v in range(1,6))
for i in result:
    print(i)
 '''   
#YIELD
    #yeild is a keyword which is used in function and it turn into genreator.
def counter(n):
    while n>0:
        yield n
        n -= 1
result=counter(5)
print(next(result))
print(next(result))
print(next(result))
print(next(result))
print(next(result))

#Odd numbers from 1 to 10

odd=(x for x in range(1,11) if x%2 !=0)
for o in odd:
    print(o)


#Even numbers from 1 to 10

odd=(x for x in range(1,11) if x%2 ==0)
for o in odd:
    print(o)

#list comprehension
list=[x for x in range(1,11) if x%2 ==0]
for o in odd:
    print(o)
    

    
    







