#calculator
def add(a,b):
    return a+b
def subtract(a,b):
    return a-b
def multiply(a,b):
    return a* b
def divide(a,b):
    if b == 0:
        return "SYNTAX ERROR"
    return a/b

print("SIMPLE CALCULATOR")
choice = (input("Choose whether to add, subtract, multiply or divide! , choice ="))
a = float(input("Enter first number "))
b = float(input("Enter second number "))
choice = choice.lower()

if choice == "add":
    print ("Result is:", add(a,b))
elif choice == "subtract":
    print ("Result is:", subtract(a,b))
elif choice == "multiply":
    print("Result is:", multiply(a,b))
elif choice == "divide":
    print ("Result is:", divide)
else:
    print("INVALID CHOICE!!")




