N =int(input("Enter Numbers :"))

reversed_num = 0

while N > 0 :
    r = N % 10
    reversed_num = reversed_num * 10 + r
    N = N//10

print("reversed value :", reversed_num)
