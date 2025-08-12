import logging
import signal
from src.scheduler import ScriptScheduler
from src.log_cleaner import clean_old_logs
from src.health import app as health_app
import uvicorn
from config.settings import config as app_config  # Renamed to avoid conflict
import threading

def setup_signal_handlers(scheduler, health_server):
    """Handle OS signals for graceful shutdown"""
    def shutdown_handler(signum, frame):
        logging.info(f"Received signal {signum}, initiating shutdown...")
        scheduler.shutdown()
        health_server.should_exit = True

    signal.signal(signal.SIGTERM, shutdown_handler)
    signal.signal(signal.SIGINT, shutdown_handler)

def run_scheduler():
    """Configure and run the scheduler"""
    scheduler = ScriptScheduler()
    
    # Add log cleaner job
    scheduler.add_script(
        "src.log_cleaner:clean_old_logs",
        'interval',
        hours=24,
        kwargs={'log_dir': app_config.LOG_DIR, 'days_to_keep': app_config.DAYS_TO_KEEP}
    )
    
    scheduler.start()
    return scheduler

def run_health_server():
    """Run the health check server in a separate thread"""
    server_config = uvicorn.Config(  # Renamed variable to avoid conflict
        health_app,
        host="0.0.0.0",
        port=8000,
        log_level=app_config.LOG_LEVEL.lower(),
        access_log=False
    )
    server = uvicorn.Server(server_config)
    server.should_exit = False
    server.run()
    return server

if __name__ == "__main__":
    # Initialize logging
    logging.basicConfig(
        level=app_config.LOG_LEVEL,
        format=app_config.LOG_FORMAT
    )
    
    # Start services
    scheduler = run_scheduler()
    health_server = run_health_server()
    
    # Set up signal handling
    setup_signal_handlers(scheduler, health_server)
    
    # Wait for shutdown
    try:
        while True:
            pass
    except KeyboardInterrupt:
        scheduler.shutdown()
        health_server.should_exit = True