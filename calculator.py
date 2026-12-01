class calculator:
    
    def __init__(self, a, b):
        self.a = a
        self.b = b
    
    
    def add(self):
        print("Addition:",self.a + self.b)
    
    def sub(self): 
        print("Subtraction:",self.a - self.b)

    def div(self):
        print("Division:",self.a / self.b )

    def mul(self):
        print("Multiplication:",self.a * self.b)

c1 = calculator(20,10)

c1.add()
c1.sub()
c1.div()
c1.mul()

 