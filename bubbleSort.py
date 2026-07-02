arr = [64, 34, 25, 12, 22, 11, 90]
print()
n = len(arr)
       
for i in range(n):
    swapped = False
    for j in range(i,n):    
        if arr[i] > arr[j]:
            arr[j], arr[i] = arr[i], arr[j]
            swapped = True
                
        if not swapped:
            break

print(arr)