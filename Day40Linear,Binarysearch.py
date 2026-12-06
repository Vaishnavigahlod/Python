'''
#LINEAR SEARCH (it is best for unsorted data)

#Q)search an element from array called as linear search.
rno=[11,1,14,2,5]
r=int(input("Enter rno to be searched:"))
for i in range(len(rno)):
    if rno[i]==r:
        print(f"rno found at index :{i}")
        break
    elif i==(len(rno)-1):
        print("rno not found in list")
 '''       
#BINARY SEARCH (it is best for sorted data)
        
#Q)
#(flore division iss liye use kiya kyu ki point me value nhi cahiye)
        
arr=[12,10,3,7,2]
low=0
high=len(arr)-1
target=7
while(low<=high):
    middle=(low+high)//2
    
    if(arr[middle]==target):
        print("target num found at index:",middle)
        break
    elif (arr[middle]<target):
        low=middle + 1
    else:
        high=middle-1
        


        




