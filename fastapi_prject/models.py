from sqlalchemy import column, Integer, String, Float
from database import Base

class Employee(Base):
    __tablename__ = "employees"

    EmployeeID = column(Integer, primary_key=True)
    FirstName = column(String(50))
    Email = column(String(50),unique=True)
    salary = column(Float)
    