name = "ahmed"
country = "egypt"
balance = 10000000

def get_balance():
    return "your balance is " + str(balance)
print(get_balance())


def deposit(money):
    
 if money < 0:
    print("you can't deposit negative money")
    return 

    global balance
    balance = balance + money
    return balance 
deposit(750)
print(balance)

def withdraw(money):
   if money < 0:
    return ("you can't withdraw negative money")
    
    global balance
    balance = balance - money
    return balance
   
withdraw(50000)

print(get_balance())

