pos = int(input("Please enter a positive integer: "))

print("The factors of", pos, "are:")

for i in range(1, pos + 1):
    if pos % i == 0:
        print(i)