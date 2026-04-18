# Program to check suitable temperature for clothes
temp = float(input("Enter the temperature:"))
if temp > 25:
    print("Wear light clothes")
elif temp < 15:
    print("Wear warm clothes")
else:
    print("The temperature is normal, so wear normal clothes")