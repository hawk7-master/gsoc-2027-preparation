name =input("Enter your name :")
enrollement =input("Enter your Enrollment No. :")

a = float(input("Enter marks of English :"))
b = float(input("Enter marks of maths :"))
c = float(input("Enter marks of science :"))
d = float(input("Enter marks of gujarati :"))
e = float(input("Enter marks of hindi :"))

print(f"Hello {name} you gotmaaz")

if a > 100 or b > 100 or c > 100 or d > 100 or e > 100 :
    print(f"{name} you have filled invalid marks input, \n recheck inputed marks")
    exit()

total = 500
sum = a+b+c+d+e
perc = (sum/total) * 100
 
if perc >= 80:
    print(" A Grade")

elif perc >= 70 :
    print("B Grade")

elif perc >= 50:
    print("C Grade")

elif perc >= 40:
    print("D Grade")

else :
    print("Fail")

    