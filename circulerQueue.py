SIZE = 5
queue = [None] * SIZE
front = -1
rear = -1

while True:
    print("\nToll Plaza Circular Queue ")
    print("1. Vehicle Enter")
    print("2. Vehicle Exit")
    print("3. Display Queue")
    print("4. Exit")

    ch = int(input("Enter choice: "))

    if ch == 1:
        vehicle = input("Enter vehicle number: ")

        if (rear + 1) % SIZE == front:
            print("Queue Full! Vehicle must wait.")

        else:
            if front == -1:
                front = rear = 0
            else:
                rear = (rear + 1) % SIZE

            queue[rear] = vehicle
            print("Vehicle Added.")

    elif ch == 2:
        if front == -1:
            print("Queue Empty!")

        else:
            print("Vehicle Passed:", queue[front])

            if front == rear:
                front = rear = -1
            else:
                front = (front + 1) % SIZE

    elif ch == 3:
        if front == -1:
            print("Queue Empty!")

        else:
            i = front
            print("Vehicles in Queue:")

            while True:
                print(queue[i])

                if i == rear:
                    break

                i = (i + 1) % SIZE

    elif ch == 4:
        break

    else:
        print("Invalid Choice!")