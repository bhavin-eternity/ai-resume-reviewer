import logging

from fastapi import FastAPI

from ai_resume_reviewer.api.routes import router
from ai_resume_reviewer.core.config import settings
from ai_resume_reviewer.core.logger import configure_logging

configure_logging()

logger = logging.getLogger(__name__)

logger.info("Starting AI Resume Reviewer application")

app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
)

app.include_router(router)