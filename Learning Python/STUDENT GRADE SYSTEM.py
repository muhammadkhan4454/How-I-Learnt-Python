print("-------------------------HELLO STUDENT----------------")
student_name=input("ENTER YOUR NAME")
print("Hi",student_name)
student_age=int(input("Enter YOUR AGE AND DONT DARE BE UNDER 15"))
if student_age<15:
    print("NOT ELIGIBLE BUT NISE TRY")
else:
    print("GOOD YOU ARE 15")
maths=int(input("ENTER YOUR MATH MARKS"))
if maths>100:
    print("FAILED TRY OF EXTRA MARKS")
else:
    print("NOT A BOT")
urdu=int(input("ENTER YOUR URDU MARKS"))
if urdu>100:
    print("FAILED TRY OF EXTRA MARKS")
else:
    print("NOT A BOT")
english=int(input("ENTER YOUR ENGLISH MARKS"))
if english>100:
    print("FAILED TRY OF EXTRA MARKS")
else:
    print("NOT A BOT")
total_marks=int(maths+urdu+english)
print(total_marks)
persentage=total_marks/300*100
print(persentage)
if persentage>=90:
    print("muft ki parhai")
elif persentage>=80:
    print("thore se pese maaf")
else: 
    print("muft kya pese dekar bhi nahi parhne denge")
print("hamare yahan esa hi hota hai")
