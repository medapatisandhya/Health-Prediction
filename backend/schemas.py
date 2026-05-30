from pydantic import BaseModel, EmailStr, field_validator
from datetime import date

class PatientBase(BaseModel):
    full_name: str
    dob: date
    email: EmailStr
    glucose: float
    haemoglobin: float
    cholesterol: float

    @field_validator('glucose', 'haemoglobin', 'cholesterol')
    def validate_numbers(cls, value):
        if value < 0:
            raise ValueError('Values must be positive')
        return value

    @field_validator('dob')
    def validate_dob(cls, value):
        if value > date.today():
            raise ValueError('DOB cannot be future date')
        return value

class PatientCreate(PatientBase):
    pass

class PatientResponse(PatientBase):
    id: int
    remarks: str | None

    class Config:
        from_attributes = True