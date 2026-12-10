unit = input(" is this temperature in celsius or farenheit (C/F): ")
temp = float(input("enter the temperatuer : "))
if  unit == "C":
    temp = round((9 * temp) / 5 + 32 , 1)
    print(f"the temperature in farenheit is : {temp} F ")
elif unit == "F":
    temp = round((temp - 32) * 5 / 9, 1)
    print(f"the temperature in celsius is : {temp}C")
else:
    print(f"{unit} is an invalid unit of measurement")