print("============Welcome to Smart ATM===========")
name=input("Enter Your Name")
password=input("Enter Yourpassword")
if password==("8281"):
    print("Welcome Shoaib_Loading GUI")
else:
    print("Wrong Password")
print("UI Loaded")
money=int(input("Enter Money"))
withdrawl_amount=int(input("Enter Withdrawl Amount"))
if withdrawl_amount>money:
    print("Not Enough Money,Work Hard To Earn More")
if withdrawl_amount<money:
    print("Transaction Successful")
remaining_money=int(money)-int(withdrawl_amount)
print(remaining_money)