class BalanceException(Exception):
    pass

def checkbalance():
    money = 10000
    withdraw = 9000
    try:

        balance = money - withdraw
        if(balance <= 500):
            raise BalanceException('Balance is low')
        print(balance)
    except BalanceException as be:
        print(be)

checkbalance()
