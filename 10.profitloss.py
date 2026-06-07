#taking input from user
buy = float(input("Enter buying price: "))

sell = float(input("Enter selling price: "))

#conditional for finding profit and loss
if sell-buy>=0:
    print("Congrutulations you got the profit.")
else:
    print("Sorry you got the loss.")