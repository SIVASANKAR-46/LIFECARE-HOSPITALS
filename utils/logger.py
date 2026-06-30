import logging
import os

def setup_logger():
    """Sets up a text logger to save all events to logs/access.log"""
    log_dir = 'logs'
    # Ensure the logs directory exists
    if not os.path.exists(log_dir):
        os.makedirs(log_dir)
        
    logger = logging.getLogger('PatientAccessMonitor')
    logger.setLevel(logging.INFO)
    
    # File handler writing to logs/access.log
    handler = logging.FileHandler(os.path.join(log_dir, 'access.log'))
    formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
    handler.setFormatter(formatter)
    logger.addHandler(handler)
    
    return logger

# Create a global instance to be used across the app
system_logger = setup_logger()