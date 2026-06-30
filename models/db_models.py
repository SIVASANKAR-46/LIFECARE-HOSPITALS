from datetime import datetime
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class User(db.Model):
    __tablename__ = 'users'
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False)
    password = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(20), nullable=False) # Admin, Doctor, Nurse, Billing, Receptionist
    recovery_pin = db.Column(db.String(128), nullable=True) # Stores email addresses
    reset_token = db.Column(db.String(6), nullable=True)
    token_expiry = db.Column(db.Float, nullable=True)

class Patient(db.Model):
    __tablename__ = 'patient'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    record_type = db.Column(db.String(50), nullable=False) # 'Clinical' or 'Financial'
    department = db.Column(db.String(100), nullable=True)   # e.g., Triage, General Medicine
    data = db.Column(db.Text, nullable=True)                 # Doctor's notes (nullable for intake)

class AuditLog(db.Model):
    __tablename__ = 'audit_logs'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    status = db.Column(db.String(255), nullable=False)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)

class AccessRequest(db.Model):
    __tablename__ = 'access_requests'
    id = db.Column(db.Integer, primary_key=True)
    employee_name = db.Column(db.String(100), nullable=False)
    hr_id = db.Column(db.String(100), nullable=False)
    role_requested = db.Column(db.String(50), nullable=False)
    status = db.Column(db.String(20), default='Pending')
    
class AppointmentBooking(db.Model):
    __tablename__ = 'appointment_bookings'
    id = db.Column(db.Integer, primary_key=True)
    patient_name = db.Column(db.String(150), nullable=False)
    mobile_number = db.Column(db.String(20), nullable=False)
    email = db.Column(db.String(150), nullable=False)
    location = db.Column(db.String(100), nullable=False)
    specialty_doctor = db.Column(db.String(100), nullable=False)
    appointment_date = db.Column(db.String(50), nullable=False)
    reason = db.Column(db.Text, nullable=False)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)