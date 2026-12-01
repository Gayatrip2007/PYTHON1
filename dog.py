
class Dog:
    def __init__(self, name, breed):
        self.name = name
        self.breed = breed

    def display(self):
        print("Dog Name:", self.name)
        print("Dog Breed:", self.breed)

d1 = Dog("Tommy", "Labrador")
d2 = Dog("Bruno", "German Shepherd")
d3 = Dog("Rocky", "Pug")
d4 = Dog("Max", "Golden Retriever")
d5 = Dog("Charlie", "Bulldog")

d1.display()
d2.display()
d3.display()
d4.display()
d5.display()