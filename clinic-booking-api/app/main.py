from fastapi import FastAPI, HTTPException, status
from models import *
from crud import crud
from typing import List

app = FastAPI(
    title="Clinic Booking System API",
    description="A comprehensive API for managing clinic appointments, patients, and doctors",
    version="1.0.0"
)

# Patient Endpoints
@app.post("/patients/", response_model=Patient, status_code=status.HTTP_201_CREATED)
def create_patient(patient: PatientCreate):
    result = crud.create_patient(patient)
    if not result:
        raise HTTPException(status_code=400, detail="Failed to create patient")
    return result

@app.get("/patients/{patient_id}", response_model=Patient)
def read_patient(patient_id: int):
    result = crud.get_patient(patient_id)
    if not result:
        raise HTTPException(status_code=404, detail="Patient not found")
    return result

@app.get("/patients/", response_model=List[Patient])
def read_all_patients():
    return crud.get_all_patients()

@app.put("/patients/{patient_id}", response_model=Patient)
def update_patient(patient_id: int, patient: PatientUpdate):
    result = crud.update_patient(patient_id, patient)
    if not result:
        raise HTTPException(status_code=404, detail="Patient not found")
    return result

@app.delete("/patients/{patient_id}")
def delete_patient(patient_id: int):
    success = crud.delete_patient(patient_id)
    if not success:
        raise HTTPException(status_code=404, detail="Patient not found")
    return {"message": "Patient deleted successfully"}

# Doctor Endpoints
@app.post("/doctors/", response_model=Doctor, status_code=status.HTTP_201_CREATED)
def create_doctor(doctor: DoctorCreate):
    result = crud.create_doctor(doctor)
    if not result:
        raise HTTPException(status_code=400, detail="Failed to create doctor")
    return result

@app.get("/doctors/{doctor_id}", response_model=Doctor)
def read_doctor(doctor_id: int):
    result = crud.get_doctor(doctor_id)
    if not result:
        raise HTTPException(status_code=404, detail="Doctor not found")
    return result

@app.get("/doctors/", response_model=List[Doctor])
def read_all_doctors():
    return crud.get_all_doctors()

@app.put("/doctors/{doctor_id}", response_model=Doctor)
def update_doctor(doctor_id: int, doctor: DoctorUpdate):
    result = crud.update_doctor(doctor_id, doctor)
    if not result:
        raise HTTPException(status_code=404, detail="Doctor not found")
    return result

@app.delete("/doctors/{doctor_id}")
def delete_doctor(doctor_id: int):
    success = crud.delete_doctor(doctor_id)
    if not success:
        raise HTTPException(status_code=404, detail="Doctor not found")
    return {"message": "Doctor deleted successfully"}

# Appointment Endpoints
@app.post("/appointments/", response_model=Appointment, status_code=status.HTTP_201_CREATED)
def create_appointment(appointment: AppointmentCreate):
    result = crud.create_appointment(appointment)
    if not result:
        raise HTTPException(status_code=400, detail="Failed to create appointment")
    return result

@app.get("/appointments/{appointment_id}", response_model=Appointment)
def read_appointment(appointment_id: int):
    result = crud.get_appointment(appointment_id)
    if not result:
        raise HTTPException(status_code=404, detail="Appointment not found")
    return result

@app.get("/appointments/", response_model=List[Appointment])
def read_all_appointments():
    return crud.get_all_appointments()

@app.put("/appointments/{appointment_id}", response_model=Appointment)
def update_appointment(appointment_id: int, appointment: AppointmentUpdate):
    result = crud.update_appointment(appointment_id, appointment)
    if not result:
        raise HTTPException(status_code=404, detail="Appointment not found")
    return result

@app.delete("/appointments/{appointment_id}")
def delete_appointment(appointment_id: int):
    success = crud.delete_appointment(appointment_id)
    if not success:
        raise HTTPException(status_code=404, detail="Appointment not found")
    return {"message": "Appointment deleted successfully"}

# Root endpoint
@app.get("/")
def read_root():
    return {
        "message": "Welcome to Clinic Booking System API",
        "endpoints": {
            "patients": "/patients",
            "doctors": "/doctors", 
            "appointments": "/appointments"
        }
    }

# Health check endpoint
@app.get("/health")
def health_check():
    return {"status": "healthy", "message": "API is running successfully"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)