import utils 
from datetime import datetime
def withdraw():
    amount=int(input("Enter amount of money to be withdrawn : "))
    global balance
    if(amount>utils.balance):
        print("Unsufficient Balance...!")    
    else:
        utils.balance-=amount
        print("Money withdrwan successfully")
        utils.transaction.append({
        "type": "withdrawn",
        "amount": amount,
        "balance": utils.balance,
        "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")})
    
