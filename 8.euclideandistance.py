import cmath
#Getting the values for first cordinate.
x1 = int(input("Enter x for first point: "))
y1 = int(input("Enter y for first point: "))

#same for the second cordinate
x2 = int(input("Enter x for first point: "))
y2 = int(input("Enter y for first point: "))

def distance(a,b,c,d):
    dis = (a-c)**2 + (b-d)**2
    squareroot = cmath.sqrt(dis)
    return squareroot

print(distance(x1,y1,x2,y2))