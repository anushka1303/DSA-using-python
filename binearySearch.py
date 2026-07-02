arr = [105, 210, 390, 450, 550, 600, 970]

target= int(input("Enter Target price: "))

low = 0
high = len(arr) - 1
found = False

while low <= high:
    mid = (low + high)

    if arr[mid] == target:
        print("Price found", mid)
        found = True
        break
    elif arr[mid] < target:
        low = mid + 1
    else:
        high = mid - 1

if not found:
    print("Price not found")