import os
from dotenv import load_dotenv
from pathlib import Path

load_dotenv()

class Config:
    # Logging configuration
    LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')
    LOG_FORMAT = '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    
    # Scheduler configuration
    MAX_WORKERS = int(os.getenv('MAX_WORKERS', '3'))
    JOB_COLLECTION_INTERVAL = int(os.getenv('JOB_COLLECTION_INTERVAL', '60'))
    
    # Log cleaner configuration
    LOG_DIR = os.getenv('LOG_DIR', str(Path(__file__).parent.parent / 'logs'))
    DAYS_TO_KEEP = int(os.getenv('DAYS_TO_KEEP', '7'))

config = Config()