principle=float(input("Enter your principle amount: "))
rate=float(input("Enter the rate: "))
time=float(input("Enter the time: "))

SI=principle*rate*time
total_principle=principle+SI
print(f"The total simple intereset is {SI} and the principle has icreased from {principle} to {total_principle}.")