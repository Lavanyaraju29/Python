#builtin function
arr=[6,4,2,7,1,8]
arr.sort() #O(n log n)
print(arr[-2])  #O(1)

#O(n log n)+O(1)=O(n log n)

#without builtin
arr=[6,4,2,7,1,8]
largest=arr[0]  #O(1)
for num in arr: #O(n)
    if num>largest:
        largest=num   
second=arr[0]   #O(1)
for num in arr:  #O(n)
    if num > second and num < largest:
        second=num  
print(second)  #O(1)

#O(1)+ O(n)+ O(1)+ O(n)+ O(1)
#O(n)+O(n)=O(2n)
#O(n)

#optimized approach
arr=[6,7,3,4,2,1]
largest=float('-inf') #O(1)
second=float('-inf')  #O(1)
for num in arr:
    if num > largest:
        second=largest
        largest=num  
    elif num > second and num!=largest:
        second=num #O(n)
print(second) #O(1)

#O(n)

            

