balance = 5000
def show_menu ():
    print("ATM services")
    print("FOR CHECKING YOUR BALANCE CHOOSE 1")
    print("FOR DEPOSIT CHOOSE 2")
    print("FOR WITHDRAW CHOOSE 3")
    print("FOR EXIT CHOOSE 4")

while True :
    show_menu()

    choice =int(input("Choose a service: "))

    if choice == 1:
        
        print(f"Your Balance is {balance} ")

    elif choice == 2:
       
        deposit =int(input("Enter your Amount of Depositing:"))
        
        if deposit > 0:
            balance += deposit 
            print(f"you have deposited {deposit} amount, \n Now your current balance is {balance} ")

        else :
           print("invalid input")

    elif choice == 3:
       
        withdraw =int(input("Enter your withdraw amount :"))
        if withdraw <= 0:
            print("Invalid amount")
        elif withdraw > balance:
            print("insufficient balance")

        else : 
         balance -= withdraw
         print(f"you have withdrw {withdraw} amount succesfully, yor current balance is {balance}")
     
    
    elif choice == 4:
       
        print("Thank you for visiting our ATM")
        break

    else :
        print("invalid choice choose 1 to 4 services")



    