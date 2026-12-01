'''#Base class

class vehicle:
    def vehicle_info(self):
        print('Inside vehicle class')

# child class
class car(vehicle):
    def car_info(self):
        print("Inside car class")

# child class
class sports_car(car):
    def sports_car_info(self):
        print("Inside the sports car class")

s=sports_car()
s.vehicle_info()
s.car_info()
s.sports_car_info()''' 


'''class father:
    def father_info(self):
        print("This is father class")

class mother(father):
    def mother_info(self):
        print("This mother class")

class child(mother):
    def child_info(self):
        print("This is child class")

c = child()
c.father_info()
c.mother_info()
c.child_info()'''


class person:
    def person_info(self, name, age):
        print('Inside person class')
        print('Name:', name, 'Age:', age)

class company:
    def company_info(self, company_name, location):
        print('Inside company class')
        print('Name:', company_name, 'location:', location)


class Employee(person,company):
    def Employee_info(self, salary, skill):
        print('Inside Employee class')
        print('salary:', salary, 'skill:', skill)

emp = Employee()
emp.person_info('Gayatri',19)
emp.company_info('Google','Delhi')
emp.Employee_info(90000,'Python')


                    

