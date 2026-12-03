class vehicle:
    def vehicle_info(self):
        print("Inside vehicle class")

class car(vehicle):
    def car_info(self):
        print("Inside car class")

class Truck(vehicle):
    def truck_info(self):
        print("Inside truck class")

# sports car can inherits properties of vehicle and car
class sportsCar(car, Truck):
    def sports_car_info(self):
        print("Inside sportsCar class")

# create object
s_car = sportsCar()
s_car.vehicle_info()
s_car.car_info()
s_car.truck_info()
s_car.sports_car_info()                         