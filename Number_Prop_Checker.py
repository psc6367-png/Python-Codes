# Ask for a number and tell everything about it.
# What to build:

# Is it even or odd?
# Is it prime?
# Is it a perfect square?
# Print its factors

n=int(input("Enter the number of your liking:"))

def even_or_odd():
    if(n%2==0):
        print(f"{n} is an even number.")
    else:
        print(f"{n} is an odd number.")

def prime():
    for i in range(2,n):
        if n%i==0:
            print(f"{n} is not a prime number.")
            break
    else:    
        print(f"{n} is a prime number.")

def square_checker():
    sqr=n**.5
    if(int(sqr)==sqr):
        print(f"{n} is a perfect square.")
    else:
        print(f"{n} is not a perfect square.")

def factor():
    l=[]
    for i in range(1,n+1):
        if(n%i==0):
            l.append(i)
        else:
            continue
    print(f"List of factors of {n} is: {l}")

