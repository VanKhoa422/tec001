def compute_bill(kWh):
    if kWh<=50:
        bill=kWh*1800
    if kWh>50 and kWh<=100:
        bill=90000+(kWh-50)*2000
    if kWh>100:
        bill=190000+(kWh-100)*2500
    return bill+bill*8/100
kWh=float(input("Enter your household's electricity usage this month: "))
if kWh<=0:
    print("Usage cannot be negative!")
else:
    print("Your electricity bill this month: ", compute_bill(kWh))