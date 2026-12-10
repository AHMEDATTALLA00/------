

class employee:

    def __init__(self,name,postion,salary):
        self.name=name
        self.postion=postion
        self.salary=salary

    def welcome(self):
        print("welcome", self.name)

employer1 = employee("mohamed","manger",25000)

employer1.welcome()
class developer(employee):
    def welcome(self):
        print("welcome", self.name)


developer1 = developer("ahmed", "backend", 25000)
developer1.welcome()

