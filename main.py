from deposit_money import deposit
from withdraw_money import withdraw
from display_balance import display
from trans_statement import statement
from utils import acc_num,name
nm=input("Enter you name : ")
acc=input("Kindly enter you account no: ")
name.append(nm)
acc_num.append(acc)
print(" **********Welcome ",nm,"**********") 
def atm():
    while True:
        print("Kindly pick any one option    ")
        print("\n1. Display Balance")
        print("2. Deposit Money " )
        print("3. Withdraw Money")
        print("4. Transaction statement")
        print("5. Exit")
        choice = int(input("Enter your choice: "))
        
        if choice==1:  
            display()
        elif choice==2:
            deposit()
        elif choice==3:
            withdraw()
        elif choice==4: 
            statement()
        elif choice==5: 
            print("Thank you for visiting")
            break
        else:
            print("Invalid choice")        
atm()