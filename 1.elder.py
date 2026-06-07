#Input for ages
first = int(input("Enter first person's age:"))

second = int(input("Enter second person's age:"))

third = int(input("Enter third person's age:"))

#Function for comparisioning the ages
def elder(x,y,z):
    if x >= y and x >= z:
        return("First age is greatest.",first)

    elif y >= x and y >= z:
        return("Second age is greatest.", second)

    else:
        return("Third age is greatest.", third)

    
#Printing the function
print(elder(first, second, third))


#Pythonic way
'''
first = int(input("Enter first person's age: "))
second = int(input("Enter second person's age: "))
third = int(input("Enter third person's age: "))

print("Greatest age is:", max(first, second, third))
'''