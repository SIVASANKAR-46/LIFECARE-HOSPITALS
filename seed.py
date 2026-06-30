from app import create_app
from werkzeug.security import generate_password_hash

# 🛡️ FIXED CRITICAL MAPPING ARTIFACT: Explicitly import ALL system models so SQLAlchemy registers them
from models.db_models import db, User, Patient, AuditLog, AccessRequest, AppointmentBooking

app = create_app()

def seed_database():
    with app.app_context():
        print("⏳ Initializing database reconstruction sequence...")
        
        # 1. Clear out any legacy database structures cleanly and rebuild fresh
        db.drop_all()
        db.create_all()
        print("🗄️ Database tables created cleanly (Users, Patients, Logs, Requests, Bookings).")
        
        # 2. Map presentation team matrix profiles with real target emails
        admin_user = User(
            username="admin", 
            password=generate_password_hash("Admin123!"), 
            role="Admin",
            recovery_pin="sivasankarkondru@gmail.com"
        )
        doctor_user = User(
            username="kowshik", 
            password=generate_password_hash("Doctor123!"), 
            role="Doctor",
            recovery_pin="kondrukowshik4@gmail.com"
        )
        nurse_user = User(
            username="kavya", 
            password=generate_password_hash("Nurse123!"), 
            role="Nurse",
            recovery_pin="kondrukavya7@gmail.com"
        )
        billing_user = User(
            username="billing_guy", 
            password=generate_password_hash("Billing123!"), 
            role="Billing",
            recovery_pin="sivasankarkondru@gmail.com"
        )
        
        # Front-Desk Receptionist Account Profile Row
        receptionist_user = User(
            username="receptionist",
            password=generate_password_hash("FrontDesk123!"),
            role="Receptionist",
            recovery_pin="sivasankarkondru@gmail.com"
        )
        
        # 3. Add initial sample test patient
        test_patient = Patient(
            name="John Doe",
            record_type="Clinical",
            department="Triage Admission",
            data="Initial baseline checkout complete. Awaiting senior doctor diagnostic mapping assignment."
        )

        # 4. Commit data structural components into the local SQLite file
        db.session.add(admin_user)
        db.session.add(doctor_user)
        db.session.add(nurse_user)
        db.session.add(billing_user)
        db.session.add(receptionist_user)
        db.session.add(test_patient)
        
        db.session.commit()
        print("✅ Demo network staff successfully mapped to target configuration matrices!")

if __name__ == "__main__":
    seed_database()