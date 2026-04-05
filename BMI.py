weight=float(input("Enter your weight in kg: "))
height=float(input("Enter your height in m: "))
BMI=weight/(height**2)
if(BMI<18.5):
    print(f"Your BMI is {BMI} and you are underweight.")
elif(BMI>18.5 and BMI<24.9):
    print(f"Your BMI is {BMI} and you are normal.")
elif(BMI>24.9 and BMI<30):
    print(f"Your BMI is {BMI} and you are overweight.")
else:
    print(f"Your BMI is {BMI} and you are obese.")