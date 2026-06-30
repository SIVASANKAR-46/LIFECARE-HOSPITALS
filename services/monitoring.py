from datetime import datetime, timedelta
from models.db_models import AccessLog

def evaluate_access(user, patient):
    """
    Core engine. Evaluates rules to detect suspicious behavior.
    Returns the status string (either "Access Granted" or "ALERT: ...")
    """
    now = datetime.now()
    
    # RULE 1: Unusual Hours (e.g., trying to access files between 1 AM and 5 AM)
    if 1 <= now.hour <= 5:
        return "ALERT: Unusual Access Hours"

    # ==========================================
    # RULE 2: STRICT ROLE-BASED ACCESS CONTROL (RBAC)
    # ==========================================
    if user.role == 'Billing':
        if patient.record_type == 'Clinical':
            return "ALERT: RBAC Violation (Billing attempted to view Clinical data)"
            
    elif user.role == 'Nurse':
        if patient.record_type == 'Financial':
            return "ALERT: RBAC Violation (Nurse attempted to view Financial data)"
            
    elif user.role == 'Doctor':
        if patient.record_type == 'Financial':
            return "ALERT: RBAC Violation (Doctor attempted to view Financial data)"

    # RULE 3: Excessive Access (Speed/Volume)
    one_minute_ago = now - timedelta(minutes=1)
    recent_accesses = AccessLog.query.filter(
        AccessLog.user_id == user.id,
        AccessLog.timestamp >= one_minute_ago
    ).count()

    if recent_accesses >= 3:
        return "ALERT: Excessive Record Access (Possible Data Theft/Scraping)"

    # If no rules are broken, it's safe!
    return "Access Granted"