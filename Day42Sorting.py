'''
#1)BUBBLE SORT

arr=[5,6,3,8,7]
n=len(arr)
for i in range(n):
    for j in range(0, n - i - 1):
        if arr[j] > arr[j + 1]:
            arr[j], arr[j + 1] = arr[j + 1], arr[j]
            
print(arr)
'''
#2)SELECTION SORT - repitadely find smallest element from unsorted part.

#EX)
arr=[25,12,11,10,9]
n=len(arr)
for i in range(n):
    #assume current index has minimum element
    min_index=i
    #find actual minimum element
    for j in range (i+1,n):
        if arr[j]<arr[min_index]:
            min_index=j
    arr[i], arr[min_index]=arr[min_index],arr[i]
        #swap the element
print("sorted list")
print(arr)
             
             