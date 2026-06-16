"""
Write a Pyhton Program that ask the user for two numbers and:
Decide if one is greater than the other and which one is greater.
Decide if the are equal.
Print the results.
"""
num1 = input("Enter the first numer:")
num2 = input("Enter the second number")



num_1 = input("Enter a number:")
num_2 = input("Enter another number:")

if num_1.isdigit() and num_2.isdigit():
    con_num1 = int(num_1)
    conv_num2 = int(num_2)
    
    if conv_num1 > conv_num2:
        print(f"{conv_num1} is greater")
    elif conv_num1 < conv_num2:
        print(f"{conv_num2} is greater")
        
    else:
        print(f"The numbers are equal")
        
        
else:
    print("Only Numbers are required")