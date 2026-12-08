a = int(input("enter the year :"))

if a % 400 == 0 :
    print("it is leap year")

elif a % 100 == 0:
    print("it is not a leap year")

elif a % 4 == 0:
    print("it is a leap year")

else :
    print("not leap year")