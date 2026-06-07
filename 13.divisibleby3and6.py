#Taking the input from the user

num = int(input("Enter your number: "))

#checking if number is devisible by 3 and 6 both or not
if num % 3==0 and num%6==0:
    print("Number is divisible by both 3 and 6")
else:
    print("Number is not divisibel by both 3 and 6")