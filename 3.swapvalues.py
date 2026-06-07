#getting input from the user
a = int(input("Enter your first number: "))
b = int(input("Enter your second number: "))

#declaring a temprorary variable temp to swap the value
temp = a
a = b
b = temp

#printing the swaped value
print("Value of a is: ", a)
print("Value of b is: ", b)