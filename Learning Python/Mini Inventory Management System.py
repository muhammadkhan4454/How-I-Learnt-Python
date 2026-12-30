print("----------------HELLO USER-------------")
list=["laptop","RTX 5090","NEMOTRON 3 ULTRA"]
new_item=(input("ENTER A NEW ITEM"))
print(new_item)
list.append(new_item)
print("YOUR ITEMS ARE")
for item in list:
    print(item)
another_item=(input("WOULD YOU LIKE TO HAWE ANYTHING MORE?"))
if another_item=="yes":
    print("SORRY THE SYSTEM IS UNDER WORK")
else:
    print("THANKS FOR SHOPPING")
number_of_list_to_show=len(list)
print("YOUR ITEMS ARE",number_of_list_to_show)
print("THANKS FOR SHOPPING AGAIN WE WILL ADD THE PAYMENT FEATURE LATER")