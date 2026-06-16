"""
Write a progarm that allows the user to perform
basic banking options, e.g:

Select an option:
1. For balance
2. For recharge
3. For transfer

it asks the user if they want to perform another transaction
after completing one.
Ther should be a default balance as the start of the transaction that
gets deducted as the transaction is performed.
"""

# Default account balance

print("Welcome to banking app......")
print(".........................")
print("1 for balance")
print("2 for recharge")
print("3 for transfer")


balance = 5000

another_transaction = True

while another_transaction:
    print(".........................")
    print("1 for balance")
    print("2 for recharge")
    op_code = input(": ")
    if op_code == "1":
        print(f"Your balance is: {balance}")
        
    # perform recharge
    elif op_code == "2":
        phone_number = input("Enter the phone number: ")
        amount = input("Enter the recharge amount: ")
        balance = balance - int(amount)
        print("Recharge Successful")
        
        
    another = input("Do you want to perform another transaction?\n 1 - Yes \n 2- No ")
    if another == "1":
        another_transaction = True
    else:
        another_transaction = False
        




    
    

