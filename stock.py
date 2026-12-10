class product:
    def __init__(self, name, price, stock):
        self.name = name
        self.price = price
        self.stock = stock

    def info(self):
        print(f"{self.name}, price:{self.price}, stock:{self.stock}")

    def calculate_total_price(self):
        return self.price * self.stock


class book(product):
    def __init__(self, name, price, stock, author):
        super().__init__(name, price, stock)
        self.author = author

    def info(self):
        print(f"{self.name}, price:{self.price}, stock:{self.stock}, author:{self.author}")


class clothes(product):
    def __init__(self, name, price, stock, color, size):
        super().__init__(name, price, stock)
        self.size = size
        self.color = color

    def info(self):
        print(f"{self.name}, price:{self.price}, stock:{self.stock}, size:{self.size}")


books = book("harryboter", 20, 1997, "ahmed")
books.info()


clothing_item = clothes("shirt",25,900,"white","large")
clothing_item.info()  
 # pyright: ignore[reportUnusedExpression]
        