s1=int(input("Enter your marks in english out of 100: "))
s2=int(input("Enter your marks in chemistry out of 100: "))
s3=int(input("Enter your marks in physics out of 100: "))
s4=int(input("Enter your marks in maths out of 100: "))
s5=int(input("Enter your marks in finearts out of 100: "))

total_marks=s1+s2+s3+s4+s5
percentage=round(total_marks/5 , 2)

if percentage>=90:
    grade="A"
elif percentage<90 and percentage>=80:
    grade="B"
elif percentage<80 and percentage>=70:
    grade="C"
elif percentage<70 and percentage>=40:
    grade="D"
elif percentage<40:
    grade="F"

if grade=="F":
    print(f"You have failed the exam and have got a grade of {grade} and percentage of {percentage} .")
else:
    print(f"You have passed the exam and have got a grade of {grade} and percentage of {percentage} .")
