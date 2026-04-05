len_pass=int(input("Enter the lenght of password: "))
q_u=input("Do you want any upper case letter in the password(y for yes,n for no): ")
q_n=input("Do you want any number in the password(y for yes,n for no): ")

l_number=['1','2','3','4','5','6','7','8','9','0']
l_lower=['q','w','e','r','t','y','u','i','o','p','a','s','d','f','g','h','j','k','l','z','x','c','v','b','n','m']
l_upper=[name.upper() for name in l_lower]

import random

if (q_u.lower() == "y" ) and (q_n.lower() == "y" ) :
    n_u = random.randint(1,len_pass-1)
    n_temp = len_pass - n_u
    n_l = random.randint(1,n_temp-1)
    n_n = n_temp - n_l
    a=random.choices(l_upper, k=n_u)
    b=random.choices(l_lower, k=n_l)
    c=random.choices(l_number, k=n_n)
    sample=a+b+c
    random.shuffle(sample)
    password="".join(sample)
    print(password)

elif (q_u.lower() == "y" ) and (q_n.lower() == "n" )  :
    n_u=random.randint(1,len_pass-1)
    n_l= len_pass - n_u  
    a=random.choices(l_upper, k=n_u)
    b=random.choices(l_lower, k=n_l)
    sample=a+b
    random.shuffle(sample)
    password="".join(sample)
    print(password)

elif (q_u.lower() == "n") and (q_n.lower() == "y"):
    n_n=random.randint(1,len_pass-1)
    n_l=len_pass - n_n
    a=random.choices(l_number, k=n_n)
    b=random.choices(l_lower, k=n_l)
    sample=a+b
    random.shuffle(sample)
    password="".join(sample)
    print(password)

elif (q_u.lower() == "n" ) and (q_n.lower() == "n" )  :
    password="".join(random.choices( l_lower , k=len_pass ))
    print(password)