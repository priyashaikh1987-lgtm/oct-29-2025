units = int(input("pese enter number of units comusied"))
if units < 50:
    ammount = units * 2.75
    surcharge = 25
elif units < 100:
    ammount = 130 + ((units - 50)* 3.25)
    surcharge = 35
elif units <= 200:
    ammount = 130 + 162.50 +((units - 100)*5.26)
    surcharge = 45
else:
    ammount = 130 + 162.50 + 526 +((units - 200)* 8.45)
    surcharge = 75
total_ammount = ammount + surcharge
print(total_ammount)