from maths_op.basic.calculate import calculate
from maths_op.basic.add import add
from maths_op.basic.sub import subtract
from maths_op.advance.mul import multiply
from maths_op.advance.div import divide

calculate()

print("Addition:", add(5, 3))
print("Subtraction:", subtract(10, 4))
print("Multiplication:", multiply(4, 2))
print("Division:", divide(10, 2))