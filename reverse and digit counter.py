n = int(input("Enter a number :  "))
length = len(str(n))
print(f"Your number is {length} digit/s long.")
for i in range(n, 0, -1):
    print(i)