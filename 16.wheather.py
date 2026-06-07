#taking input of temperature and humidity
temp = int(input("Enter the tempreture: "))
humidity = int(input("Enter the humidity percentage: "))

#writing the conditional statement for the wheather prediction
if temp >= 30 and humidity >= 90:
    print("Wheather is Hot and Humid.")
elif temp >= 30 and humidity < 90:
    print("Wheather is Hot.")
elif temp < 30 and humidity >= 90:
    print("Wheather is Cool and Humid.")
elif temp < 30 and humidity < 90:
    print("Wheather is Cool.")