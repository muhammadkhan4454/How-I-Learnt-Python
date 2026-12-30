print("==============STUDENT____________PORTAL")
name=input("enter your name")
print("YOU'RE ENTERING YOUR STUDENT PORTAL")
math=int(input("ENTER YOUR MATH MARKS"))
english=int(input("ENTER YOUR ENGLISH MARKS"))
urdu=int(input("ENTER YOUR URDU MARKS"))
total=math + english + urdu
persentage=total/300 * 100
print("==========RESULT FINALLY FOUND")
print(total)
print(persentage)

if persentage >= 90:
    print("Grade: A+")

elif persentage >= 80:
    print("Grade: A")

elif persentage >= 70:
    print("Grade: B")

elif persentage >= 60:
    print("Grade: C")

elif persentage >= 50:
    print("Grade: D")

else:
    print("Grade: Fail")
