#Weight Conversion app.
#1 lbs is 0.45 kg.
weight = input("What is your weight")
unit = input("was the weight you typed above in lbs or kgs?")
if (unit.lower() == "lbs"): #if unit.upper() == "LBS"
    ConvertedWeight = float(weight)*0.45
    print ("Your weight in kgs" + str(ConvertedWeight))
else:
    ConvertedWeight = float(weight) / 0.45
    print("Your weight in kgs" + str(ConvertedWeight))