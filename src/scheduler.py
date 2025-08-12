from apscheduler.schedulers.background import BackgroundScheduler
from apscheduler.executors.pool import ProcessPoolExecutor
import logging
from typing import Callable, Union

class ScriptScheduler:
    def __init__(self):
        """Initialize the scheduler with process pool executor"""
        self.logger = logging.getLogger(__name__)
        
        # Configure executors (using processes for isolation)
        executors = {
            'default': ProcessPoolExecutor(max_workers=3)
        }
        
        # Create scheduler with these settings
        self.scheduler = BackgroundScheduler(executors=executors)
        self.logger.info("Scheduler initialized")

    def add_script(self, script_func: Union[Callable, str], trigger_type: str, **trigger_args):
        """
        Add a script to be scheduled
        :param script_func: The function to execute (can be callable or string reference)
        :param trigger_type: Either 'interval' or 'cron'
        :param trigger_args: Arguments for the trigger
        """
        try:
            if trigger_type == 'interval':
                self.scheduler.add_job(
                    script_func,
                    'interval',
                    **trigger_args
                )
            elif trigger_type == 'cron':
                self.scheduler.add_job(
                    script_func,
                    'cron',
                    **trigger_args
                )
            else:
                raise ValueError(f"Unknown trigger type: {trigger_type}")
            
            func_name = script_func if isinstance(script_func, str) else script_func.__name__
            self.logger.info(f"Added job for {func_name} with {trigger_type} trigger")
        except Exception as e:
            self.logger.error(f"Failed to add job: {str(e)}")
            raise

    def start(self):
        """Start the scheduler"""
        self.scheduler.start()
        self.logger.info("Scheduler started")

    def shutdown(self):
        """Gracefully shutdown the scheduler"""
        self.scheduler.shutdown()
        self.logger.info("Scheduler shutdown")