def inch_cm():
    inch=0.0
    while inch>=0:
        inch=float(input("Insert your inches:"))
        if inch<0:
            break
        cm=inch*2.54
        print("It is ", cm, "centimetre.")
inch_cm()