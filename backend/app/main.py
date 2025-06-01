from fastapi import FastAPI
from app.core.config import settings
from app.api.endpoints import health
import logging

logger = logging.getLogger(__name__)
logger.setLevel(settings.LOG_LEVEL)

app = FastAPI()

@app.get("/")
def root():
    logger.info("Root path accessed")
    return {"message": f"Passtore backend is running in {settings.APP_ENV} mode"}
    
app.include_router(health.router, prefix="/api")
