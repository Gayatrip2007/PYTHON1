
class Car:
    def __init__(self, name, brand, color, year):
        self.name = name
        self.brand = brand
        self.color = color
        self.year = year

    def display(self):
        print("Car Name:", self.name)
        print("Brand:", self.brand)
        print("Color:", self.color)
        print("Year:", self.year)

        if self.year < 2000:
            print(self.name, "should go in scrap.")

c1 = Car("Swift", "Maruti", "Red", 2015)
c2 = Car("Civic", "Honda", "Black", 1998)
c3 = Car("Fortuner", "Toyota", "White", 2022)

c1.display()
print()
c2.display()
print()
c3.display()