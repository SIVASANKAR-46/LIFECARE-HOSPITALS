Patient Data Access Monitoring & Alert System

This is a Python/Flask mini-project designed to detect insider threats and unauthorized access to Electronic Health Records (EHR).

How to Run the Project:

Install Dependencies:
Make sure you are inside the PatientDataSystem folder in your terminal, then run:

pip install -r requirements.txt


Start the Application:
Run the main file:

python app.py


Access the Web App:
Open your browser and go to: http://127.0.0.1:5000

How to Test the Security Rules:

The database is pre-seeded. Use these usernames at the login screen (no passwords needed for this demo):

Test Rule 2 (Roles): Login as bill_guy. Try to click on "Alice Brown" (Clinical data). The system will block you and trigger a Role Alert.

Test Rule 3 (Speed): Login as nurse_joy. Click on a patient 4 times extremely fast. On the 4th click, the system will trigger a Speed/Volume Alert.

View Alerts: Logout, then login as admin. You will see the beautiful red Dashboard showing a complete audit history of all your security violations!