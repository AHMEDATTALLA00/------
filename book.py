class Book:

    def __init__(self, title, author, color, year):
        self.title = title
        self.author = author
        self.color = color
        self.year = year

    def info(self):
        print("title: " + self.title)
        print("author: " + self.author)
        print("color: " + self.color)
        print("year: " + str(self.year))


book1 = Book("dune", "ahmed", "black", 1997)
book1.info()



