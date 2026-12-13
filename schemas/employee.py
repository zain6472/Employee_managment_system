from pydantic import BaseModel


class EmployeeCreate(BaseModel):
    name: str
    cnic: str
    phone: str
    city: str
    salary: float
    department: str
    is_active: bool


class EmployeeResponse(BaseModel):
    id: int
    name: str
    cnic: str
    phone: str
    city: str
    salary: float
    department: str
    is_active: bool

    model_config = {"from_attributes": True}