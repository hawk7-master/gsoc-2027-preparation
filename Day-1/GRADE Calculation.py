a = float(input("Enter english marks :"))
b = float(input("Enter Math marks :"))
c = float(input("Enter science marks :"))

if a > 100 or b > 100 or c > 100:
    print("invalid marks inputed")
    exit()

sum = a + b + c
total = 300
perc = (sum / total) * 100


if perc > 100:
     print("invalid marks inputed")

elif perc >= 80 :
    print("A GRADE")  

elif perc >= 60:
    print("B GRADE")

elif perc >= 40 :
    print("GRACED UP")

else :
    print("FAIL")