from fastapi import FastAPI
import logging
from typing import Dict

app = FastAPI()
logger = logging.getLogger(__name__)

@app.get("/health")
async def health_check() -> Dict[str, str]:
    logger.info("Health check performed")
    return {"status": "healthy"}

@app.get("/ready")
async def readiness_check() -> Dict[str, str]:
    logger.info("Readiness check performed")
    return {"status": "ready"}