import time
from src.scheduler import ScriptScheduler
from src.log_cleaner import clean_old_logs
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)

def test_scheduler():
    scheduler = ScriptScheduler()
    
    # Add our log cleaner to run every 10 seconds for testing
    scheduler.add_script(
        lambda: clean_old_logs(days_to_keep=0),  # Keep no logs for testing
        'interval',
        seconds=10
    )
    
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