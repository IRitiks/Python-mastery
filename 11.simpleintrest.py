#taking the input of P,R,T from user
p = float(input("Enter your pricipal amount: "))
r = float(input("Enter the rate of intrest: "))
t = int(input("Enter time in months: "))

def simple_intrest(x,y,z):
    si = x*y*z/100
    return si

print(simple_intrest(p,r,t))