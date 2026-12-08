# print odd numbers from 1 to 20
for i in range(1, 21):
    if i % 2 != 0:
        print(i)

# print the table of 57

for i in range(1, 11):
    print(f"57 x {i} = {57 * i}")

# print all multiples of 3 from 1 to 50 but skip 15

for i in range(1, 51):
    if i % 3 == 0 and i != 15:
        print(i)

# take two integers a and b as input, find and print the first number between 1 and 1000 that is divisible by both a and b
a = int(input("Enter the first integer a: "))
b = int(input("Enter the second integer b: "))

for i in range(1, 1001):
    if i % a == 0 and i % b == 0:
        print(f"The first number between 1 and 1000 that is divisible by both {a} and {b} is: {i}")
        break