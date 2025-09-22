x=ord(input("enter the alphabet- "))

for i in range(x,91+1):
    for y in range(x,i):
        print(chr(y),end=" ")

    print("\n")
