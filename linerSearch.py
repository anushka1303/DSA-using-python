list1= [21,45,56,32,67,23]

key = int(input("Enter Spam id: "))

found = False

for i in range(len(list1)):
    if list1[i] == key:
        print("Spam id found at", i+1)
        found = True
        break

if not found:
    print("Spam id  not found")