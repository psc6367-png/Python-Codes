today_date=int(input("Enter today's date: "))
today_month=int(input("Enter the current month: "))
today_year=int(input("Enter the current year: "))

date=int(input("Enter the date on which you were born: "))
month=int(input("Enter the month in which you were born: "))
year=int(input("Enter the year in which you were born: "))

y_in_month = (today_year - year)*12
m= (today_month - month)
if today_date<date:
    m-=1
total_month= y_in_month + m
d = (today_date - date) if today_date>=date   else (today_date - date +30)

age_year = int(total_month/12)
age_month = (total_month%12)
age_date = d

print(f"You are {age_year} year, {age_month} month and {age_date} days old.")