class bank_account():
    def __init__(self,account_name ,balance):

        self.account_name = account_name
        self.__balance = balance
        self.public_balance = balance

    def get_balance(self):
        return self.__balance


user1 = bank_account("mohamed", 900.000)

print(user1.account_name)
print(user1.public_balance)
print(user1.get_balance())

