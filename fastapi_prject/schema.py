from pydantic import BaseModel

class EmployeeCreate(BaseModel):
    FirstName: str
    Email: str
    Salary: float



class EmployeeResponse(EmployeeCreate):
    EmployeeID: int
    class config:
        from_attributes = True    