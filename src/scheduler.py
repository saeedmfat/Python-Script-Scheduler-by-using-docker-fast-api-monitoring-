import logging
from typing import Callable, Union
from apscheduler.schedulers.background import BackgroundScheduler
from apscheduler.executors.pool import ProcessPoolExecutor
from apscheduler.jobstores.memory import MemoryJobStore
from apscheduler.events import EVENT_JOB_ERROR, EVENT_JOB_MISSED
from config.settings import config

class ScriptScheduler:
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._setup_logging()
        self.scheduler = self._create_scheduler()
        self._setup_event_listeners()

    def _setup_logging(self):
        """Configure scheduler logging"""
        logging.basicConfig(
            level=config.LOG_LEVEL,
            format=config.LOG_FORMAT
        )

    def _create_scheduler(self):
        """Create and configure the scheduler"""
        jobstores = {
            'default': MemoryJobStore()
        }
        
        executors = {
            'default': ProcessPoolExecutor(max_workers=config.MAX_WORKERS)
        }
        
        job_defaults = {
            'coalesce': True,
            'max_instances': 1,
            'misfire_grace_time': 60
        }
        
        return BackgroundScheduler(
            jobstores=jobstores,
            executors=executors,
            job_defaults=job_defaults,
            timezone='UTC'
        )

    def _setup_event_listeners(self):
        """Configure event listeners for error handling"""
        def error_listener(event):
            if event.exception:
                self.logger.error(
                    f"Job crashed: {event.job_id}\n"
                    f"Error: {event.exception}\n"
                    f"Traceback: {event.traceback}"
                )
            else:
                self.logger.warning(f"Job missed: {event.job_id}")

        self.scheduler.add_listener(
            error_listener,
            EVENT_JOB_ERROR | EVENT_JOB_MISSED
        )

    def add_script(self, script_func: Union[Callable, str], trigger_type: str, **trigger_args):
        """Add a script with enhanced error handling"""
        try:
            if trigger_type not in ('interval', 'cron'):
                raise ValueError(f"Invalid trigger type: {trigger_type}")

            job = self.scheduler.add_job(
                script_func,
                trigger_type,
                **trigger_args
            )
            
            self.logger.info(
                f"Added job {job.id} for "
                f"{script_func if isinstance(script_func, str) else script_func.__name__} "
                f"with {trigger_type} trigger"
            )
            return job
        except Exception as e:
            self.logger.error(f"Failed to add job: {str(e)}")
            raise

    def start(self):
        """Start the scheduler with error handling"""
        try:
            self.scheduler.start()
            self.logger.info("Scheduler started successfully")
        except Exception as e:
            self.logger.critical(f"Failed to start scheduler: {str(e)}")
            raise

    def shutdown(self):
        """Graceful shutdown with timeout"""
        try:
            self.scheduler.shutdown(wait=True)
            self.logger.info("Scheduler shutdown completed")
        except Exception as e:
            self.logger.error(f"Error during shutdown: {str(e)}")
            raise