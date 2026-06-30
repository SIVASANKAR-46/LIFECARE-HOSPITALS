from utils.logger import system_logger

def trigger_alert(username, patient_name, reason):
    """
    Handles what happens when the monitoring system flags an alert.
    In a real hospital, this might send an SMS or Email to the IT Security Team.
    """
    message = f"SECURITY ALERT: User '{username}' triggered an alert accessing '{patient_name}'. Reason: {reason}"
    
    # 1. Log to the text file
    system_logger.warning(message)
    
    # 2. Print to terminal in RED text for visibility
    print(f"\033[91m{message}\033[0m")