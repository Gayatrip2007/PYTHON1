try:
  num=int(input("Enter any number:"))
  result=100/num
  print("result",result)
except ZeroDivisionError:
  print("Please do not enter zero")
except ValueError:
  print("Please enter numeric value")
except NameError:
  print("variable is not declared..")
finally:
  print("in finally block")              