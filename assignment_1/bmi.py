name = input("whats ur name??") 
w= float(input(f"what is ur weight in kg, {name}"))
a= float (input (" and what about height?, tell me in meters... "))
b= (w/a**2)
print(f"{name}, from your measurements,we have found that your BMI is {round(b,2)} which means that") 
if b<= 16 :
    print(" oh no , severely underweight")
elif b>16 and b<=17 :
    print (" ur  very underweight, have to gain some weight")
elif b> 17 and b<=18.5 :
    print(" ur underweight , have to gain a little weight")
elif b> 18.5 and b<=24.5 :
    print(" ur normal weight, thats great")
elif 24.5<b<=30 :
    print( " ur overweight")
else :
    print( " ur obese, u fatty")
