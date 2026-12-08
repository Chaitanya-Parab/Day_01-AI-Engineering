a = float(input("Enter a number a: "))
b = float(input("Enter a number b: "))
o = input("Enter an operator (+, -, *, /, **): ")

if o == "+":
    print("The sum of the two numbers is:", a + b)
elif o == "-":
    print("The difference of the two numbers is:", a - b)
elif o == "*":
    print("The product of the two numbers is:", a * b)
elif o == "/":
    if b != 0:
        print("The division of the two numbers is:", a / b)
    else:
        print("Error: Division by zero is not allowed.")
elif o == "**":
    print("The exponentiation of the two numbers is:", a ** b)
else:
    print("Error: Invalid operator. Please use one of the following: +, -, *, /, **.")    
