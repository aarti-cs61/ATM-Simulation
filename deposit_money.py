import utils 
#from utils import transaction,balance
from datetime import datetime
def deposit():
    amt=int(input("Enter the amount of money to be deposited : "))
    global balance
    if (amt>0):
        utils.balance+=amt
        print("Deposited in your account successfully")
        utils.transaction.append({
        "type": "deposit",
        "amount": amt,
        "balance": utils.balance,
        "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")})
    else:
        print("Invalid amount entered")    


