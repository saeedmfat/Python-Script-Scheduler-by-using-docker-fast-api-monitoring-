import logging
import os
from datetime import datetime

logger = logging.getLogger(__name__)

def clean_old_logs(log_dir: str = './logs', days_to_keep: int = 7):
    """
    Example script to clean old log files
    :param log_dir: Directory containing log files
    :param days_to_keep: Number of days to keep logs
    """
    logger.info(f"Starting log cleanup in {log_dir}")
    
    try:
        if not os.path.exists(log_dir):
            logger.warning(f"Log directory {log_dir} does not exist")
            return

        now = datetime.now()
        for filename in os.listdir(log_dir):
            filepath = os.path.join(log_dir, filename)
            if os.path.isfile(filepath):
                file_time = datetime.fromtimestamp(os.path.getmtime(filepath))
                age = (now - file_time).days
                
                if age > days_to_keep:
                    logger.info(f"Deleting {filename} (age: {age} days)")
                    os.remove(filepath)
                    
        logger.info("Log cleanup completed")
    except Exception as e:
        logger.error(f"Error during log cleanup: {str(e)}")