from database import db
from models import *
from typing import List, Optional
import mysql.connector
from datetime import date

class CRUD:
    # Patient CRUD Operations
    def create_patient(self, patient: PatientCreate) -> Optional[Patient]:
        connection = db.get_connection()
        if not connection:
            return None
        
        try:
            cursor = connection.cursor(dictionary=True)
            query = """
            INSERT INTO patients (first_name, last_name, email, phone, date_of_birth, address, 
                                emergency_contact_name, emergency_contact_phone)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
            """
            values = (
                patient.first_name, patient.last_name, patient.email, patient.phone,
                patient.date_of_birth, patient.address, patient.emergency_contact_name,
                patient.emergency_contact_phone
            )
            cursor.execute(query, values)
            connection.commit()
            patient_id = cursor.lastrowid
            
            # Fetch the created patient
            cursor.execute("SELECT * FROM patients WHERE patient_id = %s", (patient_id,))
            result = cursor.fetchone()
            return Patient(**result) if result else None
            
        except mysql.connector.Error as e:
            print(f"Error creating patient: {e}")
            return None
        finally:
            cursor.close()

    def get_patient(self, patient_id: int) -> Optional[Patient]:
        connection = db.get_connection()
        if not connection:
            return None
        
        try:
            cursor = connection.cursor(dictionary=True)
            cursor.execute("SELECT * FROM patients WHERE patient_id = %s", (patient_id,))
            result = cursor.fetchone()
            return Patient(**result) if result else None
        except mysql.connector.Error as e:
            print(f"Error fetching patient: {e}")
            return None
        finally:
            cursor.close()

    def get_all_patients(self) -> List[Patient]:
        connection = db.get_connection()
        if not connection:
            return []
        
        try:
            cursor = connection.cursor(dictionary=True)
            cursor.execute("SELECT * FROM patients ORDER BY created_at DESC")
            results = cursor.fetchall()
            return [Patient(**result) for result in results]
        except mysql.connector.Error as e:
            print(f"Error fetching patients: {e}")
            return []
        finally:
            cursor.close()

    def update_patient(self, patient_id: int, patient: PatientUpdate) -> Optional[Patient]:
        connection = db.get_connection()
        if not connection:
            return None
        
        try:
            cursor = connection.cursor(dictionary=True)
            
            # Build dynamic update query
            update_fields = []
            values = []
            
            if patient.first_name is not None:
                update_fields.append("first_name = %s")
                values.append(patient.first_name)
            if patient.last_name is not None:
                update_fields.append("last_name = %s")
                values.append(patient.last_name)
            if patient.phone is not None:
                update_fields.append("phone = %s")
                values.append(patient.phone)
            if patient.address is not None:
                update_fields.append("address = %s")
                values.append(patient.address)
            if patient.emergency_contact_name is not None:
                update_fields.append("emergency_contact_name = %s")
                values.append(patient.emergency_contact_name)
            if patient.emergency_contact_phone is not None:
                update_fields.append("emergency_contact_phone = %s")
                values.append(patient.emergency_contact_phone)
            
            if not update_fields:
                return self.get_patient(patient_id)
            
            values.append(patient_id)
            query = f"UPDATE patients SET {', '.join(update_fields)} WHERE patient_id = %s"
            
            cursor.execute(query, values)
            connection.commit()
            
            return self.get_patient(patient_id)
            
        except mysql.connector.Error as e:
            print(f"Error updating patient: {e}")
            return None
        finally:
            cursor.close()

    def delete_patient(self, patient_id: int) -> bool:
        connection = db.get_connection()
        if not connection:
            return False
        
        try:
            cursor = connection.cursor()
            cursor.execute("DELETE FROM patients WHERE patient_id = %s", (patient_id,))
            connection.commit()
            return cursor.rowcount > 0
        except mysql.connector.Error as e:
            print(f"Error deleting patient: {e}")
            return False
        finally:
            cursor.close()

    # Doctor CRUD Operations
    def create_doctor(self, doctor: DoctorCreate) -> Optional[Doctor]:
        connection = db.get_connection()
        if not connection:
            return None
        
        try:
            cursor = connection.cursor(dictionary=True)
            query = """
            INSERT INTO doctors (first_name, last_name, email, phone, specialization, 
                               license_number, years_of_experience, consultation_fee, is_available)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
            """
            values = (
                doctor.first_name, doctor.last_name, doctor.email, doctor.phone,
                doctor.specialization, doctor.license_number, doctor.years_of_experience,
                doctor.consultation_fee, doctor.is_available
            )
            cursor.execute(query, values)
            connection.commit()
            doctor_id = cursor.lastrowid
            
            cursor.execute("SELECT * FROM doctors WHERE doctor_id = %s", (doctor_id,))
            result = cursor.fetchone()
            return Doctor(**result) if result else None
            
        except mysql.connector.Error as e:
            print(f"Error creating doctor: {e}")
            return None
        finally:
            cursor.close()

    def get_doctor(self, doctor_id: int) -> Optional[Doctor]:
        connection = db.get_connection()
        if not connection:
            return None
        
        try:
            cursor = connection.cursor(dictionary=True)
            cursor.execute("SELECT * FROM doctors WHERE doctor_id = %s", (doctor_id,))
            result = cursor.fetchone()
            return Doctor(**result) if result else None
        except mysql.connector.Error as e:
            print(f"Error fetching doctor: {e}")
            return None
        finally:
            cursor.close()

    def get_all_doctors(self) -> List[Doctor]:
        connection = db.get_connection()
        if not connection:
            return []
        
        try:
            cursor = connection.cursor(dictionary=True)
            cursor.execute("SELECT * FROM doctors ORDER BY specialization, last_name")
            results = cursor.fetchall()
            return [Doctor(**result) for result in results]
        except mysql.connector.Error as e:
            print(f"Error fetching doctors: {e}")
            return []
        finally:
            cursor.close()

    def update_doctor(self, doctor_id: int, doctor: DoctorUpdate) -> Optional[Doctor]:
        connection = db.get_connection()
        if not connection:
            return None
        
        try:
            cursor = connection.cursor(dictionary=True)
            
            update_fields = []
            values = []
            
            if doctor.phone is not None:
                update_fields.append("phone = %s")
                values.append(doctor.phone)
            if doctor.years_of_experience is not None:
                update_fields.append("years_of_experience = %s")
                values.append(doctor.years_of_experience)
            if doctor.consultation_fee is not None:
                update_fields.append("consultation_fee = %s")
                values.append(doctor.consultation_fee)
            if doctor.is_available is not None:
                update_fields.append("is_available = %s")
                values.append(doctor.is_available)
            
            if not update_fields:
                return self.get_doctor(doctor_id)
            
            values.append(doctor_id)
            query = f"UPDATE doctors SET {', '.join(update_fields)} WHERE doctor_id = %s"
            
            cursor.execute(query, values)
            connection.commit()
            
            return self.get_doctor(doctor_id)
            
        except mysql.connector.Error as e:
            print(f"Error updating doctor: {e}")
            return None
        finally:
            cursor.close()

    def delete_doctor(self, doctor_id: int) -> bool:
        connection = db.get_connection()
        if not connection:
            return False
        
        try:
            cursor = connection.cursor()
            cursor.execute("DELETE FROM doctors WHERE doctor_id = %s", (doctor_id,))
            connection.commit()
            return cursor.rowcount > 0
        except mysql.connector.Error as e:
            print(f"Error deleting doctor: {e}")
            return False
        finally:
            cursor.close()

    # Appointment CRUD Operations
    def create_appointment(self, appointment: AppointmentCreate) -> Optional[Appointment]:
        connection = db.get_connection()
        if not connection:
            return None
        
        try:
            cursor = connection.cursor(dictionary=True)
            query = """
            INSERT INTO appointments (patient_id, doctor_id, appointment_date, appointment_time, 
                                    reason_for_visit, notes)
            VALUES (%s, %s, %s, %s, %s, %s)
            """
            values = (
                appointment.patient_id, appointment.doctor_id, appointment.appointment_date,
                appointment.appointment_time, appointment.reason_for_visit, appointment.notes
            )
            cursor.execute(query, values)
            connection.commit()
            appointment_id = cursor.lastrowid
            
            cursor.execute("SELECT * FROM appointments WHERE appointment_id = %s", (appointment_id,))
            result = cursor.fetchone()
            return Appointment(**result) if result else None
            
        except mysql.connector.Error as e:
            print(f"Error creating appointment: {e}")
            return None
        finally:
            cursor.close()

    def get_appointment(self, appointment_id: int) -> Optional[Appointment]:
        connection = db.get_connection()
        if not connection:
            return None
        
        try:
            cursor = connection.cursor(dictionary=True)
            cursor.execute("SELECT * FROM appointments WHERE appointment_id = %s", (appointment_id,))
            result = cursor.fetchone()
            return Appointment(**result) if result else None
        except mysql.connector.Error as e:
            print(f"Error fetching appointment: {e}")
            return None
        finally:
            cursor.close()

    def get_all_appointments(self) -> List[Appointment]:
        connection = db.get_connection()
        if not connection:
            return []
        
        try:
            cursor = connection.cursor(dictionary=True)
            cursor.execute("""
                SELECT a.*, p.first_name as patient_first_name, p.last_name as patient_last_name,
                       d.first_name as doctor_first_name, d.last_name as doctor_last_name
                FROM appointments a
                JOIN patients p ON a.patient_id = p.patient_id
                JOIN doctors d ON a.doctor_id = d.doctor_id
                ORDER BY a.appointment_date DESC, a.appointment_time DESC
            """)
            results = cursor.fetchall()
            return [Appointment(**result) for result in results]
        except mysql.connector.Error as e:
            print(f"Error fetching appointments: {e}")
            return []
        finally:
            cursor.close()

    def update_appointment(self, appointment_id: int, appointment: AppointmentUpdate) -> Optional[Appointment]:
        connection = db.get_connection()
        if not connection:
            return None
        
        try:
            cursor = connection.cursor(dictionary=True)
            
            update_fields = []
            values = []
            
            if appointment.appointment_date is not None:
                update_fields.append("appointment_date = %s")
                values.append(appointment.appointment_date)
            if appointment.appointment_time is not None:
                update_fields.append("appointment_time = %s")
                values.append(appointment.appointment_time)
            if appointment.status is not None:
                update_fields.append("status = %s")
                values.append(appointment.status)
            if appointment.reason_for_visit is not None:
                update_fields.append("reason_for_visit = %s")
                values.append(appointment.reason_for_visit)
            if appointment.notes is not None:
                update_fields.append("notes = %s")
                values.append(appointment.notes)
            
            if not update_fields:
                return self.get_appointment(appointment_id)
            
            values.append(appointment_id)
            query = f"UPDATE appointments SET {', '.join(update_fields)} WHERE appointment_id = %s"
            
            cursor.execute(query, values)
            connection.commit()
            
            return self.get_appointment(appointment_id)
            
        except mysql.connector.Error as e:
            print(f"Error updating appointment: {e}")
            return None
        finally:
            cursor.close()

    def delete_appointment(self, appointment_id: int) -> bool:
        connection = db.get_connection()
        if not connection:
            return False
        
        try:
            cursor = connection.cursor()
            cursor.execute("DELETE FROM appointments WHERE appointment_id = %s", (appointment_id,))
            connection.commit()
            return cursor.rowcount > 0
        except mysql.connector.Error as e:
            print(f"Error deleting appointment: {e}")
            return False
        finally:
            cursor.close()

# Create CRUD instance
crud = CRUD()