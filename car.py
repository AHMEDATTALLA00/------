

class car:
    cars_numbers = 0

    def __init__(self, name, color):
        self.name = name
        self.color = color
        car.cars_numbers += 1

    def car_info(self):
        print(f"name:{self.name} color:{self.color}")


first_car = car("toyota", "white")
first_car.car_info()
print("toyota", car.cars_numbers)

