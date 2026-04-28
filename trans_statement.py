from utils import transaction

def statement():
    for i in transaction:
        print(f"{i['time']} | {i['type']} | Rs.{i['amount']} | Bal: {i['balance']}")
    if not transaction:
        print("No transactions yet")    