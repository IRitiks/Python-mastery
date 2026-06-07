#Taking input of four digit number from user
given_Number = int(input("Enter your four digit number: "))
num= given_Number

#Reversing the number
a = num % 10
num = num//10

b = num % 10
num = num//10

c = num % 10 
d = num //10

#formula for reversing the number
new_num = 1000*a + 100*b + 10*c +d

print("Reversed number is: ",new_num)

#checking whether reversed number is same
if given_Number == new_num:
    print("True")
else:
    print("False")

#add the feature to enter only four digit by the user