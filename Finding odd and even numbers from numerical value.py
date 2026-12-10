N =int(input("Enter a numerical value :"))


if N < 0 :
    print("invalid input")
    exit()

even_count = 0
odd_count = 0


for i in range (1, N+1):
    if i % 2 == 0:
     
     even_count += i

else :

    odd_count += i

print("Even numbers:", even_count )
print("Odd numbers :", odd_count )    