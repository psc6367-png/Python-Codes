import random

def rolling(i):
    roll=random.randint(1,6)
    suffix="st" if i==1 else "nd" if i==2 else "rd" if i==3 else "th"
    print(" "*20 +f"{i}{suffix} roll: {roll}")
    return roll
    

no=int(input("Enter the number of time you want to roll the dice: "))
sep = "="*51
result=[]
print(sep)
print("                   DICE  ROLLING")
print(sep)
for i in range(1,no+1):
    result.append(rolling(i))
print(sep)
print("                      SUMMARY")
print(sep)
print(f"        Total number of rolls  : {len(result)}")
print(f"        Highest roll           : {max(result)}")
print(f"        Lowest roll            : {min(result)}")
print(f"        Average roll           : {sum(result)/len(result)}")