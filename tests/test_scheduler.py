import time
from src.scheduler import ScriptScheduler
from src.log_cleaner import clean_old_logs
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)

def test_cleaner_wrapper():
    """Wrapper function that can be properly serialized"""
    clean_old_logs(days_to_keep=0)  # Keep no logs for testing

def test_scheduler():
    scheduler = ScriptScheduler()
    
    # Use either a proper function reference or string path
    # Option 1: Use the wrapper function
    scheduler.add_script(
        test_cleaner_wrapper,
        'interval',
        seconds=10
    )
    
    # Option 2: Use string reference (alternative approach)
    # scheduler.add_script(
    #     'src.log_cleaner:clean_old_logs',
    #     'interval',
    #     seconds=10,
    #     kwargs={'days_to_keep': 0}
    # )
    
    scheduler.start()
    
    try:
        # Run for 30 seconds to see multiple executions
        for _ in range(6):
            time.sleep(5)
            print("Main thread still running...")
    finally:
        scheduler.shutdown()

if __name__ == "__main__":
    test_scheduler()