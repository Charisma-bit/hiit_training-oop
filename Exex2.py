""""
Write a program that accepts inputs from the user and 
performs arithmetic operation using functions:

1. Create seperate functions that: add, Subtract, multiply,
and divide numbers passed to them as paramters and returns the result.

2. Collect two numbers from the user.
3. Use the functions to perform the computation.
4. Display the result of the operation.
"""

def add(num1, num2):
    return num1 + num2

def subtract(num1, num2):
    return num1 - num2

def multiply(num1, num2):
    return num1 * num2

def divide(num1, num2):
    return num1 / num2

a = input("Enter a number: ")
b = input("Enter another Number:")

x = float(a)
y = float(b)

sum_result = add(x, y)
rounded = round(sum_result, 2)
# print(f"The sum is: {sum_result:.3f}")
# print(f"Rounded: {rounded}")

print(f"The sum is: {add(x,y)}")
print(f"The product is: {multiply(x,y)}")

try:
    
print(f"The division is: {divide(x,y)}")
except ZerodivisionError:
    
    print("Cannot divide Zero")
    print(f"The difference is: {abs(subtract(x,y))}")


except Value Error:
    print("A value error occured")



