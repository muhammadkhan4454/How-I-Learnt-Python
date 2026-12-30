print("---------------------Shopping Basket------------------------")
name=print(input("ENTER YOUR NAME"))
print("HI,")
print(name)
first_item=int(input("ENTER FIRST ITEM MONEY"))
sekond_item=int(input("ENTER 2ND ITEM MONEY"))
third_item=int(input("ENTER THIRD ITEM MONEY"))
total_bill=int(first_item)+int(sekond_item)+int(third_item)
print(total_bill)
if total_bill>=10000:
    print(total_bill*0.20-total_bill)
elif total_bill>=5000:
    print(total_bill*0.10-total_bill)
elif total_bill>=2000:
    print(total_bill*0.05-total_bill)
else:
    print("AMOUNT NOT ENOUGH FOR DISKOUNT BETTER FATE NEXT TIME")
user_money=print(int(input("HOW MANY PKR ARE YOU HANDING ME")))
if user_money==total_bill:
    print("GOOD USER")
else:
    print("GET LOST SQUIDWARD")
money_to_tell_user=total_bill-user_money
print(money_to_tell_user)
print("THANKS FOR USING OUR MART")

    