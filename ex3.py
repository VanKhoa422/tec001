max_temp=0
min_temp=0
sum_temp=0
temp_day=0
while 1==1:
    try:
        temp=float(input("Insert your daily temperature: "))

    except:
        print('Invalid input!')



Write a program that repeatedly asks the user for daily temperatures in °C until the user types done. Then print the count, the average, the highest and the lowest temperature.

If the input is not a number, print Invalid input and ask again.
If the temperature is below -50 or above 60, print Out of range and ignore it.
If no valid temperature was entered, print No data entered.
 

Requirement: use a while True loop with break, and try / except with continue for bad input. Do not use lists, or the built-in max(), min() or sum().