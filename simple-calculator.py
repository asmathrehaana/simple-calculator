# Simple Arithmetic Calculator

print(" Welcome to Simple Calculator") 
print("-----------------------------")
print("1. addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division") 

ch = int(input("Enter your choice: "))

x = float(input("Enter first number: "))
y = float(input("Enter second number: "))

if ch == 1:
    z = x+y
    print("The sum of two numbers is :", z) 

elif ch == 2:
    z = x-y
    print("The difference between two numbers is :", z)

elif ch == 3:
    z = x*y
    print("The product of two numbers is :", z)
 
elif ch == 4:
    if y != 0:
        z = x/y
        print("The Quotient of two numbers is :", z)
    else:
        print("Division by 0 is not allowed") 
else:
    print("Invalid choice! please enter from (1 to 4)")
    print("Thank you for using Simple Calculator")
    