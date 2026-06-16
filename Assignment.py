from Arithmetic import add, subtract, multiply, divide

print(MY_NAME)

try:
    a = float(input("Enter a Number: "))
    b = float(input("Enter another Number: "))
    
    print(f"The sum is: {add(a,b)}")
    print(f"The product is: {multiply(a,b)}")
    print(f"The division is: {divide(a,b)}")
    print(f"The difference is: {abs(subtract(a,b))}")
    
    
    
except ValueError:
    print("Error occured with Values entered")
