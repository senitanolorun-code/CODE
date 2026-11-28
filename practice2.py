weight = float(input("enter your weight :"))
value = input("[K]g or [L]bs: ")
if value.upper() == "K" : 
    weight *= 2.205
    print("weight in pounds: " , weight)
elif value.upper() == "L":
    weight /=2.205
    print ("weight in kilograms: " ,weight)
 