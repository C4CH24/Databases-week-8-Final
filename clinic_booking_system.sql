-- Create Database
CREATE DATABASE IF NOT EXISTS clinic_booking_system;
USE clinic_booking_system;

-- Patients Table
CREATE TABLE patients (
    patient_id INT AUTO_INCREMENT PRIMARY KEY,
    first_name VARCHAR(50) NOT NULL,
    last_name VARCHAR(50) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    phone VARCHAR(20),
    date_of_birth DATE NOT NULL,
    address TEXT,
    emergency_contact_name VARCHAR(100),
    emergency_contact_phone VARCHAR(20),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

-- Doctors Table
CREATE TABLE doctors (
    doctor_id INT AUTO_INCREMENT PRIMARY KEY,
    first_name VARCHAR(50) NOT NULL,
    last_name VARCHAR(50) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    phone VARCHAR(20),
    specialization VARCHAR(100) NOT NULL,
    license_number VARCHAR(50) UNIQUE NOT NULL,
    years_of_experience INT,
    consultation_fee DECIMAL(10,2) NOT NULL,
    is_available BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Appointments Table
CREATE TABLE appointments (
    appointment_id INT AUTO_INCREMENT PRIMARY KEY,
    patient_id INT NOT NULL,
    doctor_id INT NOT NULL,
    appointment_date DATE NOT NULL,
    appointment_time TIME NOT NULL,
    status ENUM('scheduled', 'completed', 'cancelled', 'no_show') DEFAULT 'scheduled',
    reason_for_visit TEXT,
    notes TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    
    -- Foreign Key Constraints
    FOREIGN KEY (patient_id) REFERENCES patients(patient_id) ON DELETE CASCADE,
    FOREIGN KEY (doctor_id) REFERENCES doctors(doctor_id) ON DELETE CASCADE,
    
    -- Ensure unique appointment time for doctor
    UNIQUE KEY unique_doctor_appointment (doctor_id, appointment_date, appointment_time)
);

-- Medical Records Table
CREATE TABLE medical_records (
    record_id INT AUTO_INCREMENT PRIMARY KEY,
    patient_id INT NOT NULL,
    doctor_id INT NOT NULL,
    appointment_id INT,
    diagnosis TEXT,
    prescription TEXT,
    symptoms TEXT,
    blood_pressure VARCHAR(20),
    temperature DECIMAL(4,2),
    weight DECIMAL(5,2),
    height DECIMAL(5,2),
    follow_up_date DATE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    
    -- Foreign Key Constraints
    FOREIGN KEY (patient_id) REFERENCES patients(patient_id) ON DELETE CASCADE,
    FOREIGN KEY (doctor_id) REFERENCES doctors(doctor_id) ON DELETE CASCADE,
    FOREIGN KEY (appointment_id) REFERENCES appointments(appointment_id) ON DELETE SET NULL
);

-- Payments Table
CREATE TABLE payments (
    payment_id INT AUTO_INCREMENT PRIMARY KEY,
    appointment_id INT NOT NULL,
    amount DECIMAL(10,2) NOT NULL,
    payment_method ENUM('cash', 'card', 'insurance', 'online') NOT NULL,
    payment_status ENUM('pending', 'completed', 'failed', 'refunded') DEFAULT 'pending',
    transaction_id VARCHAR(100),
    payment_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    notes TEXT,
    
    -- Foreign Key Constraint
    FOREIGN KEY (appointment_id) REFERENCES appointments(appointment_id) ON DELETE CASCADE
);

-- Insert Sample Data

-- Sample Patients
INSERT INTO patients (first_name, last_name, email, phone, date_of_birth, address) VALUES
('John', 'Doe', 'john.doe@email.com', '+1234567890', '1985-03-15', '123 Main St, City, State'),
('Jane', 'Smith', 'jane.smith@email.com', '+1234567891', '1990-07-22', '456 Oak Ave, City, State'),
('Mike', 'Johnson', 'mike.johnson@email.com', '+1234567892', '1978-11-30', '789 Pine Rd, City, State');

-- Sample Doctors
INSERT INTO doctors (first_name, last_name, email, phone, specialization, license_number, consultation_fee, years_of_experience) VALUES
('Dr. Sarah', 'Wilson', 'sarah.wilson@clinic.com', '+1234567801', 'Cardiology', 'MED123456', 150.00, 12),
('Dr. David', 'Brown', 'david.brown@clinic.com', '+1234567802', 'Pediatrics', 'MED123457', 120.00, 8),
('Dr. Emily', 'Davis', 'emily.davis@clinic.com', '+1234567803', 'Dermatology', 'MED123458', 130.00, 10);

-- Sample Appointments
INSERT INTO appointments (patient_id, doctor_id, appointment_date, appointment_time, reason_for_visit) VALUES
(1, 1, '2024-01-15', '09:00:00', 'Routine heart checkup'),
(2, 2, '2024-01-15', '10:30:00', 'Child vaccination'),
(3, 3, '2024-01-16', '14:00:00', 'Skin allergy consultation');

-- Sample Medical Records
INSERT INTO medical_records (patient_id, doctor_id, appointment_id, diagnosis, prescription, symptoms) VALUES
(1, 1, 1, 'Normal cardiac function', 'Continue current medication', 'No symptoms reported'),
(2, 2, 2, 'Routine vaccination completed', 'Paracetamol if fever occurs', 'Healthy child');

-- Sample Payments
INSERT INTO payments (appointment_id, amount, payment_method, payment_status) VALUES
(1, 150.00, 'card', 'completed'),
(2, 120.00, 'cash', 'completed');

-- Create Indexes for Better Performance
CREATE INDEX idx_appointments_date ON appointments(appointment_date);
CREATE INDEX idx_appointments_doctor_date ON appointments(doctor_id, appointment_date);
CREATE INDEX idx_patients_email ON patients(email);
CREATE INDEX idx_doctors_specialization ON doctors(specialization);

-- Create a view for appointment details
CREATE VIEW appointment_details AS
SELECT 
    a.appointment_id,
    p.first_name AS patient_first_name,
    p.last_name AS patient_last_name,
    d.first_name AS doctor_first_name,
    d.last_name AS doctor_last_name,
    d.specialization,
    a.appointment_date,
    a.appointment_time,
    a.status,
    a.reason_for_visit
FROM appointments a
JOIN patients p ON a.patient_id = p.patient_id
JOIN doctors d ON a.doctor_id = d.doctor_id;