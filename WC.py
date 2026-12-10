weight = float(input("enter your weight :"))
unit = input("kilograms or pounds? (K or L ): ")
if unit == "k":
    weight = weight * 2.205
    unit = "Lbs."
    print(f"your weight is : {round(weight, 1)} {unit}")
elif unit == "l":
    weight = weight / 2.205
    unit = "Kgs."
    print(f"your weight is : {round(weight, 1)} {unit}")
else:
    print(f"{unit} was not valid")

