#Getting the input form the user
num = int(input("Enter your number: "))

#conditional for odd even
if num%2 == 0:
    print("Number is even.")
else:
    print("Number is odd.")

#using lambda function
lambda x: x%==0 