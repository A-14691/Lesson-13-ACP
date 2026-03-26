rowSize=int(input("Enter the number of rows you want: "))
for i in range (1, rowSize + 1):
    
    for j in range(rowSize - i):
        print(" ", end=" ")
    
    for j in range(i):
        print("*", end=" ")
    
    print()