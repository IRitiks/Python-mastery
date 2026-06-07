#taking input from user.
num = int(input("Enter you number:"))

#function for checking armstrong number.
def armstrong(n):
    number = str(n)

    digits= len(number)
    output = 0

    for i in number:
        output += int(i)**digits
    return output

final = armstrong(num)

if num == final:
    print("The given number is an armstrong number.")
else:
    print("The given number is not an armstrong number.")