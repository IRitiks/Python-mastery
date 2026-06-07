import math
#Getting input for radius and height
rad = float(input("Enter radius of cylinder in meters: "))
height = float(input("Enter height of cylinder meters: "))

def volume(a,b):
    v=math.pi*a**2*b/1000
    return v

vol= volume(rad,height)
print(vol,"liters")
#milk price calculation
print("Milk price", vol*40)

