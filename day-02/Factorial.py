N = int(input("Enater numerical value :"))

mult = 1

if N > 0 :
    for i in range (1 , N+1):
      mult *= i
    print(f"factorial of {N} is :" ,mult)

else :
    print("invalid input")