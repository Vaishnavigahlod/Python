#Operation on data structures

#1. Core Operations: Traversing, Insertion, & Deletion
#These three operations form the foundation of interacting with almost any data structure (like arrays or lists).
#Traversing
#Traversing means visiting every element in a data structure exactly once to read or process its data.

# 1)Example: Printing every item in a list
fruits = ["apple", "banana", "cherry"]
 
for fruit in fruits:
    print(fruit)
Insertion
Insertion is the process of adding a new element into a data structure at a specific position.

· At the end: Efficient, as elements don't need to shift.

· In the middle/beginning: Requires shifting subsequent elements to make room.

Python
numbers = [10, 20, 30, 40]
 
# Inserting at the end
numbers.append(50)  # [10, 20, 30, 40, 50]
 
# Inserting at a specific index (Index 1)
numbers.insert(1, 15)  # [10, 15, 20, 30, 40, 50]
Deletion
Deletion is the process of removing an existing element from a data structure. Like insertion, deleting from the middle requires shifting elements to fill the gap.
Python
numbers = [10, 15, 20, 30, 40]
 
# Removing by value
numbers.remove(15)  # [10, 20, 30, 40]
 
# Removing by index (returns the removed value)
removed_val = numbers.pop(1)  # Removes 20; numbers is now [10, 30, 40]
2. Searching Algorithms
Searching is the process of finding the location (index) of a target element within a data structure.
Linear Search

· How it works: Starts from the beginning and checks every single element sequentially until the target is found or the end is reached.

· Best for: Unsorted data.

Python
def linear_search(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i  # Return the index if found
    return -1  # Return -1 if not found
 
# Example
data = [4, 2, 9, 7, 5]
print(linear_search(data, 7))  # Output: 3
 
rno=[11,1,14,2,5]
r=int(input("enter rno to be searched"))
 
for i in range(len(rno)):
    if rno[i]==r:
        print(f"rno found at index :{i}")
        break
    elif i==(len(rno)-1):
        print("rno not found in list")



