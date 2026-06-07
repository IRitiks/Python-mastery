#Getting impur from the user for celsius
x = float(input("Enter your celsius tempreture:"))

#Function for converting
def convert(x):
    f = (x*1.8)+32
    return f

print(convert(x),'F')