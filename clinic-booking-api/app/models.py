from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import date, time, datetime

# Patient Models
class PatientBase(BaseModel):
    first_name: str
    last_name: str
    email: EmailStr
    phone: Optional[str] = None
    date_of_birth: date
    address: Optional[str] = None
    emergency_contact_name: Optional[str] = None
    emergency_contact_phone: Optional[str] = None

class PatientCreate(PatientBase):
    pass

class PatientUpdate(BaseModel):
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    phone: Optional[str] = None
    address: Optional[str] = None
    emergency_contact_name: Optional[str] = None
    emergency_contact_phone: Optional[str] = None

class Patient(PatientBase):
    patient_id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

# Doctor Models
class DoctorBase(BaseModel):
    first_name: str
    last_name: str
    email: EmailStr
    phone: Optional[str] = None
    specialization: str
    license_number: str
    years_of_experience: Optional[int] = None
    consultation_fee: float
    is_available: bool = True

class DoctorCreate(DoctorBase):
    pass

class DoctorUpdate(BaseModel):
    phone: Optional[str] = None
    years_of_experience: Optional[int] = None
    consultation_fee: Optional[float] = None
    is_available: Optional[bool] = None

class Doctor(DoctorBase):
    doctor_id: int
    created_at: datetime

    class Config:
        from_attributes = True

# Appointment Models
class AppointmentBase(BaseModel):
    patient_id: int
    doctor_id: int
    appointment_date: date
    appointment_time: time
    reason_for_visit: Optional[str] = None
    notes: Optional[str] = None

class AppointmentCreate(AppointmentBase):
    pass

class AppointmentUpdate(BaseModel):
    appointment_date: Optional[date] = None
    appointment_time: Optional[time] = None
    status: Optional[str] = None
    reason_for_visit: Optional[str] = None
    notes: Optional[str] = None

class Appointment(AppointmentBase):
    appointment_id: int
    status: str
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

# Medical Record Models
class MedicalRecordBase(BaseModel):
    patient_id: int
    doctor_id: int
    appointment_id: Optional[int] = None
    diagnosis: Optional[str] = None
    prescription: Optional[str] = None
    symptoms: Optional[str] = None
    blood_pressure: Optional[str] = None
    temperature: Optional[float] = None
    weight: Optional[float] = None
    height: Optional[float] = None
    follow_up_date: Optional[date] = None

class MedicalRecordCreate(MedicalRecordBase):
    pass

class MedicalRecordUpdate(BaseModel):
    diagnosis: Optional[str] = None
    prescription: Optional[str] = None
    symptoms: Optional[str] = None
    blood_pressure: Optional[str] = None
    temperature: Optional[float] = None
    weight: Optional[float] = None
    height: Optional[float] = None
    follow_up_date: Optional[date] = None

class MedicalRecord(MedicalRecordBase):
    record_id: int
    created_at: datetime

    class Config:
        from_attributes = True