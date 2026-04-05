cart=[]
total_price=0
while True:
    opinion=input("Do you want to add an item to the cart (y for yes, n for no): ")
    if opinion=="y" :
        item = input("Enter the name of item you want to add to the cart: ")
        price_item = int(input("Enter the price of the item you added: "))
        quantity_item = int(input("Enter the quantity of item you added: "))
        cart_item = {"item":item , "price":price_item , "quantity":quantity_item}
        cart.append(cart_item)
        total_price += (price_item*quantity_item)
    elif opinion=="n" :
        print("Thank You.")
        break
    else: 
        print("Invalid response. Please try again.")

opt=input("What do you want to do" \
"(cart:c),(total price:tp) : ")
if opt=="c":
    for c in cart: 
        print(f"{c["item"]} : ₹{c["price"]*c["quantity"]}")
elif opt=="tp":
    print(f"total price : ₹{total_price}")