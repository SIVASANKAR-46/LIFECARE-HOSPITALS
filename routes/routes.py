import random
import time
import smtplib
from datetime import datetime
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from werkzeug.security import generate_password_hash, check_password_hash

# 🛡️ UNIFIED DATABASE & MODELS IMPORT
from models.db_models import db, User, Patient, AuditLog, AccessRequest, AppointmentBooking

main = Blueprint('main', __name__)

# =========================================================================
# 📧 SMTP CONFIGURATION
# =========================================================================
SMTP_SERVER = "smtp.gmail.com"             
SMTP_PORT = 465                            
SENDER_EMAIL = "shivakondru00@gmail.com"    
SENDER_PASSWORD = "qhesxfqxgpozyrib"  

# 📜 EMAIL TEMPLATES
PATIENT_BOOKING_TEMPLATE = """<!DOCTYPE html><html><body><div style="font-family: sans-serif; padding: 20px;">
<h2>Appointment Request Received</h2>
<p>Dear {patient_name}, we have received your request for <strong>{specialty}</strong> on <strong>{date}</strong>. Our clinical team is reviewing it.</p>
</div></body></html>"""

CONFIRMATION_EMAIL_TEMPLATE = """<!DOCTYPE html><html><body><div style="font-family: sans-serif; padding: 20px; border-top: 5px solid #22c55e;">
<h2 style="color: #166534;">Appointment Confirmed</h2>
<p>Dear {patient_name}, your appointment for <strong>{specialty}</strong> on <strong>{date}</strong> is officially <strong>CONFIRMED</strong>.</p>
</div></body></html>"""

OTP_EMAIL_TEMPLATE = """<!DOCTYPE html><html><body><div style="font-family: sans-serif; padding: 20px; border-radius: 10px; border: 1px solid #ccc;">
<h2 style="color: #0284c7;">Security Verification</h2>
<p>Hello {username},</p>
<p>Your 6-digit verification code is: <strong style="font-size: 24px;">{otp_code}</strong></p>
<p>It expires in 5 minutes.</p>
</div></body></html>"""

def send_email(target_email, subject, html_content):
    try:
        msg = MIMEMultipart('alternative')
        msg['Subject'], msg['From'], msg['To'] = subject, f"LifeCare Medical <{SENDER_EMAIL}>", target_email
        msg.attach(MIMEText(html_content, 'html'))
        server = smtplib.SMTP_SSL(SMTP_SERVER, SMTP_PORT)
        server.login(SENDER_EMAIL, SENDER_PASSWORD)
        server.sendmail(SENDER_EMAIL, target_email, msg.as_string())
        server.quit()
        return True
    except Exception as e:
        print(f"❌ EMAIL ERROR: {e}")
        return False

# =========================================================================
# CORE ROUTES
# =========================================================================
@main.route('/')
def index(): return render_template('hospital_home.html')

@main.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        user = User.query.filter_by(username=username).first()
        if not user:
            flash("Incorrect username.", "danger")
        elif not check_password_hash(user.password, password):
            flash("Incorrect password.", "danger")
        else:
            session['user_id'], session['username'], session['role'] = user.id, user.username, user.role
            return redirect(url_for('main.dashboard') if user.role == 'Admin' else url_for('main.patients'))
    return render_template('login.html')

@main.route('/forgot_password', methods=['GET', 'POST'])
def forgot_password():
    step = 1
    username = request.form.get('username', '')

    if request.method == 'POST':
        action = request.form.get('action')
        
        if action == "request_otp":
            user = User.query.filter_by(username=username).first()
            if user:
                if user.recovery_pin:
                    otp = str(random.randint(100000, 999999))
                    user.reset_token = otp
                    user.token_expiry = time.time() + 300
                    db.session.commit()
                    send_email(user.recovery_pin, "Your 6-Digit Security Key", OTP_EMAIL_TEMPLATE.format(username=username, otp_code=otp))
                    flash("Verification code sent to your email.", "success")
                    step = 2
                else:
                    flash("No recovery email associated with this account.", "danger")
            else:
                # THIS IS THE PART THAT ENSURES THE ERROR SHOWS ON STEP 1
                flash("Invalid username entered.", "danger")
                step = 1
            
        elif action == "verify_reset":
            user = User.query.filter_by(username=username).first()
            if user and user.reset_token == request.form.get('otp_input') and time.time() <= user.token_expiry:
                user.password = generate_password_hash(request.form.get('new_password'))
                user.reset_token = None
                db.session.commit()
                flash("Password successfully reset!", "success")
                return redirect(url_for('main.login'))
            else:
                flash("Invalid or expired code.", "danger")
                step = 2
                
    return render_template('forgot_password.html', step=step, username=username)

@main.route('/request_access', methods=['GET', 'POST'])
def request_access():
    if request.method == 'POST':
        db.session.add(AccessRequest(employee_name=request.form.get('employee_name'), hr_id=request.form.get('hr_id'), role_requested=request.form.get('role_requested'), status='Pending'))
        db.session.commit()
        return redirect(url_for('main.login'))
    return render_template('request_access.html')

@main.route('/book_appointment', methods=['GET', 'POST'])
def book_appointment():
    if request.method == 'POST':
        new_booking = AppointmentBooking(
            patient_name=request.form.get('patient_name'),
            mobile_number=request.form.get('mobile_number'),
            email=request.form.get('email'),
            location=request.form.get('location'),
            specialty_doctor=request.form.get('specialty_doctor'),
            appointment_date=request.form.get('appointment_date'),
            reason=request.form.get('reason')
        )
        db.session.add(new_booking)
        db.session.commit()
        send_email(request.form.get('email'), "Consultation Request Received", PATIENT_BOOKING_TEMPLATE.format(
            patient_name=request.form.get('patient_name'), specialty=request.form.get('specialty_doctor'), date=request.form.get('appointment_date')
        ))
        flash("Appointment requested!", "success")
        return redirect(url_for('main.index'))
    return render_template('book_appointment.html')

@main.route('/patients')
def patients():
    if 'user_id' not in session: return redirect(url_for('main.login'))
    return render_template('patients.html', role=session.get('role'), patients=Patient.query.all())

@main.route('/add_patient', methods=['GET', 'POST'])
def add_patient():
    if request.method == 'POST':
        db.session.add(Patient(name=request.form.get('name'), record_type=request.form.get('record_type'), department=request.form.get('department'), data="Awaiting triage."))
        db.session.commit()
        return redirect(url_for('main.patients'))
    return render_template('add_patient.html')

@main.route('/patient/<int:patient_id>')
def view_patient(patient_id):
    return render_template('patient_detail.html', patient=Patient.query.get_or_404(patient_id))

@main.route('/update_patient_clinical/<int:patient_id>', methods=['POST'])
def update_patient_clinical(patient_id):
    patient = Patient.query.get_or_404(patient_id)
    patient.data += f"\n\n--- {datetime.now()} ---\n{request.form.get('clinical_data')}"
    db.session.commit()
    return redirect(url_for('main.view_patient', patient_id=patient.id))

@main.route('/dashboard')
def dashboard():
    if session.get('role') != 'Admin': return redirect(url_for('main.login'))
    return render_template('dashboard.html', logs=AuditLog.query.all(), pending_requests=AccessRequest.query.filter_by(status='Pending').all())

@main.route('/receptionist/appointments')
def view_appointments():
    if session.get('role') != 'Receptionist': return redirect(url_for('main.login'))
    return render_template('receptionist_appointments.html', bookings=AppointmentBooking.query.all())

@main.route('/receptionist/appointments/approve/<int:booking_id>', methods=['POST'])
def approve_appointment(booking_id):
    booking = AppointmentBooking.query.get_or_404(booking_id)
    db.session.add(Patient(name=booking.patient_name, record_type="Clinical", department=booking.specialty_doctor, data=booking.reason))
    send_email(booking.email, "Appointment Confirmed", CONFIRMATION_EMAIL_TEMPLATE.format(
        patient_name=booking.patient_name, specialty=booking.specialty_doctor, date=booking.appointment_date
    ))
    db.session.delete(booking)
    db.session.commit()
    return redirect(url_for('main.view_appointments'))

@main.route('/receptionist/appointments/cancel/<int:booking_id>', methods=['POST'])
def cancel_appointment(booking_id):
    booking = AppointmentBooking.query.get_or_404(booking_id)
    db.session.delete(booking)
    db.session.commit()
    return redirect(url_for('main.view_appointments'))

@main.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('main.login'))